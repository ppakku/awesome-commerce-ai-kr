#!/usr/bin/env python3
"""판매자가 스마트스토어, 카페24, 쿠팡 판매자 화면에서 내려받은 리뷰 파일(엑셀, CSV)을 읽어
평점 분포, 낮은 평점 비율, 월별 추이, 옵션별 평점, 자주 나오는 말, 주제별 건수와 대표 리뷰를
Markdown으로 출력한다.

읽기 전용이다. 리뷰를 자동으로 수집하지 않고, 사용자가 올린 파일만 읽는다.
작성자 아이디와 이름 열은 결과에 싣지 않고, 리뷰 본문 속 전화번호, 이메일, 긴 숫자는 가린다.

사용법:
  python3 review_stats.py 리뷰.xlsx [--product-col 상품명] [--min-len 10] [--min-reviews 20]
"""
import argparse
import csv
import io
import re
import sys
from collections import Counter

import pandas as pd

# 표준 이름: 플랫폼마다 다르게 적는 열 이름들
COLS = {
    "text": ["리뷰내용", "리뷰 내용", "리뷰", "리뷰본문", "리뷰 본문", "내용", "본문", "후기", "후기내용", "후기 내용",
             "구매평", "구매평 내용", "상품평", "상품평 내용", "상품후기", "review", "review text", "content", "comment"],
    "rating": ["평점", "별점", "구매자평점", "구매자 평점", "리뷰평점", "리뷰 평점", "만족도", "점수", "평가", "rating", "score", "stars"],
    "date": ["작성일", "작성일자", "작성일시", "리뷰등록일", "리뷰 등록일", "리뷰작성일", "리뷰 작성일", "등록일", "등록일자",
             "등록일시", "날짜", "일자", "date", "created", "created at", "review date"],
    "product": ["상품명", "상품 이름", "상품", "노출상품명", "등록상품명", "product", "product name", "item", "item name"],
    "option": ["옵션", "옵션정보", "옵션 정보", "옵션명", "선택옵션", "선택 옵션", "구매옵션", "구매 옵션", "상품옵션", "option", "options"],
    "title": ["제목", "리뷰제목", "리뷰 제목", "title", "subject"],
}
# 결과에 절대 싣지 않는 열(작성자 개인 정보)
PRIVATE = ["작성자", "등록자", "구매자", "구매자명", "구매자 이름", "아이디", "회원아이디", "회원 아이디", "작성자id", "작성자 id",
           "작성자아이디", "닉네임", "이름", "고객명", "주문자", "주문자명", "휴대폰", "휴대전화", "연락처", "전화번호", "이메일",
           "writer", "author", "user", "user id", "nickname", "name", "email", "phone"]

# 주제 사전: 리뷰 본문(띄어쓰기를 없앤 글)에 이 말이 들어 있으면 그 주제로 분류한다
TOPICS = {
    "배송": ["배송", "택배", "도착", "출고", "배달", "늦게왔", "늦게와", "빨리왔", "빨리와", "하루만에", "이틀만에", "일주일걸"],
    "포장": ["포장", "박스", "상자", "뽁뽁이", "완충", "에어캡", "비닐"],
    "사이즈": ["사이즈", "크기", "치수", "길이가", "폭이", "작아요", "작네요", "작습니다", "작아서", "커요", "크네요", "큽니다",
             "커서", "넉넉", "헐렁", "딱맞", "타이트"],
    "색상": ["색상", "색깔", "색감", "컬러", "색이", "색은", "색도", "사진과달", "사진이랑달", "화면과달", "화면이랑달", "실물",
           "누렇", "누리끼리", "칙칙", "톤이"],
    "소재": ["소재", "재질", "원단", "촉감", "감촉", "부드럽", "부들부들", "까슬", "거칠", "두께", "두껍", "두툼", "얇", "도톰"],
    "흡수": ["흡수", "물기", "빨리말라", "금방말라", "잘말라"],
    "냄새": ["냄새", "향이", "향은", "향도", "악취", "화학", "쿰쿰", "꿉꿉"],
    "세탁": ["세탁", "빨래", "빨았", "빨고", "빨면", "건조기", "줄어", "수축"],
    "먼지 보풀": ["먼지", "보풀", "털빠짐", "털날림", "털이빠", "솜털", "돌돌이"],
    "안전": ["스파크", "불꽃", "탄내", "타는냄새", "그을", "감전", "화재", "연기가", "퍽소리", "과열", "녹아", "눌어붙", "전기가통"],
    "물빠짐 이염": ["이염", "물빠짐", "물이빠", "물빠져", "색빠짐", "색이빠", "물들"],
    "가격": ["가격", "가성비", "비싸", "저렴", "싸게", "싼맛", "할인", "쿠폰", "돈값", "값어치", "이값", "이가격"],
    "품질 불량": ["불량", "파손", "깨져", "깨졌", "금이", "찢어", "터져", "구멍", "하자", "얼룩이", "얼룩있", "얼룩져", "오염", "실밥", "마감", "고장",
              "흠집", "기스", "찍힘", "박음질", "뜯어져", "갈라"],
    "교환반품": ["교환", "반품", "환불", "회수", "반송"],
    "CS 응대": ["문의", "상담", "응대", "답변", "답장", "고객센터", "연락이", "연락을", "연락도", "연락없", "연락주", "친절", "판매자님", "사장님"],
}

