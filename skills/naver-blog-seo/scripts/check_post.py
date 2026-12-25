#!/usr/bin/env python3
"""네이버 블로그 초안(.txt 또는 .md)을 읽어 검색 노출과 표기 의무에 관련된 항목을 점검하고
Markdown으로 출력한다.

읽기 전용이다. 블로그에 접속하거나 글을 올리지 않는다.
네이버 검색 순위 기준은 공개되지 않았으므로, 이 스크립트의 기준값은 대부분 경험칙이다.
경험칙으로 정한 기준은 출력에 "(경험칙)"으로 표시한다.

사용법(스킬 폴더에서 실행):
  python3 scripts/check_post.py 초안.txt --keyword "원목 수납장" [--sub "거실 수납장,수납장 조립"]
                                [--sponsored yes|no|unknown] [--titles "후보1|후보2|후보3"]
  제목 후보만 비교(초안 없이):
  python3 scripts/check_post.py --keyword "원목 수납장" --titles "후보1|후보2"
"""
import argparse
import os
import re
import sys

# 경험칙 기준값(네이버가 공개한 숫자가 아니다)
MIN_CHARS = 1000            # 본문 글자 수(공백 제외)가 이보다 적으면 "짧은 편"으로 알린다
DENSITY_WARN = 3.0          # 대표 키워드가 본문 글자의 몇 %를 넘으면 "확인"으로 알릴지
PER_1000_WARN = 6.0         # 공백 제외 1,000자당 대표 키워드 등장 횟수 "확인" 기준
STRONG = 2.0                # 위 기준의 몇 배를 넘으면 "경고"로 올릴지
MIN_REPEAT = 4              # 등장 횟수가 이보다 적으면 비율이 높아도 반복으로 보지 않는다(짧은 글 오탐 방지)
LONG_PARA = 300             # 한 문단이 공백 제외 이 글자 수를 넘으면 모바일에서 읽기 어렵다고 알린다
TITLE_LONG = 40             # 제목이 공백 포함 이 글자 수를 넘으면 검색 결과에서 잘릴 수 있다고 알린다
FIRST_PART_CHARS = 200      # "첫 부분"으로 볼 본문 앞부분 길이(공백 제외)

IMAGE_PATTERNS = [
    r"!\[[^\]]*\]\([^)]*\)",                       # ![설명](주소)
    r"<img\b[^>]*>",                               # <img ...>
    r"\[(?:사진|이미지|그림|동영상|영상|움짤|GIF|gif)[^\]]{0,20}\]",  # [사진], [사진1], [이미지: 거실]
    r"\((?:사진|이미지)\s*\d*\)",                   # (사진), (사진2)
]
HASHTAG_RE = re.compile(r"(?<![\w&])#[^\s#]+")      # #원목수납장 (Markdown 제목 "# 제목"은 # 뒤에 띄어쓰기가 있어 제외)

