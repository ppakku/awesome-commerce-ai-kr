#!/usr/bin/env python3
"""한국 광고 보고서(네이버 검색광고, 네이버 GFA, 쿠팡 광고, 카카오모먼트, Meta 등) 파일을 읽어
기본 지표를 계산하고 줄일 것, 늘릴 것, 판단 보류할 것을 골라 Markdown으로 출력한다.

읽기 전용이다. 광고 계정에 접속하거나 아무것도 바꾸지 않는다.

사용법:
  python3 analyze.py 보고서.csv [--by 키워드] [--target-roas 300] [--margin 30] [--min-clicks 30] [--brand 온새]
"""
import argparse
import csv
import io
import re
import sys

import pandas as pd

# 표준 이름: 보고서마다 다르게 적는 이름들
METRICS = {
    "impressions": ["노출수", "노출", "노출 수", "impressions", "imp", "impr"],
    "clicks": ["클릭수", "클릭", "clicks", "click", "링크 클릭", "link clicks"],
    "cost": ["총비용", "총 비용", "광고비", "비용", "집행광고비", "소진액", "cost", "spend", "amount spent",
             "지출 금액", "지출금액", "총비용(vat포함,원)", "총비용(vat포함)"],
    "conversions": ["구매완료 수", "구매완료수", "구매완료 전환수", "구매 완료 전환수", "구매완료 전환 수",
                    "전환수", "총 전환수", "총전환수", "구매", "구매수", "주문수", "총 주문수", "광고 전환 주문수",
                    "conversions", "purchases", "결과", "전환"],
    "revenue": ["구매완료 전환매출액", "구매완료 전환 매출액", "구매 완료 전환매출액", "구매완료 매출액",
                "전환매출액", "총 전환매출액", "총전환매출액", "구매금액", "광고전환매출", "광고 전환 매출",
                "전환매출", "총 매출", "매출", "conversion value", "purchase value", "purchases conversion value",
                "구매 전환값", "revenue"],
}
DIMENSIONS = {
    "키워드": ["키워드", "검색어", "keyword", "search term"],
    "소재": ["소재", "광고소재", "광고 소재", "소재명", "광고 소재 이름", "소재 이름", "ad name", "ad", "광고 이름", "광고명"],
    "상품": ["상품명", "상품", "광고상품", "옵션명", "product", "item"],
    "광고그룹": ["광고그룹", "광고 그룹", "광고그룹명", "광고 그룹 이름", "광고그룹 이름", "ad group", "ad set", "ad set name", "광고 세트", "광고 세트 이름"],
    "캠페인": ["캠페인", "캠페인명", "캠페인 이름", "campaign", "campaign name"],
    "날짜": ["날짜", "일자", "일별", "기간", "date", "day", "reporting starts"],
}
DIM_ORDER = ["키워드", "소재", "상품", "광고그룹", "캠페인", "날짜"]


def norm(s):
    s = re.sub(r"\(.*?\)|\[.*?\]", "", str(s))  # 총비용(VAT포함,원) -> 총비용
    return re.sub(r"[\s_]+", " ", s.strip().lower())


def read_any(path):
    if path.lower().endswith((".xlsx", ".xls")):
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
            sys.exit("파일 글자 인코딩을 읽지 못했습니다. UTF-8 또는 CP949 CSV로 다시 저장해 주세요.")
        sep = "\t" if text.count("\t") > text.count(",") else ","
        rows = list(csv.reader(io.StringIO(text), delimiter=sep))
        width = max((len(r) for r in rows), default=0)
        raw = pd.DataFrame([r + [None] * (width - len(r)) for r in rows], dtype=str)
    # 보고서 맨 위의 제목 줄을 건너뛰고, 아는 이름이 가장 많은 줄을 머리글로 고른다
    known = {norm(x) for v in list(METRICS.values()) + list(DIMENSIONS.values()) for x in v}
    best, best_hits = 0, -1
    for i in range(min(15, len(raw))):
        hits = sum(norm(c) in known for c in raw.iloc[i].tolist())
        if hits > best_hits:
            best, best_hits = i, hits
    df = raw.iloc[best + 1:].copy()
    df.columns = [str(c).strip() for c in raw.iloc[best].tolist()]
    return df.dropna(how="all")


