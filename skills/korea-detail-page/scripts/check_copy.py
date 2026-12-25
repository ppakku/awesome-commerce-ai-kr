#!/usr/bin/env python3
"""상세페이지 카피(Markdown, 텍스트)를 읽어 광고 관련 법에서 문제 되기 쉬운 표현과
모바일 한 화면 기준 글자 수를 점검하고 Markdown으로 출력한다.

읽기 전용이다. 파일을 바꾸지 않는다. 법률 자문이 아니라 사람이 다시 볼 곳을 짚어 주는 1차 점검이다.

사용법:
  python3 check_copy.py 카피.md [--category 식품|화장품|건강기능식품|의류|리빙]
"""
import argparse
import os
import re
import sys

CATEGORIES = ["식품", "화장품", "건강기능식품", "의류", "리빙"]
FOOD = {"식품", "건강기능식품"}
GOODS = {"의류", "리빙"}

# 관련 법 이름. 조문과 공식 링크는 references/ad-law.md에 있다.
LAW = {
    "표시광고법": "표시광고법 제3조(거짓, 과장, 기만, 부당 비교, 비방 금지), 제5조(광고 내용 실증)",
    "표시광고법-비교": "표시광고법 제3조 제1항 제3호(부당하게 비교하는 광고)",
    "식품8-1": "식품표시광고법 제8조 제1항 제1호(질병의 예방, 치료 효능 인식)",
    "식품8-2": "식품표시광고법 제8조 제1항 제2호(의약품으로 인식)",
    "식품8-3": "식품표시광고법 제8조 제1항 제3호(건강기능식품으로 인식)",
    "식품8-4": "식품표시광고법 제8조 제1항 제4호(거짓, 과장)",
    "식품10": "식품표시광고법 제10조(건강기능식품 등 광고 자율심의), 제8조 제1항 제10호",
    "화장품13-1": "화장품법 제13조 제1항 제1호(의약품으로 오인), 시행규칙 별표5 제2호 가목",
    "화장품13-2": "화장품법 제13조 제1항 제2호(기능성화장품으로 오인)",
    "화장품-전문가": "화장품법 시행규칙 별표5 제2호 다목(의사, 약사 등 추천 암시 금지)",
    "화장품-최고": "화장품법 시행규칙 별표5 제2호 바목(배타적인 '최고', '최상' 표현 금지)",
    "화장품13-5": "화장품법 제13조 제1항 제5호(사실과 달리 소비자를 속이거나 잘못 인식하게 함)",
    "의료기기26": "의료기기법 제26조 제7항(의료기기가 아닌 것을 의료기기처럼 인식하게 하는 광고 금지)",
}

FIX = "고칠 것"
PROOF = "근거 확인"

# 소재 표기(면 100% 등)는 사실 표기라 100% 규칙에서 뺀다.
FABRIC = r"(면|코튼|폴리에스터|폴리에스테르|폴리|린넨|리넨|마|울|양모|캐시미어|실크|견|레이온|텐셀|리오셀|모달|나일론|스판|스판덱스|아크릴|대나무|뱀부|구스|덕|다운|소재|원단|겉감|안감|충전재|혼용률|혼용)"
# 기능성화장품 의무 문구 "질병의 예방 및 치료를 위한 의약품이 아님"만 뺀다. 일반 문장 끝의 "않아요"로 빠져나가지 않게 좁게 잡는다.
NEGATION = re.compile(r"^.{0,20}?의약품이\s?아(?:님|닙니다|니에요)")
EVIDENCE = re.compile(r"(근거|기준\)|기준:|출처|조사|시험성적|시험 성적|성적서|인증번호|\d{4}[.\-년]\s?\d{1,2})")

