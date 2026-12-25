#!/usr/bin/env python3
"""카페24, 네이버 스마트스토어 관리자 화면에서 내려받은 주문, 상품, 문의 파일(엑셀, CSV)을 읽어
운영 점검 결과를 Markdown으로 출력한다.

읽기 전용이다. 어떤 쇼핑몰 계정에도 접속하지 않고, 파일만 읽는다.
이름, 전화번호, 주소 같은 개인정보 열은 결과에 내보내지 않는다. 주문은 주문번호로만 가리킨다.

사용법:
  python3 store_report.py 주문.xlsx 상품.csv 문의.csv [--kind orders|products|inquiries]
                          [--today 2026-12-24] [--late-days 2] [--low-stock 5] [--min-orders 3] [--top 30]
"""
import argparse
import csv
import io
import os
import re
import sys
from datetime import datetime, timedelta

import pandas as pd

# ---------------------------------------------------------------------------
# 동의어 사전: 표준 이름 -> 파일마다 다르게 적는 열 이름들
# ---------------------------------------------------------------------------
ORDER_COLS = {
    "item_id": ["상품주문번호", "품목별 주문번호", "주문상품번호", "품주번호", "order item code"],
    "order_id": ["주문번호", "주문 번호", "order id", "order no"],
    "status": ["주문상태", "주문 상태", "배송상태", "처리상태", "order status"],
    "detail": ["주문세부상태", "주문 세부상태", "세부상태"],
    "claim": ["클레임상태", "클레임 상태", "cs상태", "취소/반품/교환 상태", "클레임"],
    "order_date": ["주문일시", "주문일", "주문일자", "주문 일시", "order date"],
    "paid_date": ["결제일", "결제일시", "결제완료일", "입금확인일", "입금일", "결제 일시", "payment date"],
    "shipped_date": ["발송처리일", "발송일", "발송일시", "배송시작일", "출고일", "송장입력일", "배송시작일시"],
    "due_date": ["발송기한"],
    "product": ["상품명", "주문상품명", "product name"],
    "option": ["옵션정보", "상품옵션", "옵션", "옵션명"],
    "qty": ["수량", "주문수량", "구매수량", "quantity"],
    "amount": ["최종 상품별 총 주문금액", "상품별 총 주문금액", "총 주문금액", "실결제금액", "결제금액",
               "총 결제금액", "상품구매금액", "주문금액", "판매금액", "금액"],
}
PRODUCT_COLS = {
    "product_id": ["상품번호", "상품코드", "원상품번호", "product code", "product no"],
    "own_code": ["자체 상품코드", "판매자 상품코드", "판매자상품코드", "자체상품코드"],
    "product": ["상품명", "product name"],
    "option": ["품목명", "옵션", "옵션정보", "옵션명", "옵션값"],
    "stock": ["재고수량", "재고 수량", "재고", "옵션재고수량", "stock"],
    "price": ["판매가", "판매가격", "판매 가격", "price"],
    "list_price": ["소비자가", "정가", "소비자 가격"],
    "sale_status": ["판매상태", "판매 상태", "상품상태", "상품 상태"],
    "display": ["진열상태", "진열 상태", "전시상태", "전시 상태", "노출상태"],
}
INQUIRY_COLS = {
    "inquiry_id": ["문의번호", "글번호", "게시물번호", "번호"],
    "date": ["문의일시", "문의일", "작성일시", "작성일", "등록일", "등록일시"],
    "status": ["답변상태", "답변 상태", "처리상태", "답변여부"],
    "answer_date": ["답변일시", "답변일", "답변 일시", "처리일시"],
    "type": ["문의유형", "문의 유형", "문의분류", "분류", "유형"],
    "title": ["제목", "문의제목"],
    "body": ["문의내용", "내용", "문의 내용", "본문"],
    "product": ["상품명"],
    "order_ref": ["주문번호", "상품주문번호"],
}
KINDS = {"orders": ORDER_COLS, "products": PRODUCT_COLS, "inquiries": INQUIRY_COLS}
KIND_KO = {"orders": "주문", "products": "상품", "inquiries": "문의"}
# 종류를 가를 때 크게 보는 열(이게 있으면 그 종류일 가능성이 높음)
KIND_MARKERS = {
    "orders": ["status", "paid_date", "order_date", "item_id", "shipped_date", "qty", "amount"],
    "products": ["stock", "price", "sale_status", "display", "list_price"],
    "inquiries": ["status", "answer_date", "body", "title", "type"],
}

# 개인정보 열: 이름에 이 말이 들어가면 결과에 내보내지 않는다
PII_WORDS = ["구매자명", "수취인", "주문자", "수령인", "받는분", "받는 분", "작성자", "고객명", "회원명", "이름",
             "연락처", "전화", "휴대", "핸드폰", "주소", "배송지", "우편번호", "아이디", "구매자id", "회원id",
             "이메일", "email", "통관", "주민", "배송메세지", "배송메시지", "배송 메세지", "요청사항"]

