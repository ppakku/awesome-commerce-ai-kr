#!/usr/bin/env python3
"""카카오 알림톡을 보내기 전에 받는 사람 목록과 승인된 템플릿 문구를 점검한다.

직접 보내지 않는다. 점검 요약(Markdown), 발송 대행사 화면에 올릴 CSV,
제외한 사람과 이유 CSV를 만들 뿐이다. 실제 발송은 사람이 점검 결과를 보고
대행사 화면에서 한다.

사용법:
  python3 check_send.py --template 템플릿.txt --list 받는사람.csv \
      [--optout 수신거부.csv] [--send-at "2026-12-26 10:00"] [--out 결과폴더]
"""
import argparse
import csv
import io
import os
import re
import sys
from datetime import datetime

MAX_CHARS = 1000      # 변수 치환 뒤 전체 글자 수(솔라피 개발 문서 기준, 카카오 공식 도움말은 [미확인])
MAX_VARS = 40         # 카카오 알림톡 심사 가이드: 변수 40개 초과는 반려 사유
NIGHT_START, NIGHT_END = 21, 8  # 정보통신망법 제50조 제3항: 오후 9시부터 다음 날 오전 8시까지

PHONE_COLS = ["전화번호", "휴대폰", "휴대폰번호", "휴대전화", "휴대전화번호", "핸드폰", "핸드폰번호",
              "연락처", "수신번호", "수신자번호", "phone", "mobile", "phone number", "tel"]

# 광고성으로 볼 수 있는 표현. (표현, 왜 걸리는지)
AD_WORDS = [
    ("쿠폰", "받는 사람이 직접 받거나 신청한 쿠폰의 발급, 소멸 안내만 정보성입니다. 동의 없이 준 쿠폰 안내는 발송 불가입니다."),
    ("할인", "특가, 할인 상품 안내는 광고성입니다."),
    ("세일", "할인 행사 안내는 광고성입니다."),
    ("특가", "특가 상품 안내는 광고성입니다."),
    ("이벤트", "홍보를 위한 이벤트, 프로모션 안내는 광고성입니다. 받는 사람이 참여 신청한 이벤트의 결과 안내인지 확인하세요."),
    ("프로모션", "상품, 서비스 홍보를 위한 프로모션은 광고성입니다."),
    ("기획전", "상품 홍보는 광고성입니다."),
    ("적립금", "구매 대가로 쌓인 포인트의 소멸 안내만 정보성입니다. 적립 혜택을 내세워 행동을 유도하면 발송 불가입니다."),
    ("포인트 적립", "적립 혜택을 조건으로 행동을 유도하면 발송 불가입니다."),
    ("혜택", "혜택을 내세우는 문구는 광고성으로 볼 수 있습니다."),
    ("무료체험", "무료체험을 조건으로 행동을 유도하는 문구는 발송 불가입니다."),
    ("증정", "사은품, 경품 홍보는 광고성입니다. 받는 사람이 신청한 경품의 지급 안내인지 확인하세요."),
    ("사은품", "받는 사람이 신청한 사은품의 지급 안내만 정보성입니다."),
    ("신상품", "신상품 소개는 광고성입니다."),
    ("신제품", "신제품 안내는 알림톡에서 발송이 제한됩니다."),
    ("출시", "신제품 출시 안내는 광고성입니다."),
    ("앱 설치", "앱 설치 유도 문구는 발송 불가입니다."),
    ("앱 다운", "앱 설치 유도 문구는 발송 불가입니다."),
    ("장바구니", "장바구니 상품의 구매 유도 문구는 발송 불가입니다."),
    ("한정", "구매를 서두르게 하는 문구는 광고성으로 볼 수 있습니다."),
    ("지금 구매", "구매 유도 문구는 광고성입니다."),
    ("(광고)", "(광고) 표기가 있는 메시지는 알림톡이 아니라 브랜드 메시지(옛 친구톡) 같은 광고성 메시지로 보내야 합니다."),
]
AD_PATTERNS = [
    (re.compile(r"\d+\s*%\s*(할인|off|OFF)?"), "할인율 표기는 광고성으로 볼 수 있습니다."),
]