# 판매자의 답이나 연락을 바라는 리뷰 신호
NEED_REPLY = ["회신", "연락부탁", "연락주세요", "연락바랍", "답변부탁", "답변주세요", "확인부탁", "처리부탁", "환불해주세요", "교환해주세요"]
# 리뷰 종류(스마트스토어의 일반, 한달사용 등)
KIND_COLS = ["리뷰구분", "리뷰 구분", "리뷰유형", "리뷰 유형", "리뷰종류", "review type"]

# 자주 나오는 말에서 뺄 말(뜻이 약하거나 어디에나 나오는 말)
SPONSORED = r"체험단|협찬|지원받아|지원을받아|제공받아|제공받았|무상으로제공|소정의원고료|원고료를|이벤트상금|대가를받"
BOILERPLATE = r"네이버\s*페이에서\s*작성된\s*후기입니다\.?|한\s*달\s*사용\s*후기입니다\.?|쇼핑몰에서\s*작성된\s*후기입니다\.?"

STOPWORDS = set("""
너무 정말 진짜 그냥 조금 많이 아주 완전 엄청 매우 넘 되게 약간 살짝 계속 항상 다시 처음 이번 저번 다음
제품 상품 물건 구매 구입 주문 사용 사용해 사용했 생각 느낌 부분 하나 정도 이거 이건 그거 저거 그게 이게 우리 저는 제가 저희
있어요 있습니다 있네요 있는 있고 없어요 없습니다 없고 없는 했어요 했는데 했습니다 하는데 하고 해서 해요 합니다 하네요 했네요
같아요 같습니다 같은 같네요 입니다 이에요 예요 거예요 것 거 수 그리고 그런데 근데 그래서 하지만 그래도 또한 역시 다만
감사합니다 감사해요 좋아요 좋습니다 좋네요 좋고 좋은 만족 만족합니다 만족해요 만족스럽 추천 추천합니다 추천해요
받았어요 받았습니다 왔어요 왔네요 샀어요 샀는데 써보니 써요 쓰고 쓰는 보고 보니 보다 봤는데 될 것같아요 것같아요 듯
있었 있었어요 있어서 주세요 좋아 같이 돼요 됩니다 됐어요 했고 대비 나요 나와요 해주세요 싶어요 싶네요 거의 그런가 봐요
""".split())

# 끝맺음(어미)을 떼어 낱말 줄기만 남긴다. 예) 이염됐어요 -> 이염
ENDINGS = sorted(["했어요", "됐어요", "었어요", "았어요", "였어요", "어요", "아요", "해요", "돼요", "네요", "세요", "습니다",
                  "니다", "는데", "고요", "지요", "구요", "했는데", "됐는데"], key=len, reverse=True)

JOSA = sorted(["에서는", "에서도", "으로는", "으로도", "에게서", "이라서", "라서", "이라고", "라고", "이에요", "예요", "에서",
               "에게", "으로", "까지", "부터", "보다", "처럼", "만큼", "이랑", "랑", "하고", "이나", "나", "는", "은", "이", "가",
               "을", "를", "에", "도", "의", "로", "와", "과", "만"], key=len, reverse=True)