STATUS_ORDER = ["결제대기", "결제완료", "배송준비", "배송중", "배송완료", "구매확정", "취소", "반품", "교환", "기타"]
# 앞에서부터 먼저 맞는 것으로 분류한다(클레임이 배송 상태보다 먼저)
STATUS_RULES = [
    ("취소", ["취소"]),
    ("반품", ["반품", "환불"]),
    ("교환", ["교환"]),
    ("구매확정", ["구매확정"]),
    ("배송완료", ["배송완료"]),
    ("배송중", ["배송중", "배송 중", "delivering", "shipping"]),
    ("배송준비", ["발송대기", "배송준비", "상품준비", "배송대기", "발주확인", "배송보류", "출고대기"]),
    ("결제완료", ["결제완료", "신규주문", "입금확인", "payed", "paid"]),
    ("결제대기", ["결제대기", "입금전", "입금대기", "미입금"]),
]

INQUIRY_RULES = [
    ("교환반품", ["교환", "반품", "환불", "취소", "불량", "파손", "하자", "오배송", "잘못 왔", "잘못왔"]),
    ("결제", ["결제", "카드", "입금", "무통장", "영수증", "계산서", "할부", "적립금", "포인트", "쿠폰", "가상계좌"]),
    ("배송", ["배송", "도착", "발송", "출고", "택배", "송장", "언제 와", "언제와", "언제 오", "안 와", "안와",
             "안 오", "받을 수", "받을수"]),
    ("상품", ["사이즈", "크기", "재질", "소재", "색상", "컬러", "재입고", "용량", "사용법", "세탁", "성분",
             "호환", "두께", "무게", "구성", "몇 장", "몇장"]),
]


# ---------------------------------------------------------------------------
# 파일 읽기
# ---------------------------------------------------------------------------
def norm(s):
    s = re.sub(r"\(.*?\)|\[.*?\]", "", str(s))  # 총비용(원) -> 총비용
    return re.sub(r"[\s_]+", " ", s.strip().lower())


ALL_KNOWN = {norm(x) for cols in KINDS.values() for v in cols.values() for x in v}


def fail(msg, code=2):
    print("## 파일을 읽지 못했습니다\n")
    print(msg)
    sys.exit(code)


def read_any(path):
    if not os.path.exists(path):
        fail(f"`{path}` 파일이 없습니다. 경로를 다시 확인해 주세요.")
    if os.path.getsize(path) == 0:
        fail(f"`{path}` 파일이 비어 있습니다(0바이트). 관리자 화면에서 다시 내려받아 주세요.")
    low = path.lower()
    if low.endswith(".xls"):
        fail(f"`{path}`는 옛 엑셀 형식(.xls)입니다. 엑셀에서 열어 '다른 이름으로 저장'으로 .xlsx 또는 CSV로 저장한 뒤 "
             "다시 올려 주세요.")
    if low.endswith((".xlsx", ".xlsm")):
        try:
            raw = pd.read_excel(path, header=None, dtype=str)
        except Exception as e:  # 비밀번호가 걸린 파일, 깨진 파일
            fail(f"`{path}` 엑셀 파일을 열지 못했습니다({type(e).__name__}). 내려받을 때 비밀번호를 걸었다면 엑셀에서 "
                 "비밀번호를 풀고 다시 저장해 주세요. 그래도 안 되면 CSV로 저장해 올려 주세요.")
    else:
        data = open(path, "rb").read()
        for enc in ("utf-8-sig", "cp949", "euc-kr", "utf-16"):
            try:
                text = data.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        else:
            fail(f"`{path}`의 글자 인코딩을 읽지 못했습니다. UTF-8 또는 CP949 CSV로 다시 저장해 주세요.")
        sep = "\t" if text.count("\t") > text.count(",") else ","
        rows = [r for r in csv.reader(io.StringIO(text), delimiter=sep)]
        width = max((len(r) for r in rows), default=0)
        raw = pd.DataFrame([r + [None] * (width - len(r)) for r in rows], dtype=str)
    raw = raw.dropna(how="all")
    if raw.empty:
        fail(f"`{path}`에 내용이 없습니다. 관리자 화면에서 조회 기간을 넓혀 다시 내려받아 주세요.")
    # 맨 위 제목 줄을 건너뛰고, 아는 열 이름이 가장 많은 줄을 머리글로 고른다
    best, best_hits = 0, -1
    for i in range(min(15, len(raw))):
        hits = sum(norm(c) in ALL_KNOWN for c in raw.iloc[i].tolist() if c is not None)
        if hits > best_hits:
            best, best_hits = i, hits
    df = raw.iloc[best + 1:].copy()
    df.columns = [str(c).strip() if c is not None else f"열{j + 1}" for j, c in enumerate(raw.iloc[best].tolist())]
    df = df.dropna(how="all")
    df = df[~df.apply(lambda r: all(str(v).strip() in ("", "None", "nan") for v in r), axis=1)]
    return df