RULES = [
    # 공통: 표시광고법
    dict(cats=None, level=FIX, law="표시광고법",
         pat=r"(최고급|최고(?!\s?\d)|최상급|최상(?!단)|최초|최대(?!\s?\d)|최강|최저가|역대급|독보적|독점|유일(?:한|하게)?|넘버원|No\.?\s?1(?!\d)|(?<!\d)1위|일등)",
         reason="객관적 근거 없이 쓰면 거짓, 과장 광고가 될 수 있습니다. 근거가 있어도 기준(누가, 언제, 무엇으로)을 함께 적어야 합니다.",
         alt="구체적인 사실로 바꿉니다. 예) '여름 이불 판매량 1위' 대신 '2026년 6월 자사몰 이불 판매량 1위(자사 집계)', '최고의 냉감' 대신 '냉감 수치 0.25W/cm²(시험성적서 기준)'"),
    dict(cats=None, level=PROOF, law="표시광고법",
         pat=r"(가장)(?!자리)",
         reason="'가장 ~한'은 최상급 표현일 수 있습니다. 상품의 우월함을 말하는 문장이면 비교 대상과 근거가 필요하고, '가장 많이 받은 질문'처럼 사실을 말하는 문장이면 그대로 둬도 됩니다.",
         alt="비교 대상과 수치를 적거나, 상품 자체의 사실로 바꿉니다. 예) '가장 시원한' 대신 '닿는 순간 서늘한 감촉'"),
    dict(cats=None, level=FIX, law="표시광고법",
         pat=r"(?<!\d)100\s?%", fabric_skip=True,
         reason="'100%'는 실증하기 어려운 절대 표현입니다(소재 혼용률 표기는 제외했습니다).",
         alt="측정한 수치와 조건을 그대로 적습니다. 예) '진드기 100% 차단' 대신 '집먼지진드기 차단율 98%(OO시험연구원, 2026.5)'"),
    dict(cats=None, level=FIX, law="표시광고법",
         pat=r"(완벽(?:한|하게|히)?|절대(?:로)?|무조건|영구(?:적)?|전혀 없)",
         reason="실증하기 어려운 절대 표현입니다. 소비자가 예외 없는 효과로 받아들일 수 있습니다.",
         alt="조건과 범위를 붙인 표현으로 바꿉니다. 예) '완벽 방수' 대신 '생활 방수(물 1컵 쏟음 시험 기준)'"),
    dict(cats=None, level=FIX, law="표시광고법",
         pat=r"(부작용\s?(?:이|은|도|걱정|걱정은|걱정도)?\s?(?:없|제로|0)|무해|인체에\s?해(?:가)?\s?없|100\s?%\s?안전|완전\s?안전|무자극|자극\s?(?:이|은)?\s?없)",
         reason="부작용이나 위험이 전혀 없다는 표현은 실증이 거의 불가능해 거짓, 과장 광고가 될 수 있습니다. 화장품은 화장품법 제13조 제1항 제5호, 식품은 식품표시광고법 제8조 제1항 제4호에도 걸릴 수 있습니다.",
         alt="받은 시험 결과만 조건과 함께 적습니다. 예) '피부 자극 없음' 대신 '피부 일차 자극 시험 완료(OO연구소, 2026.4, 대상 30명)'"),
    dict(cats=None, level=PROOF, law="표시광고법-비교",
         pat=r"(타사|경쟁사|다른 (?:제품|브랜드|회사)(?:과|와|보다)|시중 제품|일반 제품(?:보다|대비|과|와)|\d+\s?배\s?(?:더|이상|빠|오래|시원|따뜻))",
         reason="다른 제품과 비교하는 광고는 비교 대상, 기준, 시험 조건이 분명하고 객관적으로 확인될 때만 쓸 수 있습니다.",
         alt="비교 대상과 시험 조건을 함께 적거나, 자기 상품의 수치만 적습니다. 예) '타사보다 2배 시원' 대신 '접촉 냉감 0.25W/cm²(시험성적서 기준)'"),
    dict(cats=None, level=PROOF, law="표시광고법",
         pat=r"(친환경|무독성|무공해|천연|유기농|무첨가|논케미컬|노케미)",
         reason="친환경, 무독성, 천연 같은 말은 근거 범위를 넓게 받아들이기 쉬워 인증이나 시험 근거가 필요합니다.",
         alt="인증 이름과 번호, 또는 무엇을 넣지 않았는지 구체적으로 적습니다. 예) '무독성' 대신 '유해물질 안전기준 시험 적합(KC 인증번호 기재)'"),
    dict(cats=None, level=PROOF, law="표시광고법",
         pat=r"(오늘만|마감 임박|품절 임박|한정 수량|정가 대비|\d+\s?%\s?할인)",
         reason="기간, 수량, 할인 기준이 사실과 다르면 기만 광고가 될 수 있습니다.",
         alt="실제 기간, 수량, 할인 전 가격의 근거(직전 판매가 등)를 함께 적습니다."),

    # 식품, 건강기능식품
    dict(cats=FOOD, level=FIX, law="식품8-1",
         pat=r"(치료|완치|낫(?:는|게|습)|예방|항암|암\s?(?:예방|억제)|고혈압|당뇨|염증|아토피|변비\s?(?:해소|치료)|면역\s?질환|질병|질환)",
         reason="식품이 질병을 예방하거나 치료한다고 받아들여질 수 있습니다.",
         alt="질병 이름과 효능 대신 맛, 원료, 먹는 장면을 씁니다. 예) '변비 해소에 좋은' 대신 '식이섬유 5g이 든(1회 제공량 기준)'"),
    dict(cats=FOOD, level=FIX, law="식품8-2",
         pat=r"(의약품|약효|약처럼|보약|명약|처방|복용|투약|약리|효능\s?효과|해독|디톡스|독소\s?배출)",
         reason="식품을 의약품처럼 받아들이게 할 수 있습니다.",
         alt="'복용' 대신 '드세요', '약효' 대신 원료와 함량 같은 사실을 씁니다."),
    dict(cats={"식품"}, level=FIX, law="식품8-3",
         pat=r"(건강기능식품|기능성|면역력\s?(?:강화|증진|향상|개선)?|혈행|혈당|콜레스테롤|체지방|장\s?건강|간\s?건강|피로\s?(?:회복|개선)|기억력|관절\s?건강)",
         reason="일반 식품을 건강기능식품처럼 받아들이게 할 수 있습니다.",
         alt="기능 대신 원료, 맛, 식감, 먹는 때를 씁니다. 예) '면역력 강화 홍삼' 대신 '6년근 홍삼 농축액 30%'"),
    dict(cats={"건강기능식품"}, level=PROOF, law="식품10",
         pat=r"(면역력|혈행|혈당|콜레스테롤|체지방|장\s?건강|간\s?건강|피로|기억력|관절|뼈|눈\s?건강|기능성)",
         reason="건강기능식품은 식약처가 인정한 기능성 문구 그대로만 쓸 수 있고, 광고 전에 자율심의를 받아야 합니다.",
         alt="제품에 인정된 기능성 문구(예: '면역력 증진에 도움을 줄 수 있음')를 글자 그대로 쓰고, 심의 받은 문안과 대조합니다."),
    dict(cats=FOOD, level=FIX, law="식품8-4",
         pat=r"(살\s?빠지|살이\s?빠|다이어트\s?(?:효과|보장)|\d+\s?kg\s?감량|요요\s?없)",
         reason="체중 감량 효과를 단정하면 거짓, 과장 광고이거나 건강기능식품 오인 광고가 될 수 있습니다.",
         alt="열량, 당류 같은 영양 정보를 씁니다. 예) '1포 45kcal(1회 제공량 기준)'"),

    # 화장품
    dict(cats={"화장품"}, level=FIX, law="화장품13-1",
         pat=r"(치료|완치|염증|여드름\s?(?:치료|제거|없애|개선|완화)|트러블\s?(?:치료|완화|개선|제거|없애)|홍조\s?(?:치료|완화|개선)|가려움\s?(?:완화|개선|해소)|아토피|피부염|세포\s?재생|피부\s?재생|재생\s?크림|살균|소염|항염|흉터\s?(?:제거|치료)|기미\s?제거|주름\s?제거|탈모\s?(?:치료|방지)|발모|육모|지방\s?분해|셀룰라이트\s?제거|붓기\s?제거|독소\s?배출|디톡스|의약품|처방)",
         reason="화장품을 의약품처럼 받아들이게 할 수 있습니다.",
         alt="피부에 바르는 동안의 느낌과 인정된 기능만 씁니다. 예) '여드름 치료' 대신 '피지 많은 피부를 산뜻하게 정돈'"),
    dict(cats={"화장품"}, level=PROOF, law="화장품13-2",
         pat=r"(미백|화이트닝|브라이트닝|주름\s?개선|안티에이징|자외선\s?차단|SPF|PA\+|탈모\s?(?:완화|증상)|여드름성\s?피부)",
         reason="기능성화장품으로 심사, 보고된 제품만 기능성 효능을 표시할 수 있습니다.",
         alt="기능성화장품 심사, 보고를 마쳤는지 확인하고, 아니면 '맑은 피부 결로 가꿔 주는'처럼 기능을 단정하지 않는 표현으로 바꿉니다."),
    dict(cats={"화장품"}, level=FIX, law="화장품-전문가",
         pat=r"((?<!주)의사(?!항)|전문의|피부과\s?(?:전문의|의사|원장)|(?<![제절])약사|한의사|닥터|병원(?:에서|용|전용)|클리닉\s?전용|더마\s?(?:추천|처방))",
         reason="의사, 약사, 의료기관이 추천하거나 사용한다는 내용이나 암시는 표시할 수 없습니다.",
         alt="전문가 대신 사용 고객의 후기 수치나 시험 결과를 씁니다."),
    dict(cats={"화장품"}, level=FIX, law="화장품-최고",
         pat=r"(최고(?!\s?\d)|최상(?!단))",
         reason="화장품은 배타적인 '최고', '최상' 표현 자체를 쓰지 말라고 정해져 있습니다(근거가 있어도 피합니다).",
         alt="'최고' 없이 구체적인 사실을 씁니다. 예) '보습력 최고' 대신 '바른 뒤 8시간 피부 수분량 측정(대상 20명)'"),

    dict(cats={"화장품"}, level=PROOF, law="화장품13-5",
         pat=r"(피부과\s?테스트|더마\s?테스트|피부\s?자극\s?테스트|저자극|민감\s?피부도\s?안심|안심|붉은\s?기\s?(?:개선|완화)|피부\s?장벽\s?(?:회복|강화|개선)|인정(?:한|받은))",
         reason="시험이나 인정 근거가 있어야 하는 표현입니다. 누가 무엇을 시험, 인정했는지 없으면 소비자가 의학적 보증으로 받아들일 수 있습니다.",
         alt="시험 기관, 시험 항목, 대상 수, 날짜를 같은 화면에 적고, 시험 항목과 주장하는 효과가 맞는지 봅니다. 예) '피부과 테스트 완료' 대신 '피부 일차 자극 시험 완료(OO연구소, 2026.4, 대상 30명)'"),

    # 의류, 리빙: 의료기기 오인과 시험 수치
    dict(cats=GOODS, level=FIX, law="의료기기26",
         pat=r"(치료|완치|교정|척추|디스크|혈액\s?순환|혈류|통증\s?(?:완화|해소|감소)|불면증|숙면\s?보장|수면\s?장애|면역|아토피|비염|피부염|자세\s?교정|의료용|의료기기)",
         reason="의료기기가 아닌 상품을 의료기기와 비슷한 효능이 있는 것처럼 받아들이게 할 수 있습니다.",
         alt="몸의 증상 대신 사용감과 소재 사실을 씁니다. 예) '불면증 해소 이불' 대신 '뒤척여도 바스락 소리가 적은 원단'"),
    dict(cats=GOODS, level=PROOF, law="표시광고법",
         pat=r"(항균|살균|제균|99\.9\s?%|진드기\s?(?:차단|박멸|제거)|알레르기\s?(?:방지|차단|없)|냉감|쿨링\s?효과|흡습속건|자외선\s?차단|방수|발수)",
         reason="시험으로 확인해야 하는 기능입니다. 시험 기관, 시험 방법, 날짜가 없으면 실증 책임을 지기 어렵습니다.",
         alt="시험성적서의 기관, 방법, 수치, 날짜를 같은 줄이나 근거 섹션에 적습니다. 예) '항균 99.9%(황색포도상구균, OO시험연구원, 2026.5)'"),
]