LOW_MAX = 3  # 1~3점을 낮은 평점으로 본다


def norm(s):
    s = re.sub(r"\(.*?\)|\[.*?\]", "", str(s))
    return re.sub(r"[\s_]+", " ", s.strip().lower())


def read_any(path):
    low = path.lower()
    try:
        if low.endswith((".xlsx", ".xlsm", ".xls")):
            raw = pd.read_excel(path, header=None, dtype=str)
        else:
            data = open(path, "rb").read()
            for enc in ("utf-8-sig", "cp949", "euc-kr", "utf-16"):
                try:
                    text = data.decode(enc)
                    break
                except UnicodeDecodeError:
                    continue
            else:
                sys.exit("파일 글자 인코딩을 읽지 못했습니다. UTF-8 또는 CP949 CSV, 또는 엑셀(xlsx)로 다시 저장해 주세요.")
            sep = "\t" if text.count("\t") > text.count(",") else ","
            rows = list(csv.reader(io.StringIO(text), delimiter=sep))
            width = max((len(r) for r in rows), default=0)
            raw = pd.DataFrame([r + [None] * (width - len(r)) for r in rows], dtype=str)
    except FileNotFoundError:
        sys.exit(f"파일을 찾지 못했습니다: {path}")
    except ValueError as e:
        sys.exit(f"파일을 읽지 못했습니다({e}). 판매자 화면에서 받은 엑셀(xlsx)이나 CSV인지 확인해 주세요.")
    if raw.empty or raw.dropna(how="all").empty:
        sys.exit("파일이 비어 있습니다. 리뷰 관리 화면에서 기간을 넓혀 다시 내려받아 주세요.")
    # 맨 위 제목 줄을 건너뛰고, 아는 열 이름이 가장 많은 줄을 머리글로 고른다
    known = {norm(x) for v in list(COLS.values()) + [PRIVATE] for x in v}
    best, best_hits = 0, -1
    for i in range(min(15, len(raw))):
        hits = sum(norm(c) in known for c in raw.iloc[i].tolist() if c is not None)
        if hits > best_hits:
            best, best_hits = i, hits
    df = raw.iloc[best + 1:].copy()
    df.columns = [str(c).strip() if c is not None else f"열{j + 1}" for j, c in enumerate(raw.iloc[best].tolist())]
    return df.dropna(how="all")


def find(df, names):
    cols = {norm(c): c for c in df.columns}
    for n in names:
        if norm(n) in cols:
            return cols[norm(n)]
    return None


def parse_rating(v):
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return None
    s = str(v).strip()
    if "★" in s:
        return float(s.count("★"))
    m = re.search(r"\d+(\.\d+)?", s.replace(",", "."))
    return float(m.group()) if m else None


def mask(text):
    t = re.sub(r"01[016789][-\s.]?\d{3,4}[-\s.]?\d{4}", "010-****-****", text)
    t = re.sub(r"0\d{1,2}[-\s.)]\d{3,4}[-\s.]\d{4}", "0**-****-****", t)
    t = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "(이메일 가림)", t)
    t = re.sub(r"\d{8,}", "(긴 숫자 가림)", t)
    return t


def short(text, n=110):
    t = re.sub(r"\s+", " ", text).strip()
    return t if len(t) <= n else t[:n].rstrip() + "…"


def tokens(text):
    out = []
    for w in re.findall(r"[가-힣A-Za-z0-9]+", text):
        w = w.lower()
        for e in ENDINGS:
            if w.endswith(e) and len(w) - len(e) >= 2:
                w = w[: -len(e)]
                break
        for j in JOSA:
            if w.endswith(j) and len(w) - len(j) >= 2:
                w = w[: -len(j)]
                break
        if len(w) >= 2 and w not in STOPWORDS and not w.isdigit():
            out.append(w)
    return out


def pct(a, b):
    return f"{a / b * 100:,.1f}%" if b else "계산 불가"


def table(headers, rows):
    print("| " + " | ".join(headers) + " |")
    print("|" + "---|" * len(headers))
    for r in rows:
        print("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")


def split_option(opt):
    """'색상: 베이지 / 사이즈: Q' -> ['색상: 베이지', '사이즈: Q']"""
    parts = [p.strip() for p in re.split(r"\s*(?:/|\||,(?!\d))\s*", str(opt)) if p.strip()]
    return parts if len(parts) > 1 else []