# 과장으로 보일 수 있는 표현(띄어쓰기를 뺀 글에 정규식으로 찾는다). 사실이면 근거를 함께 쓰고, 아니면 고친다.
EXAGGERATION = [
    ("최고", r"최고(?!급)"), ("최상", r"최상(?!급)"), ("최저가", r"최저가"), ("가장 싼", r"가장싼"),
    ("1위", r"(?<![\d.])1위"), ("1등", r"(?<![\d.])1등"), ("유일한", r"유일한(?!점)"), ("유일무이", r"유일무이"),
    ("완벽", r"완벽"), ("100%", r"100%"), ("무조건", r"무조건"), ("절대", r"절대"), ("기적", r"기적"),
    ("보장", r"보장(?!기간)"), ("부작용 없음", r"부작용(이)?없"), ("평생", r"평생"), ("영구", r"영구"),
    ("전혀 없음", r"전혀없"), ("누구나", r"누구나"), ("강추", r"강추"), ("인생템", r"인생템"), ("MD 추천", r"md추천"),
]
# 판매를 이끄는 표현: 많으면 정보 글보다 광고 글로 읽힌다
SALES_CALL = [
    "구매 링크", "지금 구매", "바로 구매", "할인 코드", "쿠폰", "최저가", "특가", "한정 수량",
    "오늘만", "품절 임박", "링크 클릭", "프로필 링크", "공동구매",
]
# 경제적 대가 표기로 보는 말
DISCLOSURE = [
    "협찬", "체험단", "유료 광고", "광고", "[AD]", "원고료", "제품 제공", "제품을 제공받", "무상으로 제공받",
    "제공받아 작성", "지원받아 작성", "대가를 받", "수수료를 받", "수수료를 지급받", "파트너스 활동",
    "업체로부터", "브랜드로부터",
]
# "광고 아니고", "체험단 아님", "협찬 없이" 같은 부정 표현은 표기로 보지 않는다
NEGATED_RE = re.compile(r"(협찬|체험단|광고|유료광고|원고료)(이|가|은|는|도)?(아니|아님|아닌|없|같지|처럼|느낌)")
# 대가가 없다는 뜻의 말
SELF_PAID = ["내돈내산", "내 돈 내 산", "직접 구매", "사비로 구매", "제 돈으로"]
# 2024-12-01 개정 지침에서 "명확한 표시"에서 빠진 조건부, 불확정 표현
VAGUE_DISCLOSURE = ["수수료를 받을 수", "수수료를 지급받을 수", "수수료를 제공받을 수", "원고료를 받을 수",
                    "대가를 받을 수", "제공받을 수 있"]


def nospace(s):
    return re.sub(r"\s+", "", s)


def read_text(path):
    if not os.path.exists(path):
        sys.exit(f"파일을 찾지 못했습니다: {path}\n경로를 다시 확인해 주세요.")
    if not path.lower().endswith((".txt", ".md", ".markdown")):
        sys.exit("초안은 .txt 또는 .md 파일로 주세요. 워드나 한글 파일이면 본문을 복사해 .txt로 저장하면 됩니다.")
    data = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp949", "euc-kr"):
        try:
            text = data.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        sys.exit("파일 글자 인코딩을 읽지 못했습니다. UTF-8로 다시 저장해 주세요.")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not text.strip():
        sys.exit("파일이 비어 있습니다. 첫 줄에 제목, 그 아래에 본문을 넣어 주세요.")
    return text


def strip_images(s):
    for p in IMAGE_PATTERNS:
        s = re.sub(p, " ", s)
    return s