def die(msg, code=2):
    print(msg)
    sys.exit(code)


def read_text(path):
    if not os.path.exists(path):
        die(f"## 파일을 찾지 못했습니다\n\n`{path}` 파일이 없습니다. 경로를 다시 확인해 주세요.")
    data = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp949", "euc-kr"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    die(f"## 글자 인코딩을 읽지 못했습니다\n\n`{path}`를 UTF-8 또는 CP949로 다시 저장해 주세요.")


def read_csv(path, what):
    text = read_text(path)
    if not text.strip():
        die(f"## {what} 파일이 비어 있습니다\n\n`{path}`에 내용이 없습니다. 첫 줄은 열 이름, 둘째 줄부터 한 사람씩 넣어 주세요.")
    sep = "\t" if text.count("\t") > text.count(",") else ","
    rows = [r for r in csv.reader(io.StringIO(text), delimiter=sep)]
    rows = [r for r in rows if any(c.strip() for c in r)]
    header = [h.strip() for h in rows[0]]
    body = []
    for i, r in enumerate(rows[1:], start=2):  # 파일 기준 줄 번호(머리글이 1번)
        r = r + [""] * (len(header) - len(r))
        body.append((i, {h: (r[j] or "").strip() for j, h in enumerate(header)}))
    return header, body


def norm_col(s):
    return re.sub(r"[\s_\-]+", "", str(s).strip().lower())


def find_phone_col(header):
    cols = {norm_col(h): h for h in header}
    for n in PHONE_COLS:
        if norm_col(n) in cols:
            return cols[norm_col(n)]
    return None


def norm_phone(raw):
    """숫자만 남기고 +82, 82 국가번호를 0으로 바꾼다. 010으로 시작하는 11자리만 바른 번호로 본다."""
    d = re.sub(r"\D", "", raw or "")
    if d.startswith("82") and len(d) in (11, 12):
        d = "0" + d[2:].lstrip("0")
    if len(d) == 10 and d.startswith("10"):  # 엑셀이 앞자리 0을 지운 경우
        d = "0" + d
    return d, bool(re.fullmatch(r"010\d{8}", d))


def mask(d):
    if re.fullmatch(r"010\d{8}", d):
        return f"{d[:3]}-****-{d[7:]}"
    if not d:
        return "(빈 칸)"
    if len(d) <= 4:
        return "*" * len(d)
    return d[:3] + "*" * (len(d) - 5) + d[-2:]


def fill(template, values):
    return re.sub(r"#\{([^}]+)\}", lambda m: values.get(m.group(1).strip(), m.group(0)), template)


def check_ads(template):
    hits = []
    for ln, line in enumerate(template.splitlines(), start=1):
        plain = re.sub(r"#\{[^}]+\}", "", line)
        for word, why in AD_WORDS:
            if word in plain:
                hits.append((ln, word, line.strip(), why))
        for pat, why in AD_PATTERNS:
            m = pat.search(plain)
            if m:
                hits.append((ln, m.group(0).strip(), line.strip(), why))
    return hits