def find(df, names, used=()):
    cols = {norm(c): c for c in df.columns if c not in used}
    for n in names:
        if norm(n) in cols:
            return cols[norm(n)]
    return None


def is_pii(col):
    c = norm(col).replace(" ", "")
    return any(w.replace(" ", "") in c for w in PII_WORDS)


def map_cols(df, spec):
    m, used = {}, set()
    for k, names in spec.items():
        c = find(df, names, used)
        if c is not None and is_pii(c):
            c = None
        m[k] = c
        if c is not None:
            used.add(c)
    return m


def guess_kind(df):
    scores = {}
    for kind, spec in KINDS.items():
        m = map_cols(df, spec)
        scores[kind] = sum(1 for k in KIND_MARKERS[kind] if m.get(k))
    # 문의 파일은 '답변' 관련 열이 결정적이다
    im = map_cols(df, INQUIRY_COLS)
    if im["answer_date"] or (im["status"] and "답변" in str(im["status"])) or im["body"]:
        scores["inquiries"] += 3
    pm = map_cols(df, PRODUCT_COLS)
    om = map_cols(df, ORDER_COLS)
    if pm["stock"] and not (om["paid_date"] or om["order_date"]):
        scores["products"] += 3
    if om["paid_date"] or om["order_date"]:
        scores["orders"] += 2
    kind = max(scores, key=scores.get)
    return kind, scores


# ---------------------------------------------------------------------------
# 공통 도우미
# ---------------------------------------------------------------------------
def to_num(s):
    return pd.to_numeric(s.astype(str).str.replace(r"[,원₩\s]", "", regex=True)
                         .replace({"-": None, "": None, "nan": None, "None": None}), errors="coerce")


def to_dt(s):
    s = s.astype(str).str.strip().replace({"": None, "nan": None, "None": None, "-": None})
    s = s.str.replace(r"\s*\(.\)\s*", " ", regex=True)  # 2026.12.20(금) 같은 요일 표시 제거
    s = s.str.replace(".", "-", regex=False).str.rstrip("-")
    return pd.to_datetime(s, errors="coerce")


def money(x):
    return "계산 불가" if pd.isna(x) else f"{x:,.0f}원"


def pct(a, b):
    return "계산 불가" if not b else f"{a / b * 100:,.1f}%"


def cell(v):
    v = "" if v is None or (isinstance(v, float) and pd.isna(v)) else str(v)
    return v.replace("|", "/").replace("\n", " ").strip()


def mask_text(t, n=40):
    t = cell(t)
    t = re.sub(r"(?<!\d)(\+82[-\s.]?|0)(1[016789]|2|[3-6][1-5]|70|50\d)[-\s.)]?\d{3,4}[-\s.]?\d{4}(?!\d)", "[전화번호 가림]", t)
    t = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[이메일 가림]", t)
    return t if len(t) <= n else t[:n] + "..."


def table(df_, heads, top):
    if df_.empty:
        print("해당 없음")
        return
    print("| " + " | ".join(heads) + " |")
    print("|" + "---|" * len(heads))
    for _, r in df_.head(top).iterrows():
        print("| " + " | ".join(cell(r[h]) for h in heads) + " |")
    if len(df_) > top:
        print(f"\n외 {len(df_) - top:,}건(표에는 {top}건만 실음)")


def header(path, kind, df, m, kind_note):
    print(f"\n# {KIND_KO[kind]} 파일 점검: {os.path.basename(path)}\n")
    print(f"- 파일 종류: {KIND_KO[kind]} ({kind_note})")
    print(f"- 읽은 행: {len(df):,}줄(제목 줄 제외)")
    print("- 알아본 열: " + (", ".join(f"{k}={v}" for k, v in m.items() if v) or "없음"))
    pii = [c for c in df.columns if is_pii(c)]
    if pii:
        print(f"- 개인정보로 보고 결과에서 뺀 열: {', '.join(pii)} ({len(pii)}개)")


# ---------------------------------------------------------------------------
# 주문
# ---------------------------------------------------------------------------
def classify_status(row_text):
    t = row_text.lower()
    for bucket, words in STATUS_RULES:
        if any(w in t for w in words):
            return bucket
    return "기타"