def plain(s):
    """Markdown 표시와 해시태그를 걷어 낸 글(글자 수, 키워드 계산용)."""
    s = strip_images(s)
    s = re.sub(r"^\s{0,3}#{1,6}\s+", "", s, flags=re.M)
    s = HASHTAG_RE.sub(" ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)   # [글](링크) -> 글
    s = re.sub(r"[*_`>]", "", s)
    return s


def clean_for_disclosure(s):
    return NEGATED_RE.sub("", nospace(s).lower())


def find_terms(text, terms, negate=False):
    """띄어쓰기를 무시하고 찾는다. 띄어쓰기만 다른 말("구매 링크", "구매링크")은 한 번만 집계한다."""
    found, done = [], set()
    low = clean_for_disclosure(text) if negate else nospace(text).lower()
    for t in terms:
        k = nospace(t).lower()
        if k in done:
            continue
        done.add(k)
        n = low.count(k)
        if n:
            found.append((t, n))
    # 더 긴 말에 들어 있는 짧은 말은 뺀다(예: "유료 광고"가 있으면 "광고"는 따로 적지 않음)
    return [(t, n) for t, n in found
            if not any(t != o and nospace(t).lower() in nospace(o).lower() for o, _ in found)]


def find_exaggeration(text):
    low = nospace(text).lower()
    out = []
    for name, pat in EXAGGERATION:
        n = len(re.findall(pat, low))
        if n:
            out.append((name, n))
    return out


def looks_like_disclosure(line):
    return bool(find_terms(line, DISCLOSURE, negate=True)) and len(nospace(line)) >= 12 and \
        re.search(r"(작성|제공|광고|협찬)[^가-힣]*(했|하였|합|입|됩|된|받)?[가-힣]*[.!]?\s*$", line.strip()) is not None


def split_title(text):
    """첫 줄을 제목으로 본다. 첫 줄이 협찬 안내 문장이면 그 다음 줄을 제목으로 보고 안내 문장은 본문 맨 앞에 둔다."""
    lines = text.split("\n")
    idxs = [i for i, l in enumerate(lines) if l.strip()]
    i0 = idxs[0]
    lead = ""
    if looks_like_disclosure(lines[i0]) and not lines[i0].lstrip().startswith("#") and len(idxs) > 1:
        lead = lines[i0].strip()
        i0 = idxs[1]
    title = lines[i0].strip()
    title = re.sub(r"^#{1,6}\s*", "", title)
    title = re.sub(r"^제목\s*[:：]\s*", "", title)
    body = (lead + "\n\n" if lead else "") + "\n".join(lines[i0 + 1:])
    return title, body, lead


HEADING_RE = re.compile(r"^\s*(?:[■□▶▷◆◇●○★☆✔✅]|\d{1,2}[.)](?!\d)|소제목\s*[:：])\s*\S")


def is_heading(line):
    s = line.strip()
    if not s:
        return False
    if re.match(r"^\s{0,3}#{1,6}\s+\S", line):
        return True
    return bool(HEADING_RE.match(line)) and len(nospace(s)) <= 30 and not re.search(r"[.!?]$", s)


def headings(body):
    return [re.sub(r"^#{1,6}\s*", "", l.strip()) for l in body.split("\n") if is_heading(l)]


def paragraphs(body):
    """문단 = 빈 줄로 나뉜 덩어리. 소제목만 있는 줄, 이미지나 [구매 링크] 같은 자리 표시만 있는 줄은 문단으로 치지 않는다.
    각 문단에 그 문단이 속한 소제목을 붙인다."""
    out, cur = [], "(첫 소제목 전)"
    for b in re.split(r"\n\s*\n", body):
        lines = [l for l in b.split("\n") if l.strip()]
        rest = []
        for l in lines:
            if is_heading(l):
                cur = re.sub(r"^#{1,6}\s*", "", l.strip())
            else:
                rest.append(l)
        txt = "\n".join(rest)
        if re.fullmatch(r"\s*(\[[^\]]*\]\s*)+", txt or " "):
            continue
        n = len(nospace(plain(txt)))
        if n:
            out.append((txt, n, cur))
    return out


def count_kw(hay, kw):
    """띄어쓰기를 무시하고 키워드 등장 횟수를 계산한다."""
    k = nospace(kw).lower()
    return nospace(hay).lower().count(k) if k else 0


def sentences(body):
    parts = re.split(r"(?<=[.!?。])\s+|\n+", plain(body))
    return [p.strip() for p in parts if len(nospace(p)) >= 8]


def shorten(s, n=40):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n] + "..."


def title_rows(title, kw, subs):
    rows = []
    n = count_kw(title, kw)
    pos = nospace(title).lower().find(nospace(kw).lower())
    rows.append(("길이(공백과 표기 문구 포함)", f"{len(title)}자",
                 "확인: 검색 결과에서 뒤가 잘릴 수 있습니다(경험칙, 확실하지 않음)" if len(title) > TITLE_LONG else "괜찮음"))
    if n == 0:
        rows.append(("대표 키워드 포함", "없음", "경고: 제목에 대표 키워드가 없습니다. 검색어가 제목이나 본문에 있어야 검색 결과에 나옵니다(네이버 공식)"))
    else:
        where = "앞부분" if pos <= len(nospace(title)) // 3 else "뒷부분"
        rows.append(("대표 키워드 포함", f"{n}번, {where}",
                     "괜찮음" if n == 1 else "경고: 제목에 같은 키워드를 반복하면 어뷰징으로 볼 수 있습니다(네이버 공식)"))
    if subs:
        sub_in = [s for s in subs if count_kw(title, s)]
        rows.append(("함께 볼 키워드 포함", ", ".join(sub_in) if sub_in else "없음", "참고"))
    ex = find_exaggeration(title)
    rows.append(("과장으로 보일 수 있는 말", ", ".join(t for t, _ in ex) if ex else "없음",
                 "확인: 근거가 있는지 봅니다" if ex else "괜찮음"))
    return rows