def main():
    ap = argparse.ArgumentParser(description="카카오 알림톡 발송 전 점검(보내지 않음)")
    ap.add_argument("--template", required=True, help="카카오 승인을 받은 템플릿 문구(.txt). 변수는 #{이름} 꼴")
    ap.add_argument("--list", required=True, help="받는 사람 목록 CSV. 전화번호 열과 템플릿 변수 이름과 같은 열")
    ap.add_argument("--optout", help="수신거부 목록 CSV(전화번호 열 하나면 됨)")
    ap.add_argument("--send-at", help='보낼 시각 "YYYY-MM-DD HH:MM"')
    ap.add_argument("--out", help="결과 파일을 둘 폴더(기본 alimtalk-check-out/<템플릿 파일 이름>)")
    ap.add_argument("--max-chars", type=int, default=MAX_CHARS, help="변수 치환 뒤 글자 수 한도(기본 1000)")
    ap.add_argument("--preview", type=int, default=3, help="미리보기 인원(기본 3)")
    a = ap.parse_args()

    if not a.out:
        # 템플릿마다 폴더를 나눠, 다른 템플릿 점검이 앞 결과를 덮어쓰지 않게 한다
        a.out = os.path.join("alimtalk-check-out", os.path.splitext(os.path.basename(a.template))[0])
    template = read_text(a.template).strip("\n")
    if not template.strip():
        die(f"## 템플릿이 비어 있습니다\n\n`{a.template}`에 카카오 승인을 받은 문구를 그대로 붙여 넣어 주세요.")
    variables = list(dict.fromkeys(v.strip() for v in re.findall(r"#\{([^}]+)\}", template)))

    header, rows = read_csv(a.list, "받는 사람 목록")
    phone_col = find_phone_col(header)
    if phone_col is None:
        die("## 전화번호 열을 알아보지 못했습니다\n\n"
            f"목록에 있는 열: {', '.join(header)}\n\n"
            f"알아보는 이름: {', '.join(PHONE_COLS[:8])} 등. 전화번호 열 이름을 `전화번호`로 바꾸거나, 어느 열이 전화번호인지 알려 주세요.")
    if not rows:
        die(f"## 받는 사람이 없습니다\n\n`{a.list}`에 열 이름 줄만 있고 사람이 없습니다.")

    cols_norm = {c.strip(): c for c in header}
    missing_vars = [v for v in variables if v not in cols_norm]
    if missing_vars:
        die("## 템플릿 변수와 맞는 열이 없습니다\n\n"
            f"- 템플릿 변수: {', '.join('#{' + v + '}' for v in variables)}\n"
            f"- 목록에 없는 변수: {', '.join('#{' + v + '}' for v in missing_vars)}\n"
            f"- 목록에 있는 열: {', '.join(header)}\n\n"
            "목록의 열 이름을 템플릿 변수 이름과 똑같이 바꾼 뒤 다시 돌려 주세요. 추측해서 채우지 않습니다.")

    optout = set()
    optout_note = "수신거부 목록을 받지 않았습니다. 대행사나 쇼핑몰 관리 화면의 수신거부 목록을 꼭 함께 넣어 주세요."
    if a.optout:
        oh, orows = read_csv(a.optout, "수신거부 목록")
        ocol = find_phone_col(oh) or oh[0]
        for _, r in orows:
            d, _ok = norm_phone(r.get(ocol, ""))
            if d:
                optout.add(d)
        optout_note = f"수신거부 목록 {len(optout)}개 번호(`{ocol}` 열)와 맞춰 봤습니다."

    send, excluded, seen, same_phone = [], [], {}, []
    fixed = {"hyphen": 0, "country": 0, "zero": 0}
    for ln, r in rows:
        raw = r.get(phone_col, "")
        d, ok = norm_phone(raw)
        rawd = re.sub(r"\D", "", raw)
        if ok and rawd.startswith("82"):
            fixed["country"] += 1
        elif ok and len(rawd) == 10:
            fixed["zero"] += 1
        elif ok and raw.strip() != d:
            fixed["hyphen"] += 1
        reasons = []
        if not d:
            reasons.append("전화번호 빈 칸")
        elif not ok:
            if d.startswith("010") or d.startswith("10"):
                reasons.append(f"잘못된 번호 형식(숫자 {len(d)}자리, 010으로 시작하는 11자리가 아님)")
            elif d.startswith("01"):
                reasons.append("010이 아닌 옛 휴대폰 번호(010으로 시작하는 번호만 받음)")
            else:
                reasons.append("유선 번호나 휴대폰이 아닌 번호(알림톡을 받을 수 없음)")
        empty = [v for v in variables if not r.get(cols_norm[v], "").strip()]
        if empty:
            reasons.append("빈 값: " + ", ".join(empty))
        if ok and d in optout:
            reasons.append("수신거부 목록에 있음")
        values = {v: r.get(cols_norm[v], "") for v in variables}
        same_msg = None
        if ok and not reasons:
            for pln, pvals in seen.get(d, []):
                if pvals == values:
                    same_msg = pln
                    break
            if same_msg:
                reasons.append(f"중복(번호와 값 모두 {same_msg}번 줄과 같음)")
            elif d in seen:
                same_phone.append((ln, mask(d), seen[d][0][0]))
        text = fill(template, values)
        if not reasons and len(text) > a.max_chars:
            reasons.append(f"변수 치환 뒤 {len(text):,}자로 {a.max_chars:,}자 초과")
        if reasons:
            excluded.append((ln, mask(d), "; ".join(reasons)))
        else:
            seen.setdefault(d, []).append((ln, values))
            send.append((ln, d, values, text))

    ad_hits = check_ads(template)
    lengths = [len(t) for *_x, t in send]
    tmpl_len = len(template)

    night, send_note = None, "보낼 시각을 받지 않아 시간대 점검을 하지 않았습니다. `--send-at`으로 넣어 주세요."
    if a.send_at:
        try:
            dt = datetime.strptime(a.send_at.strip(), "%Y-%m-%d %H:%M")
        except ValueError:
            die(f'## 보낼 시각을 읽지 못했습니다\n\n`{a.send_at}`를 "2026-12-26 10:00"처럼 넣어 주세요.')
        night = dt.hour >= NIGHT_START or dt.hour < NIGHT_END
        if night and ad_hits:
            send_note = (f"{a.send_at}은 오후 9시부터 다음 날 오전 8시 사이입니다. 문구에 광고성 표현이 있어, "
                         "광고성 정보라면 일반 수신 동의와 별도로 야간 수신 동의를 받은 사람에게만 보낼 수 있습니다(정보통신망법 제50조 제3항). "
                         "알림톡으로는 애초에 광고성 내용을 보낼 수 없으니 문구부터 고쳐야 합니다.")
        elif night:
            send_note = (f"{a.send_at}은 오후 9시부터 다음 날 오전 8시 사이입니다. 순수한 정보성 메시지면 이 법 조항의 제한 대상은 아니지만, "
                         "광고성 내용이 조금이라도 섞이면 별도 야간 동의가 필요합니다(정보통신망법 제50조 제3항). 받는 사람이 자는 시간이니 꼭 지금 보내야 하는지도 확인하세요.")
        else:
            send_note = f"{a.send_at}은 오후 9시부터 다음 날 오전 8시 사이가 아닙니다."

    stop = []
    if ad_hits:
        stop.append(f"문구에 광고성으로 볼 수 있는 표현 {len(ad_hits)}건")
    if len(variables) > MAX_VARS:
        stop.append(f"변수 {len(variables)}개로 카카오 심사 기준 {MAX_VARS}개 초과")
    if not send:
        stop.append("보낼 사람이 0명")
    if stop:
        verdict = "멈춤: 아래 문제를 고친 뒤 다시 점검하세요 (" + ", ".join(stop) + ")"
    elif excluded or night:
        verdict = "주의: 제외한 사람과 경고를 사람이 확인한 뒤 대행사 화면에서 보내세요"
    else:
        verdict = "점검 통과: 사람이 미리보기를 확인한 뒤 대행사 화면에서 보내세요"

    # 결과 파일
    os.makedirs(a.out, exist_ok=True)
    up_path = os.path.join(a.out, "send_list_upload.csv")
    ex_path = os.path.join(a.out, "excluded.csv")
    md_path = os.path.join(a.out, "check_summary.md")
    if stop:
        # 멈춤 판정이면 실수로 올리지 않게 업로드 파일을 만들지 않고, 예전 파일도 지운다
        if os.path.exists(up_path):
            os.remove(up_path)
    else:
        with open(up_path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["전화번호"] + variables)
            for _ln, d, values, _t in send:
                w.writerow([d] + [values[v] for v in variables])
    with open(ex_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["목록 줄 번호", "전화번호(가림)", "제외 이유"])
        w.writerows(excluded)

    total = len(rows)
    out = []
    out.append("# 카카오 알림톡 발송 전 점검 결과\n")
    out.append("이 점검은 보내지 않습니다. 사람이 이 결과와 미리보기를 확인한 뒤 발송 대행사 화면에서 직접 보냅니다.\n")
    out.append(f"**판정**: {verdict}\n")
    out.append(f"- 템플릿: {a.template}")
    out.append(f"- 받는 사람 목록: {a.list} ({total}명, 전화번호 열 `{phone_col}`)")
    out.append(f"- 수신거부: {optout_note}")
    out.append(f"- 보낼 시각: {a.send_at or '(받지 않음)'}\n")

    out.append("## 사람 수\n")
    out.append("| 구분 | 사람 수 |")
    out.append("|---|---|")
    out.append(f"| 목록 전체 | {total}줄 |")
    out.append(f"| 보낼 사람 | {len(send)}명 |")
    out.append(f"| 제외한 사람 | {len(excluded)}명 |")
    reason_count = {}
    for _ln, _m, rs in excluded:
        for r in rs.split("; "):
            key = re.sub(r"\(.*?\)", "", r).split(":")[0].strip()
            reason_count[key] = reason_count.get(key, 0) + 1
    for k, v in reason_count.items():
        out.append(f"| 제외 이유: {k} | {v}명 |")
    out.append("\n목록의 한 줄을 한 명으로 집계했습니다. 같은 번호가 여러 줄이면 줄마다 한 명입니다. "
               "한 줄에 제외 이유가 여럿이면 이유마다 한 번씩 집계해서, 이유별 합이 제외한 사람 수보다 클 수 있습니다.")
    out.append(f"\n전화번호 정리(제외한 줄 포함, 목록 전체 {total}줄 기준): 하이픈, 띄어쓰기를 지운 번호 {fixed['hyphen']}줄, +82 국가번호를 010으로 바꾼 번호 {fixed['country']}줄, "
               f"엑셀이 지운 앞자리 0을 붙인 번호 {fixed['zero']}줄. 이 가운데 보낼 사람은 업로드 파일에 숫자 11자리로 정리된 꼴로 들어갑니다.")
    if same_phone:
        out.append(f"\n같은 번호, 다른 내용 {len(same_phone)}줄: 번호는 앞줄과 같지만 변수 값(주문번호 등)이 달라서 따로 보낼 사람에 넣었습니다. "
                   "주문마다 보내는 안내면 맞지만, 한 사람에게 한 통만 보내야 하는 메시지면 빼 주세요.\n")
        out.append("| 목록 줄 번호 | 전화번호(가림) | 같은 번호의 앞줄 |")
        out.append("|---|---|---|")
        for ln, m, pln in same_phone:
            out.append(f"| {ln} | {m} | {pln}번 줄 |")
    out.append("")

    out.append("## 템플릿 변수\n")
    if variables:
        out.append("| 변수 | 목록의 열 | 빈 값인 사람 |")
        out.append("|---|---|---|")
        for v in variables:
            n_empty = sum(1 for _ln, r in rows if not r.get(cols_norm[v], "").strip())
            out.append(f"| #{{{v}}} | {cols_norm[v]} | {n_empty}명 |")
        out.append(f"\n변수 {len(variables)}개, 모두 목록 열과 맞습니다. 카카오 심사 기준 한도는 {MAX_VARS}개입니다.\n")
    else:
        out.append("템플릿에 변수가 없습니다. 모든 사람에게 같은 문구가 갑니다.\n")

    out.append("## 문구 점검\n")
    if ad_hits:
        out.append(f"광고성으로 볼 수 있는 표현 {len(ad_hits)}건이 있습니다. 알림톡은 정보성 메시지만 보낼 수 있고, "
                   "메시지 일부에라도 광고성 내용이 있으면 발송할 수 없습니다. 광고성 내용은 수신 동의를 받은 사람에게 "
                   "브랜드 메시지(옛 친구톡)나 문자로 (광고) 표기, 보내는 쪽 이름과 연락처, 수신거부 방법을 넣어 따로 보내야 합니다.\n")
        out.append("| 줄 | 걸린 표현 | 그 줄 | 이유 |")
        out.append("|---|---|---|---|")
        for ln, word, line, why in ad_hits:
            out.append(f"| {ln} | {word} | {line} | {why} |")
        out.append("")
    else:
        out.append("광고성으로 자주 걸리는 표현(쿠폰, 할인, 이벤트, 적립금, 신제품, 장바구니 등)은 찾지 못했습니다. "
                   "표현 목록에 없는 홍보 문장이 있을 수 있으니 사람이 한 번 더 읽어 주세요.\n")
    if lengths:
        out.append(f"- 글자 수: 템플릿 {tmpl_len:,}자, 변수를 채운 뒤 가장 짧은 {min(lengths):,}자, 가장 긴 {max(lengths):,}자 "
                   f"(한도 {a.max_chars:,}자, 강조 제목과 부가 정보까지 합친 기준)")
    else:
        out.append(f"- 글자 수: 템플릿 {tmpl_len:,}자 (한도 {a.max_chars:,}자)")
    out.append("- 글자 수는 줄바꿈과 띄어쓰기를 포함해 파이썬 글자 수로 계산했습니다. 대행사 화면의 글자 수와 조금 다를 수 있습니다.\n")

    out.append("## 보낼 시각\n")
    out.append(send_note + "\n")

    out.append(f"## 미리보기 ({min(a.preview, len(send))}명)\n")
    if stop:
        out.append("판정이 멈춤이라 이대로 보낼 수 없는 문구입니다. 무엇이 걸렸는지 보시라고 값을 채워 보여 드립니다.\n")
    out.append("실제 값을 채운 문구입니다. 전화번호는 가운데 4자리를 가렸습니다.\n")
    for ln, d, _v, text in send[: a.preview]:
        out.append(f"`{mask(d)}` (목록 {ln}번 줄)\n")
        out.append("```")
        out.append(text)
        out.append("```\n")

    out.append("## 제외한 사람\n")
    if excluded:
        out.append("| 목록 줄 번호 | 전화번호(가림) | 제외 이유 |")
        out.append("|---|---|---|")
        for ln, m, rs in excluded:
            out.append(f"| {ln} | {m} | {rs} |")
        out.append("")
    else:
        out.append("없습니다.\n")

    out.append("## 만든 파일\n")
    if stop:
        out.append(f"- 대행사 업로드용 파일은 만들지 않았습니다. 판정이 멈춤이라 실수로 올리는 일을 막기 위해서입니다. 문제를 고친 뒤 다시 돌리면 만들어집니다(보낼 수 있는 사람 {len(send)}명).")
    else:
        out.append(f"- 대행사 업로드용(원래 번호 그대로, 외부에 돌리지 마세요): `{up_path}` ({len(send)}명)")
    out.append(f"- 제외한 사람과 이유(번호 가림): `{ex_path}` ({len(excluded)}명)")
    out.append(f"- 이 요약: `{md_path}`")
    if not stop:
        out.append("- 업로드 파일을 엑셀로 열었다 저장하면 전화번호 앞자리 0이 사라질 수 있습니다. 열지 말고 그대로 올리거나, 엑셀에서 전화번호 열을 텍스트로 불러오세요.")
        out.append("- 업로드 파일의 열 순서와 이름은 대행사 양식에 맞춰 바꿔야 할 수 있습니다. 대행사 화면의 엑셀 양식을 먼저 내려받아 확인하세요.")

    report = "\n".join(out) + "\n"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
    sys.exit(1 if stop else 0)


if __name__ == "__main__":
    main()