def report_orders(path, df, a, today, kind_note):
    m = map_cols(df, ORDER_COLS)
    header(path, "orders", df, m, kind_note)
    if not (m["status"] or m["detail"] or m["claim"]):
        print("\n## 주문 상태 열을 알아보지 못했습니다\n")
        print("파일에 있는 열: " + ", ".join(c for c in df.columns if not is_pii(c)))
        print("\n어느 열이 주문 상태인지 사용자에게 물어보세요.")
        sys.exit(2)
    key = m["item_id"] or m["order_id"]
    t = pd.DataFrame(index=df.index)
    idname = "상품주문번호" if m["item_id"] else "주문번호"
    t[idname] = df[key].map(cell) if key else [f"{i + 1}번째 줄" for i in range(len(df))]
    t["주문번호"] = t[idname]
    t["묶음주문번호"] = df[m["order_id"]].map(cell) if m["order_id"] else t["주문번호"]
    texts = df[[c for c in (m["status"], m["detail"], m["claim"]) if c]].fillna("").astype(str).agg(
        lambda r: " ".join(dict.fromkeys(v.strip() for v in r if v.strip() and v.strip() not in ("nan", "None"))), axis=1)
    t["원래 상태"] = texts.str.strip()
    t["상태"] = texts.map(classify_status)
    t["상품명"] = df[m["product"]].map(cell) if m["product"] else "(상품명 열 없음)"
    t["금액"] = to_num(df[m["amount"]]) if m["amount"] else float("nan")
    t["주문일"] = to_dt(df[m["order_date"]]) if m["order_date"] else pd.NaT
    t["결제일"] = to_dt(df[m["paid_date"]]) if m["paid_date"] else pd.NaT
    t["발송일"] = to_dt(df[m["shipped_date"]]) if m["shipped_date"] else pd.NaT
    t["발송기한"] = to_dt(df[m["due_date"]]) if m["due_date"] else pd.NaT
    if m["item_id"] and m["order_id"]:
        print(f"- 한 줄 = 상품주문 1건. 묶음 주문(주문번호 기준) {t['묶음주문번호'].nunique():,}건")
    print(f"- 기준일: {today:%Y-%m-%d}, 발송 지연 기준: 결제 뒤 {a.late_days}일 넘게 발송 안 됨(달력 날짜 기준, 주말 포함)")

    # 1. 상태별 건수
    print("\n## 상태별 건수\n")
    cnt = t["상태"].value_counts()
    print("| 상태 | 건수 | 비율 | 파일의 원래 상태 값 |\n|---|---|---|---|")
    for s in STATUS_ORDER:
        if s in cnt or s in ("결제완료", "배송준비", "배송중", "배송완료", "취소", "반품", "교환"):
            n = int(cnt.get(s, 0))
            raw_vals = t[t["상태"] == s]["원래 상태"].value_counts()
            rv = ", ".join(f"{k}({v}건)" for k, v in raw_vals.items())
            print(f"| {s} | {n:,}건 | {pct(n, len(t))} | {cell(rv)} |")
    print(f"| 합계 | {len(t):,}건 | 100.0% | |")
    print("\n분류 규칙: 주문상태, 주문세부상태, 클레임상태를 이어 붙여 취소, 반품, 교환을 먼저 보고, 그다음 배송 단계로 "
          "나눴습니다. '배송준비'에는 발송대기, 상품준비중, 배송대기, 발주확인이 들어갑니다. 스마트스토어의 신규주문"
          "(발주확인 전)은 '결제완료'로 분류합니다.")
    other = t[t["상태"] == "기타"]["원래 상태"].value_counts()
    if len(other):
        print("\n'기타'로 분류된 원래 상태 값: " + ", ".join(f"{k}({v}건)" for k, v in other.items()))

    # 2. 발송 지연
    print(f"\n## 발송 지연: 결제 뒤 {a.late_days}일 넘게 발송 안 된 주문\n")
    waiting = t[t["상태"].isin(["결제완료", "배송준비"]) & t["발송일"].isna()].copy()
    if not m["paid_date"] and not m["order_date"]:
        print("결제일, 주문일 열이 없어 계산하지 못했습니다.")
    else:
        base = t["결제일"].where(t["결제일"].notna(), t["주문일"])
        waiting["경과일"] = (pd.Timestamp(today) - base[waiting.index].dt.normalize()).dt.days
        late = waiting[waiting["경과일"] > a.late_days].sort_values("경과일", ascending=False)
        late["결제일시"] = base[late.index].dt.strftime("%Y-%m-%d %H:%M")
        late["경과일"] = late["경과일"].map(lambda d: f"{int(d)}일")
        def due_label(d):
            if pd.isna(d):
                return ""
            if d.normalize() < pd.Timestamp(today):
                return f"지남({d:%m-%d})"
            if d.normalize() == pd.Timestamp(today):
                return "오늘 마감"
            return f"{d:%m-%d}"
        late["발송기한"] = [due_label(d) for d in t.loc[late.index, "발송기한"]] if m["due_date"] else "기한 열 없음"
        print(f"아직 발송 안 된 주문(결제완료, 배송준비) {len(waiting):,}건 중 {len(late):,}건이 {a.late_days}일을 넘었습니다.\n")
        cols = [idname] + (["묶음주문번호"] if m["item_id"] and m["order_id"] else []) + \
            ["상품명", "결제일시", "경과일", "원래 상태", "발송기한"]
        table(late.rename(columns={}), cols, a.top)
        if m["due_date"]:
            dd = waiting["발송기한"].dt.normalize()
            over = waiting[waiting["발송기한"].notna() & (dd < pd.Timestamp(today))]
            due_today = waiting[waiting["발송기한"].notna() & (dd == pd.Timestamp(today))]
            print(f"\n발송 안 된 주문 중 파일의 발송기한을 이미 넘긴 주문: {len(over):,}건, 기한이 오늘인 주문: {len(due_today):,}건"
                  "(지연 기준을 안 넘었어도 포함)")
            extra = due_today[~due_today.index.isin(late.index)]
            if len(extra):
                print("\n지연 기준은 안 넘었지만 기한이 오늘인 주문: " + ", ".join(extra[idname].tolist()))

    # 2-1. 처리를 기다리는 클레임
    print("\n## 처리를 기다리는 취소, 반품, 교환 요청\n")
    pend_mask = t["상태"].isin(["취소", "반품", "교환"]) & t["원래 상태"].str.contains("요청|신청|접수|보류|대기", regex=True) \
        & ~t["원래 상태"].str.contains("완료|철회", regex=True)
    pend = t[pend_mask]
    print(f"상태에 요청, 신청, 접수, 보류, 대기가 들어 있고 완료, 철회는 없는 줄: {len(pend):,}건. 승인, 거부, 회수 접수를 "
          "관리자 화면에서 처리해야 합니다.\n")
    table(pend, [idname, "상품명", "상태", "원래 상태"], a.top)

    # 3. 취소, 반품 비율이 높은 상품
    print("\n## 취소, 반품 비율이 높은 상품\n")
    valid = t[t["상태"] != "결제대기"]
    claim = valid["상태"].isin(["취소", "반품"])
    overall = claim.mean() if len(valid) else 0
    print(f"전체 취소, 반품 비율: {pct(claim.sum(), len(valid))} ({len(valid):,}건 중 {int(claim.sum()):,}건, 결제대기 제외). "
          f"주문 {a.min_orders}건 이상인 상품 중 전체 비율보다 높은 상품만 골랐습니다. 아직 끝나지 않은 취소, 반품 요청도 "
          "포함합니다.\n")
    g = valid.assign(취소=valid["상태"].eq("취소"), 반품=valid["상태"].eq("반품"), 교환=valid["상태"].eq("교환")) \
        .groupby("상품명").agg(주문=("상태", "size"), 취소=("취소", "sum"), 반품=("반품", "sum"), 교환=("교환", "sum"))
    g["비율"] = (g["취소"] + g["반품"]) / g["주문"]
    hi = g[(g["주문"] >= a.min_orders) & (g["비율"] > overall) & (g["취소"] + g["반품"] > 0)] \
        .sort_values(["비율", "주문"], ascending=False).reset_index()
    hi["주문 건수"] = hi["주문"].map(lambda x: f"{x:,}건")
    for c in ("취소", "반품", "교환"):
        hi[c] = hi[c].map(lambda x: f"{int(x):,}건")
    hi["취소+반품 비율"] = hi["비율"].map(lambda x: f"{x * 100:,.1f}%")
    table(hi, ["상품명", "주문 건수", "취소", "반품", "교환", "취소+반품 비율"], a.top)
    few = g[g["주문"] < a.min_orders]
    if len(few):
        print(f"\n주문이 {a.min_orders}건 미만이라 판단을 미룬 상품: {len(few):,}개")

    # 4. 날짜별 매출과 주문 수, 객단가
    print("\n## 날짜별 매출과 주문 수\n")
    day = t["주문일"].where(t["주문일"].notna(), t["결제일"])
    if not m["amount"] or day.isna().all():
        print("금액 열이나 날짜 열이 없어 계산하지 못했습니다.")
        return
    sold = t[~t["상태"].isin(["취소", "반품", "결제대기"])].copy()
    sold["날짜"] = day[sold.index].dt.strftime("%Y-%m-%d")
    d = sold.groupby("날짜").agg(매출=("금액", "sum"), 주문=("묶음주문번호", "nunique"), 상품주문=("주문번호", "size"))
    basis = "주문일" if m["order_date"] else "결제일"
    print(f"날짜 = {basis} 기준. 매출 = 금액 열 합계(취소, 반품, 결제대기 제외, 교환은 포함). "
          "주문 수 = 서로 다른 주문번호 개수. 객단가 = 매출 / 주문 수.\n")
    print("| 날짜 | 매출 | 주문 수 | 상품주문 수 | 객단가 |\n|---|---|---|---|---|")
    for dt_, r in d.iterrows():
        print(f"| {dt_} | {money(r['매출'])} | {int(r['주문']):,}건 | {int(r['상품주문']):,}건 | {money(r['매출'] / r['주문'])} |")
    tot, orders = sold["금액"].sum(), sold["묶음주문번호"].nunique()
    print(f"| 합계 | {money(tot)} | {orders:,}건 | {len(sold):,}건 | {money(tot / orders if orders else float('nan'))} |")
    lost = t[t["상태"].isin(["취소", "반품"])]["금액"].sum()
    print(f"\n취소, 반품으로 빠진 금액: {money(lost)} (매출에서 제외함)")
    if m["amount"] and "결제" not in m["amount"] and "주문금액" not in m["amount"]:
        print(f"\n주의: 금액 열로 '{m['amount']}'을 썼습니다. 실제 결제금액과 다를 수 있으니 사용자에게 확인하세요.")