# 모바일 한 화면 기준 글자 수(공백 포함). 근거는 references/sections.md
LIMITS = {"큰 제목": 24, "보조 문구": 40, "본문": 120}
FIELD = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*)?(큰 제목|보조 문구|본문)(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(.*)$")


def read_text(path):
    if not os.path.exists(path):
        sys.exit(f"파일을 찾지 못했습니다: {path}")
    if path.lower().endswith((".xlsx", ".xls", ".pdf", ".docx", ".hwp", ".png", ".jpg")):
        sys.exit("이 스크립트는 글(.md, .txt) 파일만 읽습니다. 카피를 Markdown이나 텍스트 파일로 저장해 주세요.")
    data = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp949", "euc-kr"):
        try:
            text = data.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        sys.exit("파일 글자 인코딩을 읽지 못했습니다. UTF-8로 다시 저장해 주세요.")
    if not text.strip():
        sys.exit("파일이 비어 있습니다. 점검할 카피를 넣어 주세요.")
    return text


def plain(s):
    s = re.sub(r"\*\*|__|`", "", s)
    return s.strip().strip("\"'“”‘’").strip()


# 고객이 보지 않는 작업용 섹션. 이 제목(## 이하)이 붙은 섹션은 점검에서 뺀다.
META = ("쓴 기본값", "비운 칸", "섹션 구성", "글꼴 지정", "표현 점검", "점검 결과", "디자이너에게", "작업 메모")
HEADING = re.compile(r"^\s*(#{1,6})\s+(.*)$")


def copy_lines(text):
    """점검할 줄만 (줄 번호, 줄) 로 돌려준다. 코드 블록, 주석, 작업용 섹션은 뺀다."""
    lines, skipped = [], []
    in_code, skip_level = False, None
    for no, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.strip().startswith("<!--"):
            continue
        h = HEADING.match(line)
        if h:
            level = len(h.group(1))
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and level >= 2 and any(w in h.group(2) for w in META):
                skip_level = level
                skipped.append(plain(h.group(2)))
                continue
        if skip_level is not None:
            continue
        lines.append((no, line))
    return lines, skipped


def check(lines, category):
    findings = []
    # 종류별 규칙을 먼저 본다. 같은 말을 공통 규칙과 종류별 규칙이 둘 다 찾으면 더 엄한 종류별 규칙을 남긴다.
    rules = [r for r in RULES if r["cats"] is not None] + [r for r in RULES if r["cats"] is None]
    for no, line in lines:
        for r in rules:
            if r["cats"] is not None and (category is None or category not in r["cats"]):
                continue
            for m in re.finditer(r["pat"], line, flags=re.IGNORECASE):
                if NEGATION.search(re.split(r"[.!?。]", line[m.start():], maxsplit=1)[0]):
                    continue  # 예) "질병의 예방 및 치료를 위한 의약품이 아님"
                if r.get("fabric_skip") and re.search(FABRIC + r"[^.,;]{0,6}$", line[:m.start()]):
                    continue  # 소재 혼용률
                level = r["level"]
                note = ""
                if level == FIX and r["law"] == "표시광고법" and EVIDENCE.search(line):
                    level = PROOF
                    note = " 같은 줄에 근거나 기준이 적혀 있어 '근거 확인'으로 낮췄습니다. 원자료가 실제로 있는지 확인하세요."
                findings.append(dict(no=no, word=m.group(0), level=level, reason=r["reason"] + note,
                                     law=LAW[r["law"]], alt=r["alt"], line=line.strip()))
    # 같은 줄, 같은 말은 한 번만
    seen, uniq = set(), []
    for f in findings:
        k = (f["no"], f["word"])
        if k not in seen:
            seen.add(k)
            uniq.append(f)
    return uniq


def lengths(lines):
    rows = []
    for no, line in lines:
        m = FIELD.match(line)
        if not m:
            continue
        kind, body = m.group(1), plain(m.group(2))
        if not body:
            continue
        n = len(body)
        rows.append(dict(no=no, kind=kind, n=n, limit=LIMITS[kind], over=n > LIMITS[kind], body=body))
    return rows


def cell(s, n=40):
    s = s.replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    ap = argparse.ArgumentParser(description="상세페이지 카피의 광고 표현과 글자 수를 점검합니다.")
    ap.add_argument("file")
    ap.add_argument("--category", choices=CATEGORIES, help="상품 종류. 빼면 공통 규칙(표시광고법)만 봅니다.")
    a = ap.parse_args()

    text = read_text(a.file)
    lines, skipped = copy_lines(text)
    found = check(lines, a.category)
    lens = lengths(lines)
    found.sort(key=lambda f: f["no"])
    fix = [f for f in found if f["level"] == FIX]
    proof = [f for f in found if f["level"] == PROOF]

    out = ["# 상세페이지 카피 점검 결과", ""]
    out.append(f"- 파일: {a.file}")
    out.append(f"- 읽은 줄: {len(text.splitlines())}줄")
    if skipped:
        out.append(f"- 점검에서 뺀 작업용 섹션: {', '.join(skipped)}")
    out.append(f"- 상품 종류: {a.category or '지정 안 함(공통 규칙만 점검, --category를 주면 종류별 규칙을 더합니다)'}")
    out.append(f"- 찾은 표현: {len(found)}건 (고칠 것 {len(fix)}건, 근거 확인 {len(proof)}건)")
    over = [r for r in lens if r["over"]]
    out.append(f"- 글자 수 점검: 큰 제목, 보조 문구, 본문 {len(lens)}개 중 기준을 넘은 것 {len(over)}개")
    out.append("")
    out.append("> 이 점검은 법률 자문이 아닙니다. 정해 둔 낱말 목록으로 찾는 1차 점검이라, 목록에 없는 말이나 문맥으로 생기는 문제는 놓칠 수 있고, "
               "괜찮은 문장을 짚을 수도 있습니다. 광고 심의나 행정처분이 걱정되면 전문가나 해당 협회 심의를 받으세요.")
    out.append("")

    for title, items, desc in [
        ("고칠 것", fix, "법 조항에 직접 걸릴 수 있는 표현입니다. 대안 표현으로 바꾸기를 권합니다."),
        ("근거 확인", proof, "근거 자료(시험성적서, 인증, 집계 기준)가 있으면 쓸 수 있는 표현입니다. 근거를 같은 화면에 적었는지 확인합니다."),
    ]:
        out.append(f"## {title}: {len(items)}건")
        out.append("")
        out.append(desc)
        out.append("")
        if not items:
            out.append("찾은 표현이 없습니다.")
            out.append("")
            continue
        out.append("| 줄 | 찾은 말 | 문장 | 이유 | 관련 법 | 대안 표현 |")
        out.append("|---|---|---|---|---|---|")
        for f in items:
            out.append(f"| {f['no']} | {cell(f['word'], 20)} | {cell(f['line'], 36)} | {cell(f['reason'], 400)} | {f['law']} | {cell(f['alt'], 400)} |")
        out.append("")

    out.append("## 글자 수 점검 (모바일 한 화면 기준, 공백 포함)")
    out.append("")
    if not lens:
        out.append("'큰 제목:', '보조 문구:', '본문:'으로 시작하는 줄이 없어 글자 수는 점검하지 않았습니다. 섹션마다 이 세 줄로 쓰면 점검합니다.")
    else:
        out.append("| 줄 | 칸 | 글자 수 | 기준 | 판정 | 내용 |")
        out.append("|---|---|---|---|---|---|")
        for r in lens:
            judge = f"{r['n'] - r['limit']}자 넘음" if r["over"] else "기준 안"
            out.append(f"| {r['no']} | {r['kind']} | {r['n']}자 | {r['limit']}자 | {judge} | {cell(r['body'], 30)} |")
    out.append("")
    print("\n".join(out))


if __name__ == "__main__":
    main()
