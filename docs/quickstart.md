# 5분 따라하기: 직접 만든 스킬 써 보기

[처음으로](../README.md) | [다른 도구 연결 방법](install.md)

이 레포에서 만든 스킬 6개를 내 Claude에 올리고, 들어 있는 예시 파일로 첫 결과를 받아 보는 안내입니다. 개발 지식이 없어도 됩니다. 메뉴 이름은 2026-12 기준입니다.

| 쓰는 곳 | 방법 | 걸리는 시간 |
|---|---|---|
| claude.ai 웹, Claude 데스크톱 앱 | [A. ZIP 파일 올리기](#a-claudeai에서-쓰기) | 약 5분 |
| Claude Code | [B. 명령 두 줄](#b-claude-code에서-쓰기) | 약 1분 |

## A. claude.ai에서 쓰기

### 1단계: 코드 실행 켜기

스킬은 안에 든 계산 스크립트를 돌리기 때문에 이 기능이 켜져 있어야 합니다.

1. claude.ai 왼쪽 아래 내 이름을 누르고 **설정(Settings)** 으로 갑니다.
2. **기능(Capabilities)** 에서 **코드 실행과 파일 만들기(Code execution and file creation)** 를 켭니다. 화면에 따라 **파일 만들고 고치기(Create and edit files)** 로 보일 수 있습니다.

회사 계정(Team, Enterprise)에서 이 항목이 없거나 회색이면 관리자가 막아 둔 것입니다. 관리자에게 "조직 설정의 Plugins & skills에서 코드 실행과 스킬을 켜 달라"고 요청하세요.

### 2단계: 스킬 ZIP 내려받기

필요한 스킬만 받으면 됩니다. 클릭해서 받는 ZIP은 그대로 올리면 되게 만들어 두었습니다(압축을 풀지 마세요).

| 스킬 | 이럴 때 | 내려받기 |
|---|---|---|
| 광고 보고서 분석 | 네이버, GFA, 쿠팡, 카카오, Meta 광고비가 어디서 새는지 | [korea-ad-report.zip](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-ad-report.zip) |
| 네이버 블로그 SEO | 블로그 글 기획, 제목, 초안 점검 | [naver-blog-seo.zip](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/naver-blog-seo.zip) |
| 한국형 상세페이지 카피 | 상세페이지 구성, 카피, 금지 표현 점검 | [korea-detail-page.zip](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-detail-page.zip) |
| 주문, 상품, 문의 점검 | 발송 지연, 품절, 답변 안 된 문의 찾기 | [korea-store-ops.zip](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-store-ops.zip) |
| 알림톡 발송 전 점검 | 보내기 전 목록과 문구 점검 | [kakao-alimtalk-check.zip](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/kakao-alimtalk-check.zip) |
| 한국 리뷰 분석 | 리뷰에서 불만과 칭찬 묶기 | [korea-review-insight.zip](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-review-insight.zip) |

### 3단계: claude.ai에 올리기

1. 왼쪽 메뉴에서 **플러그인(Plugins)** 을 누릅니다. 메뉴에 **사용자 지정(Customize)** 이 보이면 그것을 눌러도 같은 화면으로 갑니다.
2. 오른쪽 위 **추가(Add)** 를 누르고 **플러그인 업로드(Upload plugin)** 를 고릅니다.
3. 받은 ZIP을 끌어다 놓거나 찾아서 고릅니다. 여러 개를 한 번에 올려도 됩니다.
4. 아래 미리보기에 스킬 이름과 설명이 나오면 **업로드** 를 누릅니다.

2026-12-25에 개인 계정(Ultra)과 회사 계정 두 곳에서 korea-ad-report.zip을 이 순서로 올렸습니다. 개인 계정에서는 4단계까지 해 보고, 스킬이 불려 계산 스크립트를 돌린 답(광고비 2,138,227원, ROAS 149.8%, 손익분기 ROAS 285.7%)이 예시 결과와 같은 것을 확인했습니다. 회사 계정에서는 **조직에 게시** 버튼도 보이는데, 누르지 않으면 나에게만 보입니다.

올린 스킬은 플러그인 화면의 "내 플러그인"에 나타납니다.

### 4단계: 예시 파일로 첫 결과 받기

예시 파일은 따로 받습니다. 2단계에서 받은 스킬 ZIP은 그대로 두세요.

1. **[예시 파일 모음 ZIP](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-commerce-examples.zip)** 을 받아 압축을 풉니다. 스킬마다 폴더가 하나씩 있습니다. 표의 파일 이름을 클릭해 GitHub 화면 오른쪽 위 내려받기 버튼(Download raw file)으로 하나씩 받아도 됩니다.
2. claude.ai에서 새 대화를 열고, 아래 표의 예시 파일을 대화창에 올린 뒤 "이렇게 말하기"를 그대로 붙여 넣습니다.

카페24 상품 예시 파일은 카페24 실제 파일처럼 옛 한글 인코딩(EUC-KR)으로 저장했습니다. GitHub 화면에서는 글자가 깨져 보여도 정상이니 그대로 올리세요.

| 스킬 | 올릴 예시 파일 | 이렇게 말하기 |
|---|---|---|
| 광고 보고서 분석 | [sample-naver-searchad.csv](../skills/korea-ad-report/examples/sample-naver-searchad.csv) | 네이버 검색광고 보고서야. 마진율은 35%, 브랜드 이름은 온새야. 어디서 광고비가 새는지 봐줘. |
| 네이버 블로그 SEO | [sample-draft.txt](../skills/naver-blog-seo/examples/sample-draft.txt) | 이 블로그 초안 점검해줘. 대표 키워드는 원목 수납장, 함께 볼 키워드는 거실 수납장과 수납장 조립이고, 제품을 받고 쓴 체험단 글이야. |
| 한국형 상세페이지 카피 | [sample-input-summer-blanket.md](../skills/korea-detail-page/examples/sample-input-summer-blanket.md) | 이 상품 정보로 상세페이지 카피랑 글꼴 지정표 만들어줘. |
| 주문, 상품, 문의 점검 | [주문](../skills/korea-store-ops/examples/sample-smartstore-orders.csv), [상품](../skills/korea-store-ops/examples/sample-cafe24-products.csv), [문의](../skills/korea-store-ops/examples/sample-inquiries.csv) | 오늘 처리할 주문, 품절과 재고, 답변 안 된 문의 정리해줘. 기준일은 2026-12-24야. |
| 알림톡 발송 전 점검 | [템플릿](../skills/kakao-alimtalk-check/examples/template-shipping.txt), [받는 사람](../skills/kakao-alimtalk-check/examples/recipients.csv), [수신거부](../skills/kakao-alimtalk-check/examples/optout.csv) | 승인받은 배송 안내 템플릿이야. 2026-12-26 오전 10시에 이 목록으로 보내려는데 점검해줘. |
| 한국 리뷰 분석 | [sample-reviews.csv](../skills/korea-review-insight/examples/sample-reviews.csv) | 리뷰 파일이야. 불만 주제랑 옵션별 문제, 상세페이지에 쓸 칭찬 문구 정리해줘. |

예시 파일 모음의 `sample-output.md`는 스킬 안 계산 스크립트가 낸 원래 결과입니다. Claude의 답은 이 숫자를 바탕으로 쉬운 말로 다시 정리하므로 모양은 달라도 **숫자가 같으면** 제대로 된 것입니다. 상세페이지 스킬은 `sample-detail-page.md`(카피와 글꼴 지정표)와 비교하세요. 그다음부터는 내 쇼핑몰에서 내려받은 실제 파일을 올리면 됩니다.

### 스킬이 안 불릴 때

- 말 앞에 스킬 이름을 붙여 보세요. 예: "광고 보고서 분석 스킬로 이 파일 봐줘."
- 스킬 목록에서 그 스킬이 켜져 있는지, 1단계 코드 실행이 켜져 있는지 확인하세요.
- 올리기가 실패하면 ZIP을 다시 받아 압축을 풀지 않은 그대로 올리세요. 압축을 풀었다 다시 묶으면 ZIP 안 폴더 구조가 바뀌어 올라가지 않을 수 있습니다.

## B. Claude Code에서 쓰기

Claude Code 입력창에 아래 두 줄을 차례로 넣습니다. 스킬 6개가 한 번에 설치됩니다.

```
/plugin marketplace add ppakku/awesome-commerce-ai-kr
/plugin install korea-commerce-skills@awesome-commerce-ai-kr
```

첫 줄에서 오류가 나면 주소 전체를 넣어 보세요: `/plugin marketplace add https://github.com/ppakku/awesome-commerce-ai-kr.git`

설치 뒤 `/exit`로 Claude Code를 끄고 다시 켭니다. 그다음 [예시 파일 모음 ZIP](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-commerce-examples.zip)을 받아 압축을 풀고, 스킬 폴더(예: `korea-ad-report`) 안에서 `claude`를 실행해 위 표의 "이렇게 말하기"를 그대로 써 보세요. 업데이트는 `/plugin marketplace update awesome-commerce-ai-kr`로 받습니다.

공식 도움말에 따르면 claude.ai에서 켠 스킬은 같은 계정으로 로그인한 Claude Code(2.1.273 이상)에도 따라옵니다. 둘 다 쓰면 한쪽에만 설치해도 됩니다.

## 안심하고 써도 되는 이유

- 6개 스킬 모두 내가 올린 파일만 읽습니다. 쇼핑몰, 광고 계정, 카카오 계정에 접속하지 않고 무엇도 바꾸지 않습니다.
- 알림톡 스킬도 직접 보내지 않습니다. 보낼 파일만 만들고, 사람이 확인한 뒤 대행사 화면에서 보냅니다.
- 주문, 리뷰 파일 속 이름과 전화번호는 결과에서 빼거나 가립니다.
- 올리기 전에 SKILL.md를 열어 보면 스킬이 무엇을 하는지 모두 적혀 있습니다.

## 다음에 볼 것

- [직군별 추천 도구와 "이렇게 물어보세요"](../README.md#직군별로-바로-시작하기)
- [써 본 기록(사례)](../cases/README.md)

올라가지 않거나 결과가 다르면 [이슈](https://github.com/ppakku/awesome-commerce-ai-kr/issues)로 알려 주세요.