# ---------------------------------------------------------------------------
# 상품
# ---------------------------------------------------------------------------
YES = {"y", "t", "true", "판매함", "판매중", "진열함", "전시중", "노출", "on", "sale", "1"}
NO_WORDS = ["n", "f", "false", "판매안함", "판매중지", "판매 중지", "진열안함", "전시중지", "전시 중지", "suspension",
            "중지", "미진열", "숨김", "off", "0", "판매종료", "판매금지"]


def is_off(v):
    v = norm(v)
    if v in ("", "nan", "none"):
        return False
    return v in NO_WORDS or any(w in v for w in NO_WORDS if len(w) > 2)


def report_products(path, df, a, today, kind_note):
    m = map_cols(df, PRODUCT_COLS)
    header(path, "products", df, m, kind_note)
    if not (m["stock"] or m["price"] or m["sale_status"]):
        print("\n## 재고, 가격, 판매상태 열을 알아보지 못했습니다\n")
        print("파일에 있는 열: " + ", ".join(df.columns))
        print("\n어느 열이 재고 수량과 판매가인지 사용자에게 물어보세요.")
        sys.exit(2)
    t = pd.DataFrame(index=df.index)
    key = m["product_id"] or m["own_code"]
    t["상품코드"] = df[key].map(cell) if key else ""
    name = df[m["product"]].map(cell) if m["product"] else pd.Series("(상품명 열 없음)", index=df.index)
    if m["option"]:
        opt = df[m["option"]].map(cell)
        name = name + opt.map(lambda o: f" / {o}" if o and o not in ("nan", "None", "-") else "")
    t["상품명"] = name
    t["재고"] = to_num(df[m["stock"]]) if m["stock"] else float("nan")
    t["판매가"] = to_num(df[m["price"]]) if m["price"] else float("nan")
    t["소비자가"] = to_num(df[m["list_price"]]) if m["list_price"] else float("nan")
    t["판매상태"] = df[m["sale_status"]].map(cell) if m["sale_status"] else ""
    t["진열상태"] = df[m["display"]].map(cell) if m["display"] else ""
    off = t["판매상태"].map(is_off) | t["진열상태"].map(is_off)
    soldout_word = t["판매상태"].str.contains("품절", na=False)
    print(f"- 재고 적음 기준: {a.low_stock}개 이하(0개는 품절로 따로 봄)")

    def show(title, sub, cols, note=""):
        print(f"\n## {title}: {len(sub):,}개\n")
        if note:
            print(note + "\n")
        sub = sub.copy()
        for c in ("재고",):
            if c in cols:
                sub[c] = sub[c].map(lambda x: "빈칸" if pd.isna(x) else f"{x:,.0f}개")
        for c in ("판매가", "소비자가"):
            if c in cols:
                sub[c] = sub[c].map(lambda x: "빈칸" if pd.isna(x) else f"{x:,.0f}원")
        table(sub, cols, a.top)

    selling = ~off
    show("품절(판매 중인데 재고 0개)", t[selling & ((t["재고"] == 0) | soldout_word)], ["상품코드", "상품명", "재고", "판매상태"],
         "판매중지나 진열안함인 상품은 뺐습니다. 손님 눈에 보이는데 살 수 없는 상품입니다.")
    show(f"재고 적음({a.low_stock}개 이하)", t[selling & (t["재고"] > 0) & (t["재고"] <= a.low_stock)].sort_values("재고"),
         ["상품코드", "상품명", "재고", "판매가"])
    show("판매중지 또는 진열안함", t[off], ["상품코드", "상품명", "판매상태", "진열상태", "재고"],
         "재고가 있는데 멈춰 둔 상품이면 실수인지 확인합니다.")
    odd = []
    if m["price"]:
        odd.append(t["판매가"].isna() | (t["판매가"] <= 0))
    if m["list_price"] and m["price"]:
        odd.append(t["소비자가"].notna() & (t["소비자가"] > 0) & (t["판매가"] > t["소비자가"]))
    if m["stock"]:
        odd.append(t["재고"] < 0)
    if odd:
        mask = pd.concat(odd, axis=1).any(axis=1)
        sub = t[mask].copy()

        def why(r):
            w = []
            if pd.isna(r["판매가"]) or r["판매가"] <= 0:
                w.append("판매가 0원 또는 빈칸")
            if pd.notna(r["소비자가"]) and r["소비자가"] > 0 and pd.notna(r["판매가"]) and r["판매가"] > r["소비자가"]:
                w.append("판매가가 소비자가보다 높음")
            if pd.notna(r["재고"]) and r["재고"] < 0:
                w.append("재고가 음수")
            return ", ".join(w)
        sub["이유"] = sub.apply(why, axis=1)
        show("이상값", sub, ["상품코드", "상품명", "판매가", "소비자가", "재고", "이유"])
    if key:
        dup = t[t["상품코드"].ne("") & t.duplicated(["상품코드", "상품명"], keep=False)]
        if len(dup):
            show("같은 상품코드와 이름이 두 번 이상 나온 줄", dup, ["상품코드", "상품명", "재고"])
    print(f"\n점검한 상품(옵션 포함 줄): {len(t):,}줄, 판매 중 {int(selling.sum()):,}줄, 판매중지 또는 진열안함 {int(off.sum()):,}줄")