def main():
    ap = argparse.ArgumentParser(description="리뷰 파일을 읽어 평점, 옵션, 주제별로 정리한다(읽기 전용).")
    ap.add_argument("path")
    ap.add_argument("--product-col", help="상품을 구분할 열 이름(예: 상품번호). 빼면 상품명 열을 찾는다")
    ap.add_argument("--text-col", help="리뷰 본문 열 이름(스크립트가 못 찾을 때)")
    ap.add_argument("--rating-col", help="평점 열 이름(스크립트가 못 찾을 때)")
    ap.add_argument("--min-len", type=int, default=10, help="주제, 자주 나오는 말 분석에 넣을 최소 글자 수(기본 10)")
    ap.add_argument("--min-reviews", type=int, default=20, help="상품별 판단에 필요한 최소 리뷰 수(기본 20)")
    ap.add_argument("--examples", type=int, default=3, help="주제마다 싣는 대표 리뷰 수(기본 3)")
    ap.add_argument("--top-words", type=int, default=20, help="자주 나오는 말 개수(기본 20)")
    a = ap.parse_args()

    df = read_any(a.path)
    m = {k: find(df, v) for k, v in COLS.items()}
    if a.product_col:
        m["product"] = find(df, [a.product_col])
        if m["product"] is None:
            sys.exit(f"--product-col '{a.product_col}' 열이 없습니다. 파일에 있는 열: " + ", ".join(map(str, df.columns)))
    if a.text_col:
        m["text"] = find(df, [a.text_col])
    if a.rating_col:
        m["rating"] = find(df, [a.rating_col])
    if m["text"] is None and m["title"] is not None:
        m["text"] = m["title"]
    missing = [n for k, n in (("text", "리뷰 본문"), ("rating", "평점")) if m[k] is None]
    if missing:
        print("## 열 이름을 알아보지 못했습니다\n")
        print("찾지 못한 열: " + ", ".join(missing))
        print("파일에 있는 열: " + ", ".join(map(str, df.columns)))
        print("\n리뷰 본문과 평점이 어느 열인지 사용자에게 물어본 뒤 --text-col, --rating-col 로 다시 돌리세요.")
        sys.exit(2)
    private_cols = [c for c in df.columns if norm(c) in {norm(p) for p in PRIVATE}]
    kind_col = find(df, KIND_COLS)

    d = pd.DataFrame(index=df.index)
    d["text"] = df[m["text"]].fillna("").astype(str).str.strip()
    if m["title"] and m["title"] != m["text"]:
        title = df[m["title"]].fillna("").astype(str).str.strip()
        d["text"] = (title + " " + d["text"]).str.strip()
    d["text"] = d["text"].map(mask)
    # 플랫폼이 리뷰 앞뒤에 자동으로 붙이는 문장은 지운다(자주 나오는 말을 흐림)
    d["text"] = d["text"].str.replace(BOILERPLATE, " ", regex=True).str.strip()
    d["rating"] = df[m["rating"]].map(parse_rating)
    d["product"] = df[m["product"]].fillna("(상품 이름 없음)").astype(str).str.strip() if m["product"] else "전체"
    d["option"] = df[m["option"]].fillna("").astype(str).str.strip().map(mask) if m["option"] else ""
    d["kind"] = df[kind_col].fillna("").astype(str).str.strip() if kind_col else ""
    # 똑같은 줄 판단에만 쓰고 결과에는 싣지 않는다
    d["_who"] = df[private_cols[0]].fillna("").astype(str) if private_cols else ""
    pid = find(df, ["상품번호", "상품 번호", "상품코드", "상품 코드", "product id", "product no"])
    d["date"] = pd.to_datetime(df[m["date"]].astype(str).str.replace(r"[./]", "-", regex=True).str.strip("- "),
                               errors="coerce") if m["date"] else pd.NaT

    n_all = len(d)
    if n_all == 0:
        sys.exit("머리글만 있고 리뷰 줄이 없습니다. 리뷰 관리 화면에서 기간을 넓혀 다시 내려받아 주세요.")
    bad_rating = d.rating.isna().sum()
    d = d[d.rating.notna()].copy()
    scale_note = ""
    mx = d.rating.max() if len(d) else 0
    if mx > 5 and mx <= 10:
        d["rating"] = d.rating / 2
        scale_note = "평점이 10점 만점으로 보여 2로 나눠 5점 만점으로 바꿨습니다."
    elif mx > 10:
        d["rating"] = d.rating / 20
        scale_note = "평점이 100점 만점으로 보여 20으로 나눠 5점 만점으로 바꿨습니다."
    d["star"] = d.rating.round().clip(1, 5).astype(int)
    d["low"] = d.rating <= LOW_MAX
    # 똑같은 줄: 작성자 열이 있으면 작성자까지 같을 때만, 없으면 10글자 이상 리뷰만 지운다
    # ("좋아요" 5점처럼 여러 고객이 같은 말을 쓴 짧은 리뷰를 한 건으로 줄이지 않으려고)
    key = ["product", "option", "text", "rating", "date", "_who"]
    dupmask = d.duplicated(subset=key)
    if not private_cols:
        dupmask &= d.text.str.len() >= 10
    dup = int(dupmask.sum())
    d = d[~dupmask]
    if d.empty:
        sys.exit("평점을 읽을 수 있는 리뷰가 한 줄도 없습니다. 평점 열에 숫자(1~5)나 별(★)이 있는지 확인해 주세요.")

    d["flat"] = d.text.str.replace(r"\s+", "", regex=True)
    d["topics"] = d.flat.map(lambda t: [k for k, ws in TOPICS.items() if any(w in t for w in ws)])
    longd = d[d.text.str.len() >= a.min_len]

    N = len(d)
    print("# 리뷰 분석 결과\n")
    print(f"- 파일: {a.path}")
    print(f"- 읽은 리뷰: {N:,}건 (파일의 {n_all:,}줄 중 평점을 못 읽은 {bad_rating:,}줄, 똑같은 줄 {dup:,}줄 제외)")
    print("- 알아본 열: " + ", ".join(f"{k}={v}" for k, v in m.items() if v))
    if private_cols:
        print("- 결과에 싣지 않은 열(작성자 개인 정보): " + ", ".join(private_cols))
    print("- 리뷰 본문과 옵션 속 전화번호, 이메일, 8자리 이상 숫자는 가렸습니다.")
    if scale_note:
        print(f"- {scale_note}")
    if m["date"] and d.date.notna().any():
        print(f"- 기간: {d.date.min():%Y-%m-%d} ~ {d.date.max():%Y-%m-%d}")
    print(f"- 낮은 평점: {LOW_MAX}점 이하(1~{LOW_MAX}점)")
    if kind_col and (d.kind != "").any():
        kc = d.kind.value_counts()
        print(f"- 리뷰 종류({kind_col}): " + ", ".join(f"{k} {v}건" for k, v in kc.items())
              + ". 모두 함께 계산했습니다. 나눠 보려면 사용자에게 묻습니다.")
    if pid and m["product"] and pid != m["product"]:
        pairs = df.loc[d.index, [pid, m["product"]]].drop_duplicates()
        multi = pairs.groupby(m["product"])[pid].nunique()
        multi = multi[multi > 1]
        if len(multi):
            print(f"- 주의: 상품명은 같은데 {pid}가 다른 상품이 있습니다({', '.join(multi.index.astype(str))}). "
                  f"--product-col {pid} 로 다시 돌려 보세요.")
    spon = d.flat.str.contains(SPONSORED, regex=True)
    if spon.any():
        rest = d[~spon]
        print(f"- 대가를 받았다고 밝힌 리뷰(체험단, 지원, 제공 등): {int(spon.sum()):,}건, 평균 {d[spon].rating.mean():.2f}점. "
              f"빼고 계산하면 평균 {rest.rating.mean():.2f}점, 낮은 평점 비율 {pct(rest.low.sum(), len(rest))}입니다. 표에는 함께 넣었습니다.")
    print(f"- 주제, 자주 나오는 말 분석: {a.min_len}글자 이상인 리뷰 {len(longd):,}건만 넣음 (짧은 리뷰 {N - len(longd):,}건은 평점 계산에만 넣음)")
    print(f"- 상품별 판단에 필요한 최소 리뷰: {a.min_reviews}건")

    # 1. 전체와 상품별 평점
    print("\n## 1. 상품별 평점\n")
    rows = []
    groups = list(d.groupby("product"))
    groups.sort(key=lambda x: -len(x[1]))
    for p, g in groups + [("전체", d)]:
        dist = g.star.value_counts()
        cell = " / ".join(f"{s}점 {dist.get(s, 0)}" for s in (5, 4, 3, 2, 1))
        judge = "" if p == "전체" else ("판단 보류(리뷰 적음)" if len(g) < a.min_reviews else "")
        rows.append([f"**{p}**" if p == "전체" else p, f"{len(g):,}건", f"{g.rating.mean():.2f}점",
                     f"{g.low.sum():,}건 ({pct(g.low.sum(), len(g))})", cell, judge])
    table(["상품", "리뷰 수", "평균 평점", "낮은 평점(1~3점)", "평점 분포(건)", "비고"], rows)
    few = [p for p, g in groups if len(g) < a.min_reviews]
    if few:
        print(f"\n리뷰가 {a.min_reviews}건 미만이라 좋고 나쁨을 말하기 이른 상품: " + ", ".join(few))

    # 2. 월별 추이
    if m["date"] and d.date.notna().any():
        print("\n## 2. 월별 추이\n")
        dd = d[d.date.notna()].copy()
        dd["month"] = dd.date.dt.strftime("%Y-%m")
        rows = []
        for mo, g in dd.groupby("month"):
            rows.append([mo, f"{len(g):,}건", f"{g.rating.mean():.2f}점", pct(g.low.sum(), len(g))])
        table(["월", "리뷰 수", "평균 평점", "낮은 평점 비율"], rows)
        if d.date.isna().any():
            print(f"\n작성일을 못 읽은 리뷰 {d.date.isna().sum():,}건은 이 표에서 뺐습니다.")
    else:
        print("\n## 2. 월별 추이\n\n작성일 열이 없어 계산하지 못했습니다.")

    # 3. 옵션별 평점
    print("\n## 3. 옵션별 평점\n")
    if not m["option"] or not (d.option != "").any():
        print("옵션 열이 없거나 비어 있어 계산하지 못했습니다.")
    else:
        print("옵션 리뷰가 5건 이상이고, 낮은 평점 비율이 같은 상품 전체보다 20%p 넘게 높거나 "
              "(낮은 평점 3건 이상이면서) 상품 전체 비율의 2배 이상이면 '몰림'으로 표시합니다.\n")
        flagged = []
        for p, g in groups:
            if not (g.option != "").any():
                continue
            base = g.low.mean()
            units = []  # (구분, 옵션 값, 해당 리뷰)
            parts = g.option.map(split_option)
            if parts.map(len).max() > 1:
                # 옵션이 '색상: A / 사이즈: Q'처럼 여러 칸이면 칸마다 먼저 본다(조합은 너무 잘게 나뉜다)
                exploded = g.assign(part=parts).explode("part").dropna(subset=["part"])
                for o, og in exploded.groupby("part"):
                    units.append(("옵션 값", o, og))
            hidden = 0
            for o, og in g[g.option != ""].groupby("option"):
                if units and len(og) < 5:
                    hidden += 1  # 칸별 표가 있으면 5건 미만 조합은 표에서 뺀다
                    continue
                units.append(("옵션 전체", o, og))
            rows = []
            for kind, o, og in units:
                lowr = og.low.mean()
                mark = ""
                # 몰림: 낮은 평점 비율이 상품 전체보다 20%p 넘게 높거나,
                # 평점이 대체로 높은 상품에서 낮은 평점 3건 이상이고 상품 전체 비율의 2배 이상
                if len(og) >= 5 and (lowr - base > 0.20 or (og.low.sum() >= 3 and base > 0 and lowr >= 2 * base)):
                    mark = "몰림"
                    lowtop = Counter(t for ts in og[og.low & (og.text.str.len() >= a.min_len)].topics for t in ts).most_common(3)
                    flagged.append([p, o, f"{len(og)}건", pct(og.low.sum(), len(og)), pct(g.low.sum(), len(g)),
                                    ", ".join(f"{t} {c}건" for t, c in lowtop) or "주제 없음"])
                rows.append([kind, o, f"{len(og):,}건", f"{og.rating.mean():.2f}점", pct(og.low.sum(), len(og)), mark])
            print(f"### {p} (상품 전체 낮은 평점 비율 {pct(g.low.sum(), len(g))})\n")
            table(["구분", "옵션", "리뷰 수", "평균 평점", "낮은 평점 비율", "표시"], rows)
            if hidden:
                print(f"\n리뷰 5건 미만인 옵션 조합 {hidden}개는 표에서 뺐습니다(위 '옵션 값' 줄에는 들어 있음).")
            print()
        print("### 낮은 평점이 몰린 옵션\n")
        if flagged:
            table(["상품", "옵션", "리뷰 수", "이 옵션 낮은 평점 비율", "상품 전체 낮은 평점 비율", "낮은 평점 리뷰의 주제"], flagged)
        else:
            print("해당 없음")

    # 4. 주제별
    print("\n## 4. 주제별 건수(주제 사전으로 1차 분류)\n")
    print("한 리뷰가 여러 주제에 들어갈 수 있어 건수를 더하면 리뷰 수보다 많습니다. 한 문제(예: 배송 중 파손)가 배송, 포장, 품질 불량처럼 여러 주제로 나뉘어 잡히기도 합니다. 낱말이 들어 있는지로만 분류해 칭찬과 불만을 가리지 않으니, 낮은 평점 비율과 대표 리뷰를 함께 봅니다.\n")
    L = len(longd)
    rows = []
    stats = []
    for t in TOPICS:
        sub = longd[longd.topics.map(lambda ts: t in ts)]
        if not len(sub):
            continue
        stats.append((t, sub))
        rows.append([t, f"{len(sub):,}건", pct(len(sub), L), f"{sub.low.sum():,}건", pct(sub.low.sum(), len(sub)),
                     f"{sub.rating.mean():.2f}점"])
    none = longd[longd.topics.map(len) == 0]
    rows.sort(key=lambda r: -int(r[1].replace(",", "").replace("건", "")))
    rows.append(["(주제 없음)", f"{len(none):,}건", pct(len(none), L), f"{none.low.sum():,}건",
                 pct(none.low.sum(), len(none)), f"{none.rating.mean():.2f}점" if len(none) else "-"])
    table(["주제", "리뷰 수", f"분석한 리뷰 {L:,}건 중", "그중 낮은 평점", "낮은 평점 비율", "평균 평점"], rows)
    print(f"\n이 표의 분모({a.min_len}글자 이상 리뷰 {L:,}건)로 계산한 낮은 평점 비율은 {pct(longd.low.sum(), L)}입니다(1장의 전체 비율과 분모가 다름). 이보다 높은 주제가 불만 후보, 낮고 건수가 많은 주제가 칭찬 후보입니다.")

    print("\n### 주제별 대표 리뷰\n")
    print("작성자 정보는 싣지 않습니다. 낮은 평점(1~3점)과 높은 평점(4~5점)에서 각각 글이 긴 리뷰를 고르되, 앞 주제에 이미 실은 리뷰는 뒤로 미뤘습니다.\n")
    stats.sort(key=lambda x: -x[1].low.sum())
    # 같은 리뷰가 여러 주제에 되풀이되지 않게 아직 안 실은 리뷰를 먼저 고른다.
    # 낮은 평점은 낮은 평점이 많은 주제부터, 높은 평점은 높은 평점이 많은 주제부터 골라
    # 칭찬 리뷰가 불만 주제에 먼저 쓰여 칭찬 주제에서 빠지는 일을 줄인다.
    def pick_all(pool_of, order, k):
        used, out = set(), {}
        for t, sub in order:
            df_ = pool_of(sub)
            if not len(df_) or k <= 0:
                out[t] = df_.head(0)
                continue
            df_ = df_.assign(n=df_.text.str.len(), u=[i in used for i in df_.index]).sort_values(["u", "n"], ascending=[True, False])
            out[t] = df_.head(k)
            used.update(out[t].index)
        return out

    low_pick = pick_all(lambda x: x[x.low], sorted(stats, key=lambda x: -x[1].low.sum()), a.examples)
    high_pick = pick_all(lambda x: x[~x.low], sorted(stats, key=lambda x: -(~x[1].low).sum()), max(1, a.examples - 1))
    for t, sub in stats:
        print(f"**{t}** ({len(sub)}건, 낮은 평점 {sub.low.sum()}건)\n")
        for _, r in pd.concat([low_pick[t], high_pick[t]]).iterrows():
            opt = f", {r.option}" if r.option else ""
            print(f"- {r.star}점, {r['product']}{opt}: \"{short(r.text)}\"")
        print()
    if len(none):
        print(f"**(주제 없음)** 예시: 사전에 없는 주제가 있는지 확인합니다.\n")
        for _, r in none.assign(n=lambda x: x.text.str.len()).sort_values(["low", "n"], ascending=False).head(5).iterrows():
            opt = f", {r.option}" if r.option else ""
            print(f"- {r.star}점, {r['product']}{opt}: \"{short(r.text)}\"")
        print()

    # 답이 필요한 리뷰
    need = d[d.flat.map(lambda t: any(w in t for w in NEED_REPLY))]
    safety = longd[longd.topics.map(lambda ts: "안전" in ts)]
    print("## 안전 관련 리뷰(건수와 상관없이 먼저 볼 것)\n")
    if len(safety):
        print("스파크, 탄내, 과열, 감전 같은 말이 든 리뷰입니다. 낮은 평점 리뷰는 한 건이라도 상품 담당자와 CS가 바로 확인합니다.\n")
        sl = safety[safety.low]
        for _, r in sl.iterrows():
            opt = f", {r.option}" if r.option else ""
            day = r.date.strftime("%Y-%m-%d") if pd.notna(r.date) else "날짜 모름"
            print(f"- {r.star}점, {r['product']}{opt}, {day}: \"{short(r.text)}\"")
        if not len(sl):
            print("낮은 평점 리뷰 중에는 없습니다.")
        hi = len(safety) - len(sl)
        if hi:
            print(f"\n높은 평점(4~5점) 리뷰 {hi}건에도 같은 말이 있습니다. \"과열되면 자동 차단\"처럼 기능 설명인 경우가 많지만, "
                  "\"그을음이 묻어 왔다\"처럼 별점은 높아도 확인할 내용이 섞일 수 있어 원문을 한 번 읽습니다.")
    else:
        print("해당 없음")
    print()

    print("## 답이나 연락을 바라는 리뷰(CS가 먼저 볼 것)\n")
    if len(need):
        for _, r in need.iterrows():
            opt = f", {r.option}" if r.option else ""
            print(f"- {r.star}점, {r['product']}{opt}: \"{short(r.text)}\"")
    else:
        print("해당 없음")
    print()

    # 5. 자주 나오는 말
    print("## 5. 자주 나오는 말\n")
    print("형태소 분석기 없이 조사만 간단히 떼고 뜻이 약한 말을 뺀 결과라 어색한 말이 섞일 수 있습니다.\n")
    lw = Counter(w for t in longd[longd.low].text for w in set(tokens(t)))
    hw = Counter(w for t in longd[~longd.low].text for w in set(tokens(t)))
    lo_rows = lw.most_common(a.top_words)
    hi_rows = hw.most_common(a.top_words)
    rows = []
    for i in range(max(len(lo_rows), len(hi_rows))):
        l = f"{lo_rows[i][0]} ({lo_rows[i][1]}건)" if i < len(lo_rows) else ""
        h = f"{hi_rows[i][0]} ({hi_rows[i][1]}건)" if i < len(hi_rows) else ""
        rows.append([i + 1, l, h])
    print(f"낮은 평점 리뷰 {longd.low.sum():,}건, 높은 평점 리뷰 {(~longd.low).sum():,}건에서, 그 말이 들어간 리뷰 수입니다.\n")
    table(["순위", "낮은 평점(1~3점)에서", "높은 평점(4~5점)에서"], rows)

    # 6. 원문 샘플
    print("\n## 6. 원문 샘플(주제를 다듬을 때 읽을 것)\n")
    step = max(1, len(longd) // 15)
    for _, r in longd.iloc[::step].head(15).iterrows():
        opt = f", {r.option}" if r.option else ""
        print(f"- {r.star}점, {r['product']}{opt}: \"{short(r.text, 150)}\"")


if __name__ == "__main__":
    main()
