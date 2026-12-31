# 커머스 AI 도구 모음

**광고 보고서를 올리면, 어디서 광고비가 새는지 Claude가 찾아 줍니다.**

쇼핑몰 실무자를 위한 무료 Claude 스킬 6개와, 직군별로 고른 AI 도구 302개를 모았습니다. 개발 지식이 없어도 쓸 수 있습니다.

**[광고 분석 스킬 내려받기(ZIP)](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-ad-report.zip)** | [5분 따라하기](docs/quickstart.md) | [도구 302개 보기](#직군별로-바로-시작하기)

[![가상 쇼핑몰의 네이버 광고 분석 결과. ROAS가 모든 전환 기준 681.9%, 구매만 보면 306.7%, 브랜드 광고를 빼면 240.6%로 손익분기 285.7% 아래. 손익분기 아래인 4개 그룹이 광고비의 57.0%를 씀](docs/images/ad-report-result.png)](cases/korea-ad-report-three-channels.md)

네이버 기본 보고서의 전환매출에는 장바구니 담기 금액도 섞여 있습니다. 구매만 놓고 다시 보면 결론이 달라질 수 있습니다. [이 결과가 나온 과정 보기](cases/korea-ad-report-three-channels.md)

## 내 보고서로 해 보기

1. [광고 분석 스킬 ZIP](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-ad-report.zip)을 받아 압축을 풀지 않고 claude.ai에 올립니다. 누를 메뉴는 [5분 따라하기](docs/quickstart.md)에 있습니다.
2. 광고 관리 화면에서 내려받은 보고서를 대화창에 올립니다. 네이버는 전환 유형을 "구매 완료"로 거른 파일이 좋습니다.
3. 이렇게 물어봅니다.

```
네이버 검색광고 보고서야. 마진율은 35%, 브랜드 이름은 온새야. 어디서 광고비가 새는지 봐줘.
```

마진율과 브랜드 이름은 내 쇼핑몰에 맞게 바꾸세요. 보고서가 없으면 [예시 파일](https://github.com/ppakku/awesome-commerce-ai-kr/releases/latest/download/korea-commerce-examples.zip)로 먼저 해 볼 수 있습니다.

## 무료 스킬 6개

바로 써 보려면 [5분 따라하기](docs/quickstart.md)를 보세요. claude.ai에는 ZIP 하나를 올리고, Claude Code에는 명령 두 줄로 6개를 한 번에 설치합니다.

| 스킬 | 하는 일 | 상태 |
|---|---|---|
| [한국 광고 보고서 분석](skills/korea-ad-report/) | 네이버 검색광고, 네이버 GFA, 쿠팡 광고, 카카오모먼트, Meta에서 내려받은 보고서로 줄일 곳, 늘릴 곳, 손익분기 ROAS를 정리 | 공개, 사례: [키워드 보고서](cases/korea-ad-report-naver.md), [세 매체 함께 보기](cases/korea-ad-report-three-channels.md) |
| [네이버 블로그 SEO](skills/naver-blog-seo/) | 네이버 검색에 맞춘 블로그 기획과 제목 후보, 초안 점검(키워드 반복, 긴 문단, 협찬 표기) | 공개, [사례](cases/naver-blog-seo-sample.md) |
| [한국형 상세페이지 카피](skills/korea-detail-page/) | 상세페이지 섹션 구성, 섹션별 카피, 글꼴 지정표, 표시광고법과 식품, 화장품 광고 금지 표현 점검 | 공개, [사례](cases/korea-detail-page-sample.md) |
| [쇼핑몰 주문, 상품, 문의 점검](skills/korea-store-ops/) | 카페24, 스마트스토어에서 내려받은 파일로 발송 지연, 품절, 답변 안 된 문의를 정리(개인정보는 결과에서 뺌) | 공개, [사례](cases/korea-store-ops-sample.md) |
| [알림톡 발송 전 점검](skills/kakao-alimtalk-check/) | 받는 사람 목록과 승인 템플릿을 점검해 대행사 업로드 파일을 만듦. 직접 보내지 않음 | 공개, [사례](cases/kakao-alimtalk-check-sample.md) |
| [한국 리뷰 분석](skills/korea-review-insight/) | 내려받은 리뷰 파일로 불만 주제, 옵션별 문제, 상세페이지 문구 후보를 정리 | 공개, 사례: [리뷰 95건](cases/korea-review-insight-sample.md), [평점 높은 쇼핑몰](cases/korea-review-insight-high-rating.md) |

모두 판매자가 직접 내려받은 파일이나 직접 쓴 글만 읽는 읽기 전용 스킬입니다. 쇼핑몰이나 광고 계정에 접속하지 않고, 플랫폼 화면을 자동으로 긁어 오지 않습니다.

## 직군별로 바로 시작하기

쇼핑몰의 마케터, CRM 마케터, 콘텐츠 담당, 대표, MD, 디자이너, CS 담당, 운영 담당, 해외 판매 담당까지 아홉 직군이 Claude 같은 AI에 붙여 바로 쓸 수 있는 **스킬, 플러그인, MCP 서버 302개**를 직군별로 골라 정리했습니다.

다른 모음과 다른 점은 세 가지입니다.

- **직군별로 묶었습니다.** 개발자용 분류가 아니라 "마케터가 오늘 쓸 것", "MD가 가격 볼 때 쓸 것"으로 찾습니다.
- **위험을 항목마다 적었습니다.** 읽기만 하는지, 광고비나 결제를 바꿀 수 있는지, 고객에게 메시지가 나갈 수 있는지 표시했습니다.
- **연결 난이도를 적었습니다.** 클릭 한 번(커넥터 목록), 주소 붙여 넣기, 개발 환경 필요 중 어디에 해당하는지 표시했습니다.

기준일: 2026-12-25. 별 수와 최근 업데이트는 이 날짜에 GitHub에서 조회한 값입니다.

| 직군 | 이런 일에 | 바로가기 |
|---|---|---|
| 마케터 | 광고 성과 조회, 광고 카피, SEO, 배너 | [마케터에게 권하는 8개](roles/marketer.md) |
| 대표 | 매출과 결제, 시장 규모, 경쟁사, 공시 | [대표에게 권하는 8개](roles/ceo.md) |
| MD | 경쟁 가격, 상품컷, 엑셀 분석, 기획 자료 | [MD에게 권하는 8개](roles/md.md) |
| 디자이너 | 상세페이지, 배너, 상품 이미지, 브랜드 가이드 | [디자이너에게 권하는 8개](roles/designer.md) |
| CRM 마케터 | 알림톡, 문자, 이메일, 고객 분류 | [CRM 마케터에게 권하는 8개](roles/crm.md) |
| 콘텐츠와 SNS 담당 | 인스타, 블로그, 숏폼, 인플루언서 | [콘텐츠와 SNS 담당에게 권하는 8개](roles/content.md) |
| CS 담당 | 문의 답변, 리뷰 응대, 반품과 교환 | [CS 담당에게 권하는 8개](roles/cs.md) |
| 운영 담당 | 재고, 출고, 주문 정리, 정산 대사 | [운영 담당에게 권하는 8개](roles/ops.md) |
| 해외 판매 담당 | 아마존, Shopify, 번역, 해외 상품컷 | [해외 판매 담당에게 권하는 8개](roles/global.md) |

목록의 도구를 연결하는 방법은 [설치 안내](docs/install.md)에 있습니다. 직군 페이지마다 그대로 복사해 쓰는 "이렇게 물어보세요" 예시가 있습니다.

## 전체 목록

| 묶음 | 항목 수 | 그중 공식(업체가 직접 만든 것) |
|---|---|---|
| [광고와 분석](lists/ads-analytics.md): Meta, Google Ads, GA4, TikTok, 네이버 검색광고 | 44개 | 17개 |
| [쇼핑몰, CRM, 결제](lists/commerce-crm-payments.md): Shopify, Klaviyo, HubSpot, Stripe, 카페24, 토스페이먼츠 | 61개 | 28개 |
| [디자인과 제작물](lists/design-creative.md): Figma, Canva, Adobe, Photoroom, 미리캔버스, 영상 | 41개 | 30개 |
| [글쓰기, 윤문, SEO, 번역, SNS](lists/writing-seo.md): 마케팅 스킬, 한국어와 영어 윤문, SEO | 56개 | 13개 |
| [조사, 데이터, MD 업무](lists/research-data-md.md): 웹 수집, 트렌드, 시트, 다나와, KOSIS | 58개 | 25개 |
| [이미 있는 모음과 디렉터리](lists/directories.md): 더 찾아볼 곳 | 38개 | 9개 |

표의 표시(읽기, 쓰기(돈), 디렉터리, 로컬 등)는 [표시 읽는 법](docs/legend.md)에 있습니다. 오래 멈췄거나 보관된 레포, 약관 위험이 있는 도구 28개는 [싣지 않은 것](docs/not-included.md)에 따로 모았습니다.

## 쓰기 전에 꼭 알아 둘 것

- **광고비와 결제를 바꾸는 도구가 있습니다.** Meta, TikTok, Amazon 광고 공식 MCP와 Stripe, Klaviyo 등은 실제로 돈이나 고객 메시지를 움직일 수 있습니다. 처음에는 읽기 전용 모드나 Claude의 도구별 "항상 묻기" 설정으로 시작하세요.
- **커뮤니티 도구는 검증 후 쓰세요.** 2026-02 Snyk 조사에서 공개 스킬 3,984개 중 76개에 악성 코드가 확인됐습니다. 이 모음이 항목을 고르는 기준은 [검증 기준](docs/vetting.md)에 있습니다.
- **네이버 검색 API는 AI 입력이 금지됐습니다.** 2026-09-07 시행 특약 기준입니다. 자세한 내용은 [검증 기준](docs/vetting.md)에 적었습니다.

## 써 본 기록

직접 만든 스킬과 목록에 있는 도구 몇 개를 가상의 상품과 데이터로 직접 돌려 보고 입력과 결과를 그대로 남겼습니다. [사례 모음](cases/README.md)에서 볼 수 있습니다.

## 앞으로 직접 만들 것

처음 계획한 빈자리 6개(네이버 블로그 SEO, 한국형 상세페이지, 카페24와 스마트스토어 운영, 네이버 GFA, 알림톡, 한국 리뷰 분석)는 모두 [무료 스킬](#무료-스킬-6개)로 채웠습니다. 다음 후보는 아래와 같습니다.

| 다음 후보 | 이유 |
|---|---|
| 카페24, 스마트스토어 API로 읽는 MCP | 지금 스킬은 내려받은 파일만 읽습니다. 실시간 조회는 판매자 인증과 앱 심사가 필요해 다음 단계로 둡니다 |
| 실제 판매자 파일로 열 이름 확인 | 주문, 리뷰 파일의 열 이름은 공식 문서를 열지 못해 추정이 섞여 있습니다. 실제 파일로 시험해 고칩니다 |

## 함께 만들기

빠진 도구, 틀린 정보, 멈춘 레포를 알려 주세요. 방법은 [기여 안내](CONTRIBUTING.md)에 있습니다.

## 만든 사람

박민성([@ppakku](https://github.com/ppakku)). AI 마케팅 플랫폼 기업 데이터라이즈에서 일합니다. 이 모음은 개인 프로젝트이며 회사의 공식 입장이 아닙니다.

## 라이선스

목록 문서는 [CC BY 4.0](LICENSE)입니다. 출처를 밝히면 자유롭게 옮겨 쓸 수 있습니다. 목록에 실린 각 도구의 라이선스는 그 도구를 따릅니다. 이 레포는 링크만 걸고 다른 레포의 내용을 복사하지 않습니다.