def titles_table(cands, kw, subs):
    out = ["| 후보 | 길이(공백 포함) | 대표 키워드 | 함께 볼 키워드 | 과장으로 보일 수 있는 말 | 대가 표기 |",
           "|---|---|---|---|---|---|"]
    for t in cands:
        n = count_kw(t, kw)
        kwtxt = "없음" if n == 0 else (f"{n}번(반복 경고)" if n > 1 else "1번")
        subtxt = ", ".join(s for s in subs if count_kw(t, s)) or "없음"
        ex_t = ", ".join(x for x, _ in find_exaggeration(t)) or "없음"
        dt = ", ".join(x for x, _ in find_terms(t, DISCLOSURE, negate=True)) or "없음"
        ln = f"{len(t)}자" + ("(긴 편, 경험칙)" if len(t) > TITLE_LONG else "")
        out.append(f"| {t} | {ln} | {kwtxt} | {subtxt} | {ex_t} | {dt} |")
    return out


FOOTER = ["---", "이 점검은 글자와 표기를 기계적으로 확인한 것입니다. 네이버 검색 순위는 공개되지 않았고, 이 결과가 노출을 보장하지 않습니다."]


def main():
    ap = argparse.ArgumentParser(description="네이버 블로그 초안 점검(읽기 전용)")
    ap.add_argument("file", nargs="?", help="초안 파일(.txt 또는 .md). 첫 줄을 제목으로 봅니다. --titles만 비교할 때는 빼도 됩니다.")
    ap.add_argument("--keyword", required=True, help="대표 키워드 하나(예: \"원목 수납장\")")
    ap.add_argument("--sub", default="", help="함께 볼 키워드, 쉼표로 구분")
    ap.add_argument("--sponsored", choices=["yes", "no", "unknown"], default="unknown",
                    help="제품, 돈, 할인, 제휴 수수료 등 대가를 받고 쓴 글인지(yes/no/unknown)")
    ap.add_argument("--titles", default="", help="비교할 제목 후보, | 로 구분")
    ap.error = lambda msg: sys.exit(
        "명령을 이해하지 못했습니다: " + msg + "\n"
        "예: python3 scripts/check_post.py 초안.txt --keyword \"원목 수납장\" --sub \"거실 수납장\" --sponsored yes")
    a = ap.parse_args()

    kw = a.keyword.strip()
    if not nospace(kw):
        sys.exit("--keyword에 대표 키워드를 하나 넣어 주세요. 예: --keyword \"원목 수납장\"")
    subs = [s.strip() for s in a.sub.split(",") if s.strip()]
    cands = [t.strip() for t in a.titles.split("|") if t.strip()]
    out = []
    p = out.append

    if not a.file:
        if not cands:
            sys.exit("초안 파일을 주거나, 제목 후보만 비교하려면 --titles \"후보1|후보2\"를 넣어 주세요.")
        p("# 제목 후보 비교\n")
        p(f"- 대표 키워드: {kw}")
        if subs:
            p(f"- 함께 볼 키워드: {', '.join(subs)}")
        p("")
        out += titles_table(cands, kw, subs)
        p("")
        print("\n".join(out + FOOTER))
        return

    text = read_text(a.file)
    title, body, lead = split_title(text)
    if not nospace(plain(body)) or nospace(plain(body)) == nospace(plain(lead)):
        sys.exit("제목 아래에 본문이 없습니다. 첫 줄은 제목, 그 아래 줄부터 본문으로 읽습니다.")

    body_plain = plain(body)
    chars = len(nospace(body_plain))
    chars_with_space = len(re.sub(r"\n+", "", body_plain).strip())
    paras = paragraphs(body)
    heads = headings(body)
    images = sum(len(re.findall(pt, body)) for pt in IMAGE_PATTERNS)
    tags = HASHTAG_RE.findall(re.sub(r"^\s{0,3}#{1,6}\s+", "", body, flags=re.M))
    tag_kw = sum(count_kw(t, kw) for t in tags)
    kw_body = count_kw(body_plain, kw)
    kw_len = len(nospace(kw))
    density = kw_body * kw_len / chars * 100 if chars else 0
    per1000 = kw_body / chars * 1000 if chars else 0
    body_paras = [x for x in paras if not (lead and x[0].strip() == lead)]
    first_para = body_paras[0][0] if body_paras else ""
    first_part = nospace(body_plain)[:FIRST_PART_CHARS]

    warns, checks = [], []
    p("# 네이버 블로그 초안 점검 결과\n")
    p(f"- 파일: {a.file}")
    p(f"- 제목(첫 줄로 읽음): {title}")
    if lead:
        p(f"- 첫 줄이 대가 안내 문장이라 그 다음 줄을 제목으로 읽었습니다: \"{shorten(lead, 50)}\"")
    p(f"- 대표 키워드: {kw}")
    if subs:
        p(f"- 함께 볼 키워드: {', '.join(subs)}")
        inner = [s for s in subs if count_kw(s, kw)]
        if inner:
            p(f"- 대표 키워드를 품은 함께 볼 키워드: {', '.join(inner)}. 이 말을 쓸 때마다 대표 키워드 횟수도 함께 올라갑니다.")
    p(f"- 대가를 받은 글인지: {dict(yes='예', no='아니오', unknown='모름(묻지 않음)')[a.sponsored]}")
    p("- 기준값 중 (경험칙)으로 표시한 것은 네이버가 공개한 숫자가 아닙니다. 참고만 합니다.\n")

    # 1. 전체 숫자
    p("## 1. 전체 숫자\n")
    p("| 항목 | 값 | 판단 |")
    p("|---|---|---|")
    p(f"| 본문 글자 수(공백 제외, 이미지 자리와 해시태그 제외) | {chars:,}자 | "
      f"{'짧은 편(경험칙: ' + format(MIN_CHARS, ',') + '자 미만, 확실하지 않음)' if chars < MIN_CHARS else '괜찮음'} |")
    p(f"| 본문 글자 수(공백 포함) | {chars_with_space:,}자 | 참고 |")
    p(f"| 문단 수(소제목 줄, 자리 표시만 있는 줄 제외) | {len(paras)}개 | 참고 |")
    head_judge = "괜찮음"
    if not heads:
        head_judge = "확인: 소제목이 없으면 읽기 어렵습니다(네이버 공식 권장: 소제목, 문단 나누기)"
    elif chars >= 1500 and len(heads) < 2:
        head_judge = "확인: 글 길이에 비해 적습니다(경험칙)"
    p(f"| 소제목 수 | {len(heads)}개 | {head_judge} |")
    p(f"| 이미지 자리 표시 수 | {images}개 | {'확인: 이미지가 없습니다' if images == 0 else '참고'} |")
    if tags:
        p(f"| 해시태그 수 | {len(tags)}개 | 참고(키워드 횟수와 글자 수에서 뺌) |")
    p("")
    if heads:
        p("소제목: " + " / ".join(shorten(h, 25) for h in heads) + "\n")
    if chars < MIN_CHARS:
        checks.append(f"본문이 공백 제외 {chars:,}자로 짧은 편입니다(경험칙, 확실하지 않음). 네이버는 '충분한 길이의 정보와 분석'을 좋은 문서의 특성으로 들었지만 몇 자라는 기준은 밝히지 않았습니다. 지어낸 내용으로 늘리지 않습니다.")
    if not heads:
        checks.append("소제목이 없습니다. 네이버 Search Advisor는 제목, 소제목, 문단 나누기를 권합니다.")
    if images == 0:
        checks.append("이미지 자리 표시([사진], ![]())가 없습니다. 직접 찍은 사진은 경험을 보여 주는 근거가 됩니다.")

    # 2. 제목
    p("## 2. 제목\n")
    p("| 항목 | 값 | 판단 |")
    p("|---|---|---|")
    for name, val, judge in title_rows(title, kw, subs):
        p(f"| {name} | {val} | {judge} |")
        if judge.startswith("경고"):
            warns.append(f"제목({name}): {judge[4:]}")
        elif judge.startswith("확인") and name.startswith("과장"):
            checks.append(f"제목에 과장으로 보일 수 있는 말이 있습니다: {val}")
        elif judge.startswith("확인"):
            checks.append(f"제목이 공백 포함 {len(title)}자입니다. {judge[4:]}")
    p("")

    # 3. 대표 키워드
    p("## 3. 대표 키워드와 함께 볼 키워드\n")
    in_first = count_kw(plain(first_para), kw) > 0
    p("| 항목 | 값 | 판단 |")
    p("|---|---|---|")
    p(f"| 첫 문단에 대표 키워드 | {'있음' if in_first else '없음'} | "
      f"{'괜찮음' if in_first else '확인: 첫 문단에서 무엇을 다루는 글인지 밝히면 읽는 사람이 빨리 압니다(경험칙)'} |")
    over = kw_body >= MIN_REPEAT and (density > DENSITY_WARN or per1000 > PER_1000_WARN)
    strong = kw_body >= MIN_REPEAT and (density > DENSITY_WARN * STRONG or per1000 > PER_1000_WARN * STRONG)
    if kw_body == 0:
        kw_judge = "경고: 본문에 대표 키워드가 한 번도 없습니다"
    elif strong:
        kw_judge = f"경고: 기준의 {STRONG:g}배를 넘는 반복입니다. 자연스러운 문장으로 바꿉니다"
    elif over:
        kw_judge = f"확인: 반복이 많은 편입니다(경험칙: 비율 {DENSITY_WARN:g}% 또는 1,000자당 {PER_1000_WARN:g}번 초과, 확실하지 않음)"
    else:
        kw_judge = "괜찮음"
    p(f"| 본문 등장 횟수(띄어쓰기 무시, 해시태그 제외) | {kw_body}번 | {kw_judge} |")
    p(f"| 본문 글자 중 키워드 비율 = 키워드 {kw_len}자 x {kw_body}번 / 본문 {chars:,}자 | {density:.1f}% | 참고 |")
    p(f"| 공백 제외 1,000자당 등장 횟수 | {per1000:.1f}번 | 참고 |")
    if tags:
        p(f"| 해시태그 안의 대표 키워드 | {tag_kw}번 | 참고 |")
    for s in subs:
        n = count_kw(body_plain, s)
        p(f"| 함께 볼 키워드 \"{s}\" | {n}번 | {'확인: 본문에 없습니다. 이 주제를 다루지 않는다면 억지로 넣지 않습니다' if n == 0 else '참고'} |")
    p("")
    if not in_first:
        if kw_body >= 3:
            checks.append("첫 문단에 대표 키워드가 없습니다. 키워드를 더 넣으라는 뜻이 아닙니다. 뒤에 있는 반복 중 하나를 첫 문단으로 옮겨 글의 주제를 먼저 밝히는 정도면 됩니다(경험칙).")
        else:
            checks.append("첫 문단에 대표 키워드가 없습니다. 첫 문단에서 글의 주제를 밝히면 좋습니다(경험칙, 억지로 넣을 필요는 없습니다).")
    if kw_body == 0:
        warns.append(f"본문에 대표 키워드(\"{kw}\")가 한 번도 나오지 않습니다. 검색어가 제목이나 본문에 있어야 검색 결과에 나옵니다(네이버 공식). 다른 말로 썼다면 실제로 검색하는 말인지 확인합니다.")
    elif strong or over:
        msg = (f"본문에서 대표 키워드 \"{kw}\" 등장 횟수가 {kw_body}번(비율 {density:.1f}%, 1,000자당 {per1000:.1f}번)입니다. "
               "네이버는 같은 키워드를 의도적으로 반복하는 것을 스팸 유형(키워드 반복, 남용)으로 안내합니다. "
               "몇 번부터 문제인지는 공개되지 않았습니다. 대명사나 구체적인 이름으로 바꿉니다.")
        (warns if strong else checks).append(msg)

    # 4. 문단과 반복 문장
    p("## 4. 문단 길이와 같은 문장 반복\n")
    longs = [(i + 1, b, n, h) for i, (b, n, h) in enumerate(paras) if n > LONG_PARA]
    avg = sum(n for _, n, _ in paras) / len(paras) if paras else 0
    p(f"- 문단 평균 길이: 공백 제외 {avg:.0f}자, 가장 긴 문단: {max((n for _, n, _ in paras), default=0)}자")
    if longs:
        p(f"- {LONG_PARA}자(경험칙)를 넘는 긴 문단 {len(longs)}개\n")
        p("| 문단 번호 | 속한 소제목 | 길이(공백 제외) | 시작 부분 |")
        p("|---|---|---|---|")
        for i, b, n, h in longs:
            p(f"| {i} | {shorten(h, 20)} | {n}자 | {shorten(plain(b))} |")
        p("")
        checks.append(f"공백 제외 {LONG_PARA}자가 넘는 문단이 {len(longs)}개 있습니다("
                      + ", ".join(f"'{shorten(h, 15)}' 아래" for _, _, _, h in longs)
                      + "). 모바일에서는 두세 문단으로 나누면 읽기 쉽습니다(경험칙).")
    else:
        p(f"- {LONG_PARA}자(경험칙)를 넘는 긴 문단: 없음")
    seen = {}
    for s in sentences(body):
        seen.setdefault(re.sub(r"[^\w가-힣]", "", s), []).append(s)
    tk = re.sub(r"[^\w가-힣]", "", title)
    dups = []
    for k, v in seen.items():
        if k == tk:
            dups.append((f"(제목과 같은 문장) {v[0]}", len(v)))
        elif len(v) >= 2:
            dups.append((v[0], len(v)))
    if dups:
        p(f"- 같은 문장이 두 번 이상 나온 곳, 또는 본문에 제목을 그대로 다시 쓴 곳 {len(dups)}개\n")
        p("| 문장 | 본문 등장 횟수 |")
        p("|---|---|")
        for s, n in dups:
            p(f"| {shorten(s, 50)} | {n}번 |")
        warns.append(f"같은 문장을 반복하거나 제목을 본문에 다시 쓴 곳이 {len(dups)}개 있습니다. 네이버 공식 블로그는 이미지마다 제목과 같은 문구를 반복한 글을 나쁜 예로 들었습니다. 사진 아래에는 그 사진의 설명을 씁니다.")
    else:
        p("- 같은 문장 반복: 없음(글자까지 같은 문장만 찾습니다. 비슷하게 바꿔 쓴 문장은 사람이 봅니다)")
    p("")

    # 5. 광고성 표현과 대가 표기
    p("## 5. 광고성 표현과 대가 표기\n")
    ex = find_exaggeration(body_plain)
    sc = find_terms(body_plain, SALES_CALL)
    disc_title = find_terms(title, DISCLOSURE, negate=True)
    disc_first = find_terms(first_part, DISCLOSURE, negate=True)
    disc_all = find_terms(body_plain, DISCLOSURE, negate=True)
    vague = find_terms(title + "\n" + body_plain, VAGUE_DISCLOSURE)
    selfpaid = find_terms(title + "\n" + body_plain, SELF_PAID)
    negated = NEGATED_RE.findall(nospace(title + body_plain).lower())
    if disc_title:
        loc = "제목"
    elif disc_first:
        loc = f"본문 첫 부분(앞 {FIRST_PART_CHARS}자 안)"
    elif disc_all:
        loc = "본문 중간이나 끝에만 있음"
    else:
        loc = "없음"
    p("| 항목 | 찾은 말(횟수) |")
    p("|---|---|")
    p(f"| 과장으로 보일 수 있는 말 | {', '.join(f'{t}({n})' for t, n in ex) if ex else '없음'} |")
    p(f"| 판매를 이끄는 말 | {', '.join(f'{t}({n})' for t, n in sc) if sc else '없음'} |")
    p(f"| 대가 표기 위치 | {loc} |")
    p(f"| 대가 표기로 본 말 | {', '.join(t for t, _ in (disc_title or disc_first or disc_all)) or '없음'} |")
    if negated:
        p(f"| 표기로 보지 않은 말(\"아니고\", \"없이\" 같은 부정 표현) | {', '.join(sorted(set(x[0] for x in negated)))} |")
    if selfpaid:
        p(f"| 대가 없음을 밝힌 말 | {', '.join(t for t, _ in selfpaid)} |")
    p("")
    if ex:
        checks.append("과장으로 보일 수 있는 말: " + ", ".join(t for t, _ in ex) + ". 사실이면 근거(시험 성적, 소재 표기)를 함께 쓰고, 근거가 없으면 고칩니다.")
    if sum(n for _, n in sc) >= 3:
        checks.append(f"판매를 이끄는 말이 {sum(n for _, n in sc)}번 나옵니다. 정보보다 판매 문구가 많으면 광고 글로 읽힙니다.")
    if any(t in ("할인 코드", "구매 링크", "링크 클릭", "프로필 링크") for t, _ in sc) and a.sponsored != "no":
        checks.append("할인 코드나 구매 링크가 있습니다. 글쓴이가 이 코드나 링크로 판매 수수료를 받는다면 그것도 대가입니다. 표기에 함께 밝힙니다.")
    if vague:
        warns.append("\"" + vague[0][0] + "...\" 같은 조건부 표현은 2024-12-01 개정 추천보증 심사지침에서 명확한 표시 예시에서 빠졌습니다. \"OO로부터 제품을 제공받아 작성했습니다\"처럼 분명하게 씁니다.")
    if a.sponsored == "yes":
        if loc == "없음":
            warns.append("대가를 받은 글인데 표기가 없습니다. 공정위 추천보증 심사지침에 따라 제목이나 본문 첫 부분에 \"OO로부터 제품을 제공받아 작성한 글입니다\"처럼 씁니다.")
        elif loc.startswith("본문 중간"):
            warns.append("대가 표기가 본문 중간이나 끝에만 있습니다. 2024-12-01부터 블로그 같은 글 중심 매체는 제목이나 첫 부분에 표기해야 합니다. 맨 앞으로 옮깁니다.")
    elif a.sponsored == "unknown":
        if loc.startswith("본문 중간"):
            warns.append("대가 표기로 보이는 말이 본문 중간이나 끝에만 있습니다. 대가를 받은 글이면 제목이나 첫 부분으로 옮겨야 합니다.")
        elif loc == "없음" and (sc or ex):
            checks.append("대가 표기가 없습니다. 제품, 돈, 할인, 쿠폰, 제휴 수수료 등 대가를 받은 글인지 확인합니다. 받았다면 제목이나 첫 부분에 표기합니다.")
    elif a.sponsored == "no" and loc != "없음":
        checks.append(f"대가를 받지 않은 글이라고 했는데 대가 표기로 보이는 말({', '.join(t for t, _ in (disc_title or disc_first or disc_all))})이 있습니다. 어느 쪽이 맞는지 확인합니다.")
    if selfpaid and disc_all:
        warns.append("\"내돈내산\" 같은 말과 대가 표기가 함께 있습니다. 둘 중 하나는 사실과 다릅니다. 확인합니다.")

    # 6. 요약
    p("## 6. 고칠 것 요약\n")
    p(f"경고 {len(warns)}개, 확인 {len(checks)}개\n")
    if warns:
        p("**경고**(네이버 공식 안내나 공정위 지침에 걸리는 것, 먼저 고칩니다)\n")
        for w in warns:
            p(f"- {w}")
        p("")
    if checks:
        p("**확인**(경험칙이거나 사정에 따라 다른 것)\n")
        for c in checks:
            p(f"- {c}")
        p("")
    if not warns and not checks:
        p("스크립트가 찾은 문제는 없습니다. 내용이 정확하고 직접 겪은 이야기인지는 사람이 봅니다.\n")

    if cands:
        p("## 7. 제목 후보 비교\n")
        out += titles_table(cands, kw, subs)
        p("")

    print("\n".join(out + FOOTER))


if __name__ == "__main__":
    main()
