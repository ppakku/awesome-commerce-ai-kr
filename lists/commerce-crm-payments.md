# B. 쇼핑몰, CRM, 결제: 글로벌은 공식 원격, 한국 쇼핑몰은 공식 0개

[처음으로](../README.md) | [표시 읽는 법](../docs/legend.md) | 기준일 2026-12-25


Shopify, Stripe, PayPal, Square, Klaviyo, HubSpot, Salesforce, Intercom, Wix, Braze, Mailchimp, Gorgias는 2026년 말 기준 모두 공식 MCP가 있고 상당수가 원격(OAuth) 방식이라 비개발자도 붙일 수 있습니다. **Stripe, PayPal, Square, Intercom, HubSpot은 claude.ai 커넥터 디렉터리에 올라 있습니다** ([Claude 도움말](https://support.claude.com/en/articles/11724452-browsing-and-connecting-to-tools-from-the-directory)). 다만 Anthropic은 디렉터리 커넥터라도 개발자가 노출하는 도구를 통제하거나 검증하지 못한다고 명시합니다 ([Claude 마켓 Stripe](https://claude.com/marketplace/connectors/stripe)). 한국은 결제와 메시징 쪽만 공식이 있고(토스페이먼츠, 포트원, 토스쇼핑 문서, 솔라피, 카카오 PlayMCP, 채널톡), 카페24와 고도몰은 운영자용이 아니라 구매 에이전트가 쇼핑몰 화면을 다루게 하는 WebMCP 쪽으로 움직였습니다 ([바이라인네트워크](https://byline.network/2026/10/22_cafe24-2/)).

## B-1. 글로벌 쇼핑몰과 마켓플레이스

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| B1 | Shopify AI Toolkit(Claude 플러그인, Dev MCP 포함) | [열기](https://github.com/Shopify/Shopify-AI-Toolkit) | 공식(Shopify) | 코딩 에이전트에 Shopify 문서, API 스키마, CLI 매장 관리 연결. 개발용 스킬 18개 | 개발자, 테마 디자이너 | MIT | push 2026-12-17 | 별 677개. 문서만~쓰기(CLI 매장 관리), 사용 데이터를 기본으로 Shopify에 전송. 설치 `claude plugin install shopify-ai-toolkit@claude-plugins-official` |
| B2 | Shopify Storefront Catalog(UCP), Customer Accounts, Checkout MCP | [열기](https://shopify.dev/docs/agents) | 공식(Shopify) | 쇼핑 에이전트용 카탈로그 검색, 고객 계정, 결제 | 쇼핑 에이전트 개발자 | 독점 | Spring '26부터 에이전트 프로필 등록만으로 사용 | 읽기(카탈로그)~쓰기(돈, 체크아웃). 운영자용 관리 도구 아님 |
| B3 | shopify-mcp (GeLi2001) | [열기](https://github.com/GeLi2001/shopify-mcp) | 커뮤니티(개인) | Admin API로 상품, 주문, 고객 조회와 수정 | 대표, MD | MIT | push 2026-04-05 | 별 254개. 쓰기(돈), Admin 토큰 직접 입력, 멈춤(약 8개월) |
| B4 | WooCommerce MCP(WordPress mcp-adapter) | [열기](https://github.com/WordPress/mcp-adapter) | 공식(WordPress, WooCommerce) | WooCommerce 10.3 베타, 엔드포인트 /wp-json/woocommerce/mcp | 대표, 개발자 | GPL-2.0 | push 2026-12-24 | 별 1,984개(mcp-adapter). 아직 개발자 미리보기 [2차] |
| B5 | BigCommerce MCP | [열기](https://e-tailize.com/blog/best-ecommerce-mcp-servers/) (문서 MCP docs.bigcommerce.com/_mcp/server) | 공식(BigCommerce) | 문서 MCP, Storefront MCP 얼리 액세스 | 개발자 | 독점 | 2026-05-11 출시설과 문서용만 있다는 설이 충돌 | 문서만. 공식 GitHub 저장소 없음 |
| B6 | Wix MCP | [열기](https://www.wix.com/studio/developers/mcp-server) (레포 https://github.com/wix/wix-mcp) | 공식(Wix) | 사이트에 REST API 실행, 템플릿으로 사이트 생성과 배포 | 대표, 디자이너 | 표기 없음 | push 2026-07-23(gh search 기준 2026-11-12) | 별 16개. 쓰기, URL(mcp.wix.com/mcp). 라이선스가 없어 복사 금지 |
| B7 | Amazon SP-API 개발 MCP | [열기](https://github.com/amzn/selling-partner-api-samples) | 공식(Amazon, 샘플) | SP-API 학습용 예제 MCP | 개발자 | MIT-0 | push 2026-12-24 | 별 233개. "지원 제품이 아닌 교육용 예제" [2차] |
| B8 | Amazon SP-API 커뮤니티 서버 3종(amazon-sp-mcp, amazon_sp_mcp, mcp-amazon-sp-api) | [열기](https://e-tailize.com/blog/best-ecommerce-mcp-servers/) | 커뮤니티 | 도구 14개, 55개 넘는 도구 등 | MD | [미확인] | [미확인] | 별 45개, 31개(e-tailize 기준). 저장소 주소 [미확인] |
| B9 | ebay-mcp | [열기](https://github.com/YosefHayim/ebay-mcp) | 커뮤니티(개인) | 판매자 API(리스팅, 주문, 마케팅) | MD | 표기 없음 | push 2026-12-09 | 별 233개. 쓰기(돈), 라이선스가 없어 복사 금지 |
| B10 | eBay 공식 공개 API MCP | [열기](https://e-tailize.com/blog/best-ecommerce-mcp-servers/) | 공식(eBay) | 공개 API 조회(GET만) | MD | Apache-2.0 | 2026-01 생성 | 읽기. 저장소 주소 [미확인] |
| B11 | Etsy Dev MCP | [열기](https://e-tailize.com/blog/best-ecommerce-mcp-servers/) (서버 주소 mcp.api.etsycloud.com/mcp) | 공식(Etsy) | 문서 도구 5개, API 직접 호출 없음 | 개발자 | 독점 | [미확인] | 문서만 [2차] |
| B12 | ecommerce-mcp-server (HelpCode-ai) | [열기](https://github.com/HelpCode-ai/ecommerce-mcp-server) | 커뮤니티 | Amazon, eBay, WooCommerce, Shopware, Kaufland, OTTO 묶음 | MD | AGPL-3.0 | push 2026-10-08 | 별 0개. 신뢰 근거 약함 |
| B13 | colormeshop-mcp | [열기](https://github.com/pepabo/colormeshop-mcp) | 커뮤니티(GMO Pepabo) | 일본 쇼핑몰 빌더 Color Me Shop 연동 | 일본 진출 대표 | [미확인] | [미확인] | punkpeye 목록 E-Commerce 분류 등재 |
| B14 | ecommerce_mcp | [열기](https://github.com/walaa-horani/ecommerce_mcp) | 커뮤니티(개인) | 이커머스 MCP 예제 | 개발자 | [미확인] | 2026-12-24 검색 기준 | 별 9개 |
| B15 | cn-ecommerce-mcp | [열기](https://github.com/Subwoofer91/cn-ecommerce-mcp) | 커뮤니티(개인) | 타오바오, 징둥, 핀둬둬 | 중국 소싱 MD | [미확인] | 2026-12-24 검색 기준 | 별 4개 |

## B-2. 결제

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| B16 | Stripe MCP | [열기](https://docs.stripe.com/mcp) (레포 https://github.com/stripe/ai) | 공식(Stripe) | 결제, 환불, 결제 링크, 고객 관리 | 대표, 재무 | MIT | push 2026-12-23 | 별 2,163개. 쓰기(돈), 디렉터리, 사람 확인 켜기 권고, 제한 API 키 사용 가능 |
| B17 | PayPal MCP | [열기](https://github.com/paypal/agent-toolkit) | 공식(PayPal) | 인보이스, 주문, 결제, 환불, 분쟁, 구독 도구 30개 넘음 | 대표, 재무 | Apache-2.0 | push 2026-09-01 | 별 206개. 쓰기(돈), 디렉터리, 원격 mcp.paypal.com |
| B18 | Square MCP | [열기](https://github.com/square/square-mcp-server) | 공식(Square) | 거래, 가맹점, 결제 데이터 조회와 관리 | 대표 | Apache-2.0 | push 2026-12-16 | 별 113개. 쓰기(돈), 디렉터리. GA 여부 [미확인], 베타라는 글 있음 |
| B19 | 토스페이먼츠 연동 가이드 MCP | [열기](https://www.tosspayments.com/blog/articles/mcp) | 공식(토스페이먼츠) | 연동 가이드, API 사양, 예제 코드 제공. "결제 연동 최대 3개월에서 10분으로" | 개발자 | [미확인] | 2025-06 출시(PG 업계 최초) | 문서만. npm 이름 @tosspayments/integration-guide-mcp는 개발자 커뮤니티 글에서만 확인 [2차] |
| B20 | 포트원 MCP | [열기](https://github.com/portone-io/mcp-server) | 공식(포트원) | 개발자용 포트원 MCP | 개발자 | Apache-2.0 | push 2026-12-08 | 별 30개. 문서만~읽기(결제 조회 도구 여부 [미확인]) |
| B21 | 부트페이 MCP | [열기](https://socket.dev/npm/package/@bootpay/mcp) | 공식 추정 | npm @bootpay/mcp | 개발자 | [미확인] | [미확인] | [미확인]: socket.dev 검색에만 보임 |
| B22 | 토스쇼핑 API 문서 MCP | [열기](https://shopping-docs.toss.im/dev/api-1/mcp) | 공식(토스쇼핑) | API 문서 검색만 | 개발자 | 독점 | [미확인] | 문서만 |

## B-3. 이메일, 문자, CRM 마케팅

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| B23 | Klaviyo MCP | [열기](https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server) | 공식(Klaviyo) | 캠페인, 프로필, 세그먼트 조회와 관리(제3자 글 기준 도구 300개 넘음) | CRM 마케터 | 독점 | 운영 중(로컬 PyPI 판은 베타) | 쓰기(발송), URL, Owner/Admin/Manager 권한 필요. 읽기 전용 모드 쿼리 파라미터 제공, 쓰기 도구가 기본으로 켜져 있음 |
| B24 | Mailchimp MCP | [열기](https://mailchimp.com/integrations/mailchimp-mcp/) | 공식(Mailchimp) | MCP 지원 AI 도구를 Mailchimp 계정에 연결 | CRM 마케터 | 독점 | 운영 중 | 쓰기(발송), 요금제마다 기능 다름 |
| B25 | mailchimp-mcp-server (커뮤니티) | [열기](https://github.com/damientilman/mailchimp-mcp-server) | 커뮤니티(개인) | Mailchimp 연동 | CRM 마케터 | [미확인] | [미확인] | punkpeye 목록 등재, 수치 [미확인] |
| B26 | Braze MCP | [열기](https://www.braze.com/resources/articles/braze-mcp-server) | 공식(Braze) | Braze 데이터 조회와 인사이트 | CRM 마케터 | 독점 | 2025-08 소개, 원격판 운영 | 읽기 중심, 베타 약관 적용. PyPI braze-mcp-server |
| B27 | HubSpot MCP | [열기](https://github.com/HubSpot/hubspot-mcp-plugins) (원격 mcp.hubspot.com) | 공식(HubSpot) | CRM 조회와 변경, 쓰기는 승인 대기 | 대표, 마케터 | Apache-2.0 | 원격 2026-04 GA, 레포 push 2026-11-13 | 레포 별 5개. 쓰기, 디렉터리 파트너, OAuth 2.1 |
| B28 | hubspot-mcp (shinzo-labs) | [열기](https://github.com/shinzo-labs/hubspot-mcp) | 커뮤니티 | HubSpot API | 마케터 | MIT | push 2026-08-28 | 별 35개 |
| B29 | Salesforce Hosted MCP Servers | [열기](https://developer.salesforce.com/blogs/2026/04/salesforce-hosted-mcp-servers-are-now-generally-available) (레포 https://github.com/forcedotcom/mcp-hosted) | 공식(Salesforce) | Salesforce 데이터와 작업 | 대표, 영업 | 독점 | 2026-04-29 GA | 쓰기, Enterprise Edition 이상, 관리자가 켜야 함, Flex Credits 과금 가능 [2차] |
| B30 | Customer.io 커뮤니티 서버(JiayuuWang/customerio-mcp, omaihq/customerio-mcp-server) | [열기](https://github.com/JiayuuWang/customerio-mcp) | 커뮤니티 | Customer.io 연동 | CRM 마케터 | MIT(JiayuuWang) | [미확인] | 별 0개. 공식 서버 [미확인] |
| B31 | Omnisend 커뮤니티 서버(plutzilla/omnisend-mcp 외 1개) | [열기](https://github.com/plutzilla/omnisend-mcp) | 커뮤니티 | Omnisend 연동 | CRM 마케터 | Apache-2.0 | push 2026-03-08 | 별 1개(다른 하나 KhBayazidAhmed/omnisend-mcp-server는 MIT, 별 0개, 2026-11). 멈춤 |
| B32 | 솔라피 SOLAPI MCP와 CRM MCP | [열기](https://solapi.com/developers/sdk/mcp) (레포 https://github.com/solapi/solapi-mcp-server) | 공식(솔라피) | 문자, 알림톡 서비스 문서 검색과 연동. CRM 전용 서버 도구 39개, Zapier 호스팅판 있음 | CRM 마케터, 대표 | [미확인] | 레포 push 2026-05-07 | 레포 별 0개. 쓰기(발송, 비용 발생). 알림톡 발송 도구 포함 여부 [미확인]. Zapier 경유면 OAuth만으로 연결 |
| B33 | 카카오 PlayMCP | [열기](https://claude.com/connectors/playmcp) | 공식(카카오) | 게이트웨이 하나로 카카오톡 나와의 채팅, 톡캘린더, 카카오맵, 선물하기 등 | 대표, 마케터(개인 업무) | 독점 | 베타 운영 중 | 읽기~쓰기(개인 계정). 고객 대상 알림톡 발송 도구 아님. URL(playmcp.kakao.com/mcp) |
| B34 | 너드보드 CRM 원격 MCP 설치기 | [열기](https://github.com/nerdlab-dev/crm) | 업체(너드랩) | 카페24 카카오 브랜드메시지, 쿠폰, UTM 캠페인 세팅 | CRM 마케터 | MIT | push 2026-09-08 | 별 14개. 쓰기(발송, 쿠폰), 업체 제품 설치기 |
| B35 | kakaotalk-mcp (kronenz) | [열기](https://github.com/kronenz/kakaotalk-mcp) | 커뮤니티(개인) | 카카오톡 채팅 비공식 연동 | 개인 | [미확인] | push 2026-06-05 | 별 14개. 비공식, 메시지를 보낼 수 있으면 고위험 |
| B36 | kakao-mcp (Jaeha0526) | [열기](https://github.com/Jaeha0526/kakao-mcp) | 커뮤니티(개인) | 카카오톡 비공식 연동 | 개인 | [미확인] | [미확인] | 별 4개. 비공식 |
| B37 | kakaotalk-mcp-win32message | [열기](https://github.com/Kwon-Sungeon/kakaotalk-mcp-win32message) | 커뮤니티(개인) | Windows 카카오톡 창 메시지 조작 | 개인 | [미확인] | [미확인] | 별 3개. 비공식 |
| B38 | local-kakao-mcp | [열기](https://github.com/biinggala/local-kakao-mcp) | 커뮤니티(개인) | 로컬 카카오톡 조회 | 개인 | [미확인] | [미확인] | 별 2개. 기본 읽기 전용 |

## B-4. 고객 상담, 리뷰, 구독, ERP

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| B39 | Intercom MCP | [열기](https://github.com/intercom/intercom-mcp-server) (원격 mcp.intercom.com) | 공식(Intercom) | 대화, 티켓 조회와 처리 | CS 담당, 대표 | [미확인] | 문서 레포 push 2025-09-22 | 문서 레포 별 8개. 쓰기, 디렉터리, US 워크스페이스 한정 기록 [2차] |
| B40 | intercom-mcp (kaosensei) | [열기](https://github.com/kaosensei/intercom-mcp) | 커뮤니티 | 헬프센터 글 읽기 | CS 담당 | MIT | [미확인] | 별 8개. 읽기 |
| B41 | Gorgias MCP | [열기](https://github.com/gorgias/mcp-cookbook) (원격 mcp.gorgias.com/mcp) | 공식(Gorgias) | 헬프데스크와 AI Agent 자동화 | Shopify 쇼핑몰 CS팀 | MIT(쿡북) | 2026-05-27 오픈 베타, 쿡북 push 2026-11-28 | 쿡북 별 3개. 쓰기(티켓), URL |
| B42 | Zendesk Bridge | [열기](https://www.sarasanalytics.com/blog/zendesk-mcp-gorgias-mcp) | 공식(Zendesk) | Zendesk 공식 MCP 서버 | CS 담당 | 독점 | 2026-11-10 얼리 액세스 [2차] | 쓰기 추정 [미확인] |
| B43 | zendesk-mcp-server (reminia) | [열기](https://github.com/reminia/zendesk-mcp-server) | 커뮤니티 | Zendesk 티켓 연동 | CS 담당 | Apache-2.0 | push 2026-11-06 | 별 126개 |
| B44 | zendesk-mcp-server (fruggr) | [열기](https://github.com/fruggr/zendesk-mcp-server) | 커뮤니티 | 헬프센터 글 작성과 번역 | CS 담당 | MIT | push 2026-12-22 | 별 17개. 쓰기 |
| B45 | 채널톡 팀 ALF MCP 호스트와 설치용 MCP | [열기](https://ditoday.com/channel-talk-launches-mcp-host-feature/) | 공식(채널코퍼레이션) | ALF가 노션, 리니어에 연결, 바이브 코딩용 MCP로 채널톡 설치와 회원 연동 | CS 담당, 개발자 | 독점 | 기사 기준 운영 | 공식 MCP 서버 주소 [미확인] |
| B46 | yotpo-mcp | [열기](https://github.com/YotpoLtd/yotpo-mcp) | 공식 조직 계정(Yotpo) | 설명 없음 | 마케터 | [미확인] | 2026-05-24 | 별 0개. 공개 제품인지 [미확인] |
| B47 | recharge-mcp-node | [열기](https://github.com/ChemicalLuck/recharge-mcp-node) | 커뮤니티 | Claude Desktop용 Recharge 구독 API 도구 | 대표, CRM 마케터 | [미확인] | 2026-12-11 | 별 0개 |
| B48 | netsuite-mcp-server | [열기](https://github.com/dsvantien/netsuite-mcp-server) | 커뮤니티 | NetSuite ERP 연동 | 대표, 재무 | [미확인] | 2026-12-05 | 별 21개. Oracle 공식 MCP는 [미확인] |

## B-5. 한국 쇼핑몰과 마켓

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| B49 | 카페24 WebMCP(쇼핑몰 화면 쪽) | [열기](https://byline.network/2026/10/22_cafe24-2/) | 공식(카페24) | 구매 AI 에이전트가 상품 검색, 옵션, 장바구니, 결제, 주문 내역까지 다루는 기능 11개를 전 매장에 적용 | 대표, MD | 독점 | 2026-10-22 전 매장 적용 | 운영자용 MCP 아님. 판매자 개발 불필요 |
| B50 | 카페24 ChatGPT 앱 | [열기](https://byline.network/2026/02/23_1299773/) | 공식(카페24) | Apps in ChatGPT 전용 앱 | 대표 | 독점 | 2026-02 출시 | ChatGPT 전용 |
| B51 | cafe24-smart-design(Claude Code 스킬) | [열기](https://github.com/kimyoungwopo/cafe24-smart-design) | 커뮤니티(개인) | 카페24 스마트디자인 모듈, 변수, 수식어 참조 | 쇼핑몰 디자이너, 퍼블리셔 | MIT | push 2026-12-24 | 별 25개. 문서만. 한국 커머스 후보 중 가장 활발 |
| B52 | mcp-naver-commerce (baekho-lim) | [열기](https://github.com/baekho-lim/mcp-naver-commerce) | 커뮤니티(개인) | 네이버 커머스API 토론, 위키, 릴리스 노트 검색 | 개발자 | MIT | push 2026-01-27 | 별 0개. 문서만, 멈춤 |
| B53 | smartstore-mcp | [열기](https://github.com/Hayeon27/smartstore-mcp) | 커뮤니티(개인) | 스마트스토어 연동 | MD | MIT | push 2026-12-07 | 별 1개. 개인 프로젝트 |
| B54 | AtelierPopo | [열기](https://github.com/jskjw157/AtelierPopo) | 커뮤니티(개인) | 스마트스토어 MCP 도구와 네이버 검색광고 보안 게이트웨이(HMAC, 허용 목록, 이중 확인, 중복 실행 방지 원장) | MD, 마케터 | Apache-2.0 | push 2026-11-22 | 별 0개. 안전 장치 설계는 참고할 만함 |
| B55 | coupang-mcp (uju777) | [열기](https://github.com/uju777/coupang-mcp) | 커뮤니티(개인) | 쿠팡 상품 검색, 최저가 비교(가격은 다나와 기준), 로켓배송 표시, API 키 불필요 | MD | MIT | push 2026-04-13 | 별 19개. 읽기, 약관 주의(화면 수집 추정), 멈춤. 판매자 Wing API 아님 |
| B56 | coupang-mcp (burlesquer) | [열기](https://github.com/burlesquer/coupang-mcp) | 커뮤니티(개인) | 쿠팡 쇼핑 검색 | MD | [미확인] | [미확인] | 별 3개. 약관 주의 |
| B57 | coupang-korea-mcp | [열기](https://github.com/studio001inc/coupang-korea-mcp) | 커뮤니티 | 쿠팡 오가닉 순위 | MD, 마케터 | MIT | 2026-12-15 | 별 0개. 약관 주의 |
| B58 | coupang-mcp-server (rainbow85213) | [열기](https://github.com/rainbow85213/coupang-mcp-server) | 커뮤니티(개인) | 쿠팡 검색 | MD | [미확인] | [미확인] | 별 1개 |
| B59 | mcp-coupang-server | [열기](https://pypi.org/project/mcp-coupang-server/) | 커뮤니티 | 쿠팡 파트너스 API 기반 상품 검색 | 마케터(제휴) | [미확인] | [미확인] | 공식 API 기반이라 화면 수집보다 안전 |
| B60 | cosa-imweb-mcp | [열기](https://github.com/essentiallee/cosa-imweb-mcp) | 커뮤니티(개인) | 아임웹 연동(설명 없음) | 대표 | [미확인] | 2026-10-02 | 별 0개. 아임웹 공식 없음 |
| B61 | 고도몰 WebMCP, GEO 준비 안내 | [열기](https://www.godo.co.kr/main/blog/32/ai-shopping-webmcp-geo-guide-5570) | 공식(NHN커머스) | 쇼핑몰 화면을 AI 에이전트가 장바구니, 주문서까지 다루도록 준비 | 대표 | 독점 | 블로그 기준 | 운영자용 MCP 아님 |

이 밖에 haung921209/nhn-cloud-mcp(별 0개, 2026-01-08, 설명 없음, 알림 서비스 포함 여부 미확인)가 있으나 내용이 없어 본 목록에서는 뺐고 "싣지 말아야 할 것"에도 넣지 않았습니다. 무신사, 롯데온이 MCP 서버를 만들고 있다는 기사가 있으나 세부는 [미확인]입니다 ([바이라인네트워크](https://byline.network/2026/05/28_129874/)). 사방넷, NHN Cloud 알림, 알리고, 쿠팡 Wing API MCP는 찾지 못했습니다.