def find(df, names):
    cols = {norm(c): c for c in df.columns}
    for n in names:
        if norm(n) in cols:
            return cols[norm(n)]
    return None


def to_num(s):
    return pd.to_numeric(s.astype(str).str.replace(r"[,%원₩\s]", "", regex=True)
                         .replace({"-": None, "": None, "nan": None}), errors="coerce").fillna(0)


def fmt(x, unit=""):
    if pd.isna(x) or x == float("inf"):
        return "계산 불가"
    if unit == "%":
        return f"{x:,.1f}%"
    return f"{x:,.0f}{unit}"


def add_rates(t):
    t["CTR"] = t.clicks / t.impressions.where(t.impressions > 0) * 100
    t["CPC"] = t.cost / t.clicks.where(t.clicks > 0)
    t["CVR"] = t.conversions / t.clicks.where(t.clicks > 0) * 100
    t["CPA"] = t.cost / t.conversions.where(t.conversions > 0)
    t["ROAS"] = t.revenue / t.cost.where(t.cost > 0) * 100
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--by", help="묶을 기준: 키워드, 소재, 상품, 광고그룹, 캠페인, 날짜")
    ap.add_argument("--target-roas", type=float, help="목표 ROAS(%%). 예: 300")
    ap.add_argument("--margin", type=float, help="광고비 빼기 전 마진율(%%). 손익분기 ROAS 계산에 씀")
    ap.add_argument("--min-clicks", type=int, default=30, help="판단에 필요한 최소 클릭 수(기본 30)")
    ap.add_argument("--brand", help="자기 브랜드 이름(쉼표로 여러 개). 이름에 들어간 키워드를 브랜드로 따로 봄")
    ap.add_argument("--top", type=int, default=30, help="표마다 싣는 최대 줄 수(기본 30)")
    a = ap.parse_args()

    df = read_any(a.path)
    mapping = {k: find(df, v) for k, v in METRICS.items()}
    missing = [k for k in ("clicks", "cost") if mapping[k] is None]
    if missing:
        print("## 열 이름을 알아보지 못했습니다\n")
        print("파일에 있는 열: " + ", ".join(map(str, df.columns)))
        print("\n클릭 수와 광고비 열이 어느 것인지 사용자에게 물어보세요.")
        sys.exit(2)

    dim = None
    if a.by:
        dim = find(df, DIMENSIONS.get(a.by, [a.by]))
    if dim is None:
        for d in DIM_ORDER:
            dim = find(df, DIMENSIONS[d])
            if dim is not None:
                break

    t = pd.DataFrame({k: (to_num(df[c]) if c else 0) for k, c in mapping.items()})
    label = df[dim].fillna("(이름 없음)").astype(str) if dim else pd.Series(["전체"] * len(df), index=df.index)
    # 합계 줄 제거: 어느 열에든 합계라고 적힌 줄은 뺀다(두 번 더해지는 것을 막음)
    total_words = {"합계", "총합", "전체 합계", "합 계", "total", "grand total", "총계"}
    is_total = df.apply(lambda r: any(norm(v) in total_words for v in r.tolist() if v is not None), axis=1)
    # 브랜드 키워드: --brand로 받은 이름이 들어 있거나, 캠페인, 광고그룹 이름에 "브랜드"가 들어간 줄
    brand_words = [w.strip().lower() for w in (a.brand or "").split(",") if w.strip()]
    group_cols = [c for c in (find(df, DIMENSIONS["광고그룹"]), find(df, DIMENSIONS["캠페인"])) if c]
    def brand_row(i):
        name = str(label.loc[i]).lower()
        if any(w in name for w in brand_words):
            return True
        return any("브랜드" in str(df.loc[i, c]) or "brand" in str(df.loc[i, c]).lower() for c in group_cols)
    keep = ~is_total
    t, label = t[keep], label[keep]
    t["name"] = label.values
    t["brand"] = [brand_row(i) for i in label.index]
    g = add_rates(t.groupby("name", as_index=False).agg({**{m: "sum" for m in METRICS}, "brand": "max"}))

    T = add_rates(pd.DataFrame([g[list(METRICS)].sum()])).iloc[0]
    m = a.margin / 100 if a.margin else None
    be = 100 / a.margin * 100 if a.margin else None
    target = a.target_roas or be
    target_src = "목표 ROAS" if a.target_roas else "손익분기 ROAS"

    def list_block(df_, cols, sort, asc=False):
        df_ = df_.sort_values(sort, ascending=asc)
        if not len(df_):
            print("해당 없음")
            return
        sub = add_rates(pd.DataFrame([df_[list(METRICS)].sum()])).iloc[0]
        line = f"{len(df_):,}개, 광고비 합계 {fmt(sub.cost, '원')} (전체 광고비의 {fmt(sub.cost / T.cost * 100, '%')})"
        if mapping["revenue"]:
            line += f", 이 묶음의 ROAS {fmt(sub.ROAS, '%')}"
        print(line + "\n")
        heads = {"cost": "광고비", "clicks": "클릭수", "impressions": "노출수", "conversions": "전환수",
                 "CPC": "CPC", "CTR": "CTR", "ROAS": "ROAS", "CPA": "CPA", "brand": "브랜드"}
        units = {"cost": "원", "clicks": "회", "impressions": "회", "conversions": "건", "CPC": "원", "CTR": "%",
                 "ROAS": "%", "CPA": "원"}
        print("| 이름 | " + " | ".join(heads[c] for c in cols) + " |")
        print("|---|" + "---|" * len(cols))
        for _, r in df_.head(a.top).iterrows():
            vals = [("예" if r[c] else "") if c == "brand" else fmt(r[c], units[c]) for c in cols]
            print(f"| {r['name']} | " + " | ".join(vals) + " |")
        rest = df_.iloc[a.top:]
        if len(rest):
            print(f"\n외 {len(rest):,}개, 광고비 합계 {fmt(rest.cost.sum(), '원')} (표에는 광고비가 큰 순서로 {a.top}개만 실음)")

    print("# 광고 보고서 분석 결과\n")
    print(f"- 파일: {a.path}")
    print(f"- 읽은 행: {len(t):,}줄(제목 줄과 합계 줄 제외), 묶은 기준: {dim or '없음'} ({len(g):,}개)")
    print("- 알아본 열: " + ", ".join(f"{k}={v}" for k, v in mapping.items() if v))
    conv_col = str(mapping.get("conversions") or "")
    if conv_col and not re.search(r"purchase|구매|주문", conv_col, re.I):
        print(f"- 주의: '{conv_col}' 열이 구매만 잡는지 알 수 없습니다. 네이버 검색광고와 GFA의 기본 전환은 "
              "장바구니 담기, 회원가입까지 합친 값이라 ROAS가 부풀 수 있습니다. 구매완료 열이나 구매완료로 거른 보고서를 쓰세요.")
    nf = [k for k, v in mapping.items() if v is None]
    if nf:
        print("- 파일에 없어 계산하지 못한 지표: " + ", ".join(nf))
    if target:
        print(f"- 판단 기준 ROAS: {fmt(target, '%')} ({target_src})")
    print(f"- 판단에 필요한 최소 클릭: {a.min_clicks}회")
    print("\n## 전체 숫자\n")
    print("| 지표 | 값 |\n|---|---|")
    rows = [("노출수", fmt(T.impressions, "회")), ("클릭수", fmt(T.clicks, "회")), ("광고비", fmt(T.cost, "원")),
            ("전환수", fmt(T.conversions, "건")), ("전환매출", fmt(T.revenue, "원")),
            ("클릭률(CTR) = 클릭수 / 노출수", fmt(T.CTR, "%")), ("클릭당 비용(CPC) = 광고비 / 클릭수", fmt(T.CPC, "원")),
            ("전환율(CVR) = 전환수 / 클릭수", fmt(T.CVR, "%")), ("전환당 비용(CPA) = 광고비 / 전환수", fmt(T.CPA, "원")),
            ("ROAS = 전환매출 / 광고비", fmt(T.ROAS, "%"))]
    if m:
        rows.append((f"손익분기 ROAS = 100 / 마진율 {a.margin:g}%", fmt(be, "%")))
        if mapping["revenue"]:
            rows.append((f"광고로 남은 돈 = 전환매출 x 마진율 {a.margin:g}% - 광고비", fmt(T.revenue * m - T.cost, "원")))
    for r in rows:
        print(f"| {r[0]} | {r[1]} |")

    if g.brand.any() and mapping["revenue"]:
        B = add_rates(pd.DataFrame([g[g.brand][list(METRICS)].sum()])).iloc[0]
        N = add_rates(pd.DataFrame([g[~g.brand][list(METRICS)].sum()])).iloc[0]
        print("\n## 브랜드 키워드와 일반 키워드 나눠 보기\n")
        print("브랜드 키워드는 광고가 없어도 왔을 손님일 수 있어 따로 봅니다.\n")
        print("| 구분 | 개수 | 광고비 | 전환매출 | ROAS |\n|---|---|---|---|---|")
        print(f"| 브랜드 | {int(g.brand.sum())}개 | {fmt(B.cost, '원')} | {fmt(B.revenue, '원')} | {fmt(B.ROAS, '%')} |")
        print(f"| 일반 | {int((~g.brand).sum())}개 | {fmt(N.cost, '원')} | {fmt(N.revenue, '원')} | {fmt(N.ROAS, '%')} |")
        print("\n브랜드로 본 이름: " + ", ".join(g[g.brand].name.tolist()))

    enough = g[g.clicks >= a.min_clicks]
    print(f"\n## 줄일 후보: 클릭 {a.min_clicks}회 이상인데 전환 0건\n")
    list_block(enough[enough.conversions == 0], ["cost", "clicks", "CPC"], "cost")

    if target and mapping["revenue"]:
        print(f"\n## {target_src} {fmt(target, '%')} 아래인 곳(전환은 있음)\n")
        list_block(enough[(enough.conversions > 0) & (enough.ROAS < target)], ["cost", "ROAS", "CPA", "brand"], "cost")

    if mapping["revenue"]:
        title = f"{target_src} {fmt(target, '%')} 이상" if target else "ROAS 높은 순"
        print(f"\n## 늘릴 후보: 클릭 {a.min_clicks}회 이상이고 {title}\n")
        good = enough[enough.conversions > 0]
        if target:
            good = good[good.ROAS >= target]
        list_block(good, ["cost", "ROAS", "conversions", "brand"], "ROAS")

    if mapping["impressions"]:
        print("\n## 노출은 많은데 클릭률이 낮은 곳(소재, 키워드 점검)\n")
        imp_floor = g.impressions.quantile(0.75) if len(g) > 3 else 0
        print(f"노출수 상위 25% 안에서 전체 CTR {fmt(T.CTR, '%')}의 절반 아래만 골랐습니다.\n")
        list_block(g[(g.impressions >= imp_floor) & (g.CTR < T.CTR / 2)], ["impressions", "CTR", "cost"], "impressions")

    print(f"\n## 판단 보류: 클릭 {a.min_clicks}회 미만\n")
    print("숫자가 적어 좋고 나쁨을 말하기 이릅니다.\n")
    list_block(g[g.clicks < a.min_clicks], ["cost", "clicks", "conversions"], "cost")

if __name__ == "__main__":
    main()