# ---------------------------------------------------------------------------
# 문의
# ---------------------------------------------------------------------------
def classify_inquiry(text):
    t = str(text).lower()
    for label, words in INQUIRY_RULES:
        if any(w in t for w in words):
            return label
    return "기타"


def report_inquiries(path, df, a, now, kind_note):
    m = map_cols(df, INQUIRY_COLS)
    header(path, "inquiries", df, m, kind_note)
    if not (m["status"] or m["answer_date"]):
        print("\n## 답변 상태 열을 알아보지 못했습니다\n")
        print("파일에 있는 열: " + ", ".join(c for c in df.columns if not is_pii(c)))
        print("\n어느 열이 답변 상태(또는 답변일)인지 사용자에게 물어보세요.")
        sys.exit(2)
    t = pd.DataFrame(index=df.index)
    t["문의번호"] = df[m["inquiry_id"]].map(cell) if m["inquiry_id"] else [f"{i + 1}번째 줄" for i in range(len(df))]
    t["문의일시"] = to_dt(df[m["date"]]) if m["date"] else pd.NaT
    st = df[m["status"]].map(cell) if m["status"] else pd.Series("", index=df.index)
    ans = to_dt(df[m["answer_date"]]) if m["answer_date"] else pd.Series(pd.NaT, index=df.index)
    if m["status"]:
        s = st.str.replace(" ", "")
        unanswered = s.str.contains("미답변|답변대기|미처리|접수|대기|답변전", regex=True) | s.str.lower().isin(["n", "false"])
    else:
        unanswered = ans.isna()
    t["답변"] = unanswered.map({True: "미답변", False: "답변함"})
    text = pd.Series("", index=df.index)
    for c in (m["title"], m["body"]):
        if c:
            text = text + " " + df[c].fillna("").astype(str)
    t["1차 분류"] = text.map(classify_inquiry)
    t["파일의 유형"] = df[m["type"]].map(cell) if m["type"] else ""
    t["상품명"] = df[m["product"]].map(cell) if m["product"] else ""
    t["내용(앞 40자, 연락처 가림)"] = text.map(mask_text)
    if a.today and " " not in a.today.strip() and m["date"]:
        stamps = [t["문의일시"]] + ([ans] if m["answer_date"] else [])
        last = pd.concat(stamps).dropna()
        last = last[last.dt.date == now.date()]
        if len(last):
            now = last.max().to_pydatetime()
            print(f"- 기준 시각: {now:%Y-%m-%d %H:%M} (파일 안에서 기준일의 가장 늦은 시각. 내려받은 시각에 가까움)")
        else:
            print(f"- 기준 시각: {now:%Y-%m-%d %H:%M} (기준일에 기록이 없어 18:00으로 둠)")
    else:
        print(f"- 기준 시각: {now:%Y-%m-%d %H:%M}")

    print("\n## 답변 상태\n")
    n_un = int(unanswered.sum())
    print(f"전체 {len(t):,}건 중 미답변 {n_un:,}건({pct(n_un, len(t))}), 답변함 {len(t) - n_un:,}건")

    print("\n## 답변 안 된 문의와 경과 시간(오래된 순)\n")
    un = t[unanswered].copy()
    if m["date"]:
        hrs = (pd.Timestamp(now) - un["문의일시"]).dt.total_seconds() / 3600
        un["_h"] = hrs.clip(lower=0)
        un = un.sort_values("_h", ascending=False)
        un["경과"] = un["_h"].map(lambda h: "계산 불가" if pd.isna(h) else (f"{int(h // 24)}일 {int(h % 24)}시간" if h >= 24 else f"{int(h)}시간"))
        un["문의일시"] = un["문의일시"].dt.strftime("%Y-%m-%d %H:%M")
        over24 = int((un["_h"] >= 24).sum())
        print(f"24시간 넘게 답을 못 받은 문의: {over24:,}건\n")
    else:
        un["경과"] = "문의일 열 없음"
    cols = ["문의번호", "문의일시", "경과", "1차 분류"] + (["파일의 유형"] if m["type"] else []) + \
           (["상품명"] if m["product"] else []) + ["내용(앞 40자, 연락처 가림)"]
    table(un, cols, a.top)

    print("\n## 유형별 건수(키워드 규칙으로 1차 분류)\n")
    print("| 1차 분류 | 전체 | 미답변 |\n|---|---|---|")
    for lab in ["배송", "교환반품", "상품", "결제", "기타"]:
        sub = t[t["1차 분류"] == lab]
        print(f"| {lab} | {len(sub):,}건 | {int((sub['답변'] == '미답변').sum()):,}건 |")
    print("\n키워드 규칙은 교환반품, 결제, 배송, 상품 순서로 먼저 맞는 것을 고릅니다. '기타'와 애매한 문의는 "
          "내용을 읽고 다시 분류하세요.")


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="스토어 운영 파일(주문, 상품, 문의) 점검. 읽기 전용.")
    ap.add_argument("paths", nargs="+", help="관리자 화면에서 내려받은 엑셀(.xlsx) 또는 CSV 파일, 여러 개 가능")
    ap.add_argument("--kind", choices=list(KINDS), help="파일 종류를 직접 정함(모든 파일에 적용). 빼면 열 이름으로 판단")
    ap.add_argument("--today", help="기준일 YYYY-MM-DD 또는 'YYYY-MM-DD HH:MM'. 빼면 지금 시각. 날짜만 주면 문의 경과 시간은 파일 안 그날의 가장 늦은 시각(없으면 18:00) 기준")
    ap.add_argument("--late-days", type=int, default=2, help="결제 뒤 며칠 넘게 발송 안 되면 지연으로 볼지(기본 2)")
    ap.add_argument("--low-stock", type=int, default=5, help="재고 적음 기준(기본 5개 이하)")
    ap.add_argument("--min-orders", type=int, default=3, help="취소, 반품 비율을 볼 최소 주문 건수(기본 3)")
    ap.add_argument("--top", type=int, default=30, help="표마다 싣는 최대 줄 수(기본 30)")
    a = ap.parse_args()

    if a.today:
        try:
            now = datetime.strptime(a.today, "%Y-%m-%d %H:%M") if " " in a.today.strip() \
                else datetime.strptime(a.today, "%Y-%m-%d") + timedelta(hours=18)
        except ValueError:
            fail(f"--today 값 '{a.today}'를 읽지 못했습니다. 2026-12-24 또는 '2026-12-24 09:00'처럼 써 주세요.")
    else:
        now = datetime.now()
    today = now.date()

    print("# 스토어 운영 점검 결과\n")
    print("내려받은 파일만 읽었습니다. 쇼핑몰 계정에는 접속하지 않았습니다. 이름, 전화번호, 주소 열은 결과에 싣지 않았습니다.")
    for path in a.paths:
        df = read_any(path)
        if a.kind:
            kind, note = a.kind, "--kind로 지정"
        else:
            kind, scores = guess_kind(df)
            if max(scores.values()) < 2:
                print(f"\n# {os.path.basename(path)}: 파일 종류를 알아보지 못했습니다\n")
                print("파일에 있는 열: " + ", ".join(c for c in df.columns if not is_pii(c)))
                print("\n주문, 상품, 문의 중 무엇인지 사용자에게 묻고 `--kind`를 붙여 다시 돌리세요.")
                sys.exit(2)
            note = "열 이름으로 판단, 점수 " + ", ".join(f"{KIND_KO[k]} {v}" for k, v in scores.items())
        if kind == "orders":
            report_orders(path, df, a, today, note)
        elif kind == "products":
            report_products(path, df, a, today, note)
        else:
            report_inquiries(path, df, a, now, note)


if __name__ == "__main__":
    main()
