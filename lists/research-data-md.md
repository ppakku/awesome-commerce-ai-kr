# E. 조사, 데이터, MD 업무: 수집은 공식이 많고, 한국 데이터는 다나와와 KOSIS만 공식

[처음으로](../README.md) | [표시 읽는 법](../docs/legend.md) | 기준일 2026-12-25


웹 수집(Firecrawl, Apify, Bright Data, Playwright), 검색(Exa, Tavily, Perplexity), 경쟁 지표(Similarweb, SparkToro, Helium 10, Jungle Scout), 설문(Typeform), 자동화(Zapier, Make), 데이터(Google MCP Toolbox), 문서와 재무(Anthropic 스킬과 플러그인)까지 공식 서버가 대부분 있습니다. 한국은 **다나와 공식 커넥터**(2026-08-05 출시, 국내 50여 개 쇼핑몰 실시간 가격, 상품 DB 약 14억 개)와 **KOSIS 공식 시범 MCP**(2026-07-08 공지, 국가승인통계 1,360여 종)가 새로 생겼고 ([바이라인네트워크](https://byline.network/?p=9004111222614303), [KOSIS 공지](https://kosis.kr/serviceInfo/noticeDetail.do?boardIdx=2553)), 네이버 데이터랩, DART, 쿠팡은 커뮤니티 서버뿐입니다. 쿠팡, 스마트스토어 리뷰 수집은 공식 API가 없어 모든 경로가 제3자 수집이라 약관 경고가 필요합니다.

## E-1. 웹 수집과 검색

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| E1 | Firecrawl MCP | [열기](https://github.com/firecrawl/firecrawl-mcp-server) | 공식(Firecrawl) | 페이지 긁기, 사이트 크롤링, 검색, 구조화 추출 | 마케터, MD | MIT로 알려짐 [미확인] | npm 3.23.8 | 별 약 7,788개(2026-11 초, Enterprise DNA 집계). 유료(API 키), 대상 사이트 약관과 robots.txt 준수 필요 |
| E2 | Apify MCP(Actors MCP) | [열기](https://mcp.apify.com/) | 공식 서버(Apify), 액터는 대부분 커뮤니티 | Apify Store 액터(아마존 리뷰, 인스타그램, 틱톡, 구글 지도 등)를 AI 도구로 호출 | 마케터, MD, VOC 담당 | [미확인] | 운영 중 | 유료(액터별 과금), 액터 품질 편차 큼(평점 0인 액터 많음). 저장소 주소 [미확인] |
| E3 | Apify 아마존 리뷰 액터(themineworks, ayeeyee, good-apis) | [열기](https://apify.com/themineworks/amazon-reviews) | 커뮤니티(Apify 액터) | 아마존 리뷰 수집(8개 마켓, 1,000건당 3.42달러 등) | MD, VOC 담당 | 독점 | 운영 중 | 약관 주의(아마존 자동 수집). 로그인 없이는 상품당 최근 8~13건만 공개 |
| E4 | Apify 쿠팡 리뷰 액터 | [열기](https://apify.com/piotrv1001/coupang-reviews-scraper) | 커뮤니티(Apify 액터) | 쿠팡 리뷰 수집 | MD, VOC 담당 | 독점 | 운영 중 | 약관 주의(쿠팡 자동 수집), 사이트 구조 바뀌면 깨짐 |
| E5 | Apify 다나와 액터 | [열기](https://apify.com/kdatafactory/danawa-scraper) | 커뮤니티(Apify 액터) | 다나와 가격 수집 | MD | 독점 | 운영 중 | 약관 주의. 다나와 공식 커넥터([E43](../lists/research-data-md.md))가 더 안전 |
| E6 | Apify Meta 광고 라이브러리 액터 | [열기](https://apify.com/igolaizola/facebook-ad-library-scraper/api/mcp) | 커뮤니티(Apify 액터) | 경쟁사 Meta 광고 소재 수집 | 마케터 | 독점 | 운영 중 | 약관 주의, 유료 |
| E7 | Bright Data MCP | [열기](https://github.com/brightdata/brightdata-mcp) | 공식(Bright Data) | 브라우저 자동화, 이커머스, 소셜 등 도구 60여 개(PRO_MODE), 쿠팡 상품, 판매자, 리뷰 전용 페이지 | MD, 마케터 | MIT | [미확인] | 별 약 958개(ecosyste.ms 집계 시점). 무료 월 5,000요청 뒤 유료, 공개 데이터만 접근한다고 주장하나 대상 사이트 약관은 별개 |
| E8 | Playwright MCP | [열기](https://github.com/microsoft/playwright-mcp) | 공식(Microsoft) | 실제 브라우저로 클릭, 입력, 화면 읽기(셀러센터 등 로그인 화면) | 개발자 성향 사용자 | Apache-2.0 | 활발 | 별 약 35.6k개(2026-07-29, Star History). 로컬, 비개발자 난이도 높음 |
| E9 | Browserbase MCP(Stagehand) | [열기](https://github.com/browserbase/mcp-server-browserbase) | 공식 추정 | 클라우드 브라우저로 페이지 조작 | 개발자 | [미확인] | [미확인] | [미확인]: 저장소 직접 확인 못 함 |
| E10 | Exa MCP | [열기](https://github.com/exa-labs/exa-mcp-server) | 공식(Exa) | 의미 기반 웹 검색, 회사와 경쟁사 조사 | 마케터, 대표 | [미확인] | 운영 중 | 유료, URL(mcp.exa.ai/mcp) |
| E11 | Tavily MCP | [열기](https://mcp.tavily.com/mcp/) | 공식(Tavily) | search, extract, map, crawl 도구 4개 | 마케터, 대표 | [미확인] | 운영 중 | 유료, URL 또는 로컬(npx). 저장소 주소 [미확인] |
| E12 | Perplexity MCP | [열기](https://github.com/perplexityai/modelcontextprotocol) | 공식(Perplexity) | 출처 있는 답 검색(시장 동향 요약) | 마케터, 대표 | [미확인] | 운영 중 | 유료, URL(api.perplexity.ai/mcp) 또는 로컬 |
| E13 | Jina MCP | (주소 확인 못 함) | [미확인] | [미확인] | 마케터 | [미확인] | [미확인] | [미확인]: 검색하지 못함 |

## E-2. 트렌드, 소셜 청취, 경쟁 조사, 설문

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| E14 | google-trends-mcp (purahmanian) | [열기](https://socket.dev/npm/package/google-trends-mcp) | 커뮤니티 | Google Trends 조회, 키 불필요 | 마케터, MD | MIT | [미확인] | 약관 주의(비공식 엔드포인트, 차단과 중단 위험). Google 공식 Trends MCP 없음 |
| E15 | google-trends-mcp (HasData) | [열기](https://enterprisedna.co/directories/mcp/hasdata-google-trends-mcp) | 커뮤니티(업체) | Google Trends 조회 | 마케터, MD | MIT | 2026-09-14 [미확인] | 별 약 5개 |
| E16 | google-trends-mcp(PyPI, pytrends 기반) | [열기](https://pypi.org/project/google-trends-mcp/) | 커뮤니티 | Google Trends 조회 | 마케터 | [미확인] | [미확인] | 약관 주의(비공식 라이브러리) |
| E17 | reddit-mcp-server (jordanburke) | [열기](https://github.com/jordanburke/reddit-mcp-server) | 커뮤니티 | Reddit 읽기와 쓰기, 안전 모드 | 마케터 | MIT | [미확인] | 쓰기(게시), Reddit API 약관 준수 필요 |
| E18 | mcp-reddit (adhikasp) | [열기](https://docsearch.algolia.com/mcp/docs/repo/adhikasp/mcp-reddit) | 커뮤니티 | Reddit 조회 | 마케터 | [미확인] | [미확인] | 로컬(uvx) |
| E19 | transcriptor-mcp | [열기](https://glama.ai/mcp/servers/samson-art/transcriptor-mcp) | 커뮤니티 | YouTube, Instagram, TikTok, Reddit 자막(yt-dlp 기반) | 마케터 | [미확인] | [미확인] | 약관 주의(yt-dlp 방식) |
| E20 | mcp-youtube (kirbah) | [열기](https://glama.ai/mcp/best/youtube) | 커뮤니티 | 키 없이 YouTube 자막 | 마케터 | [미확인] | [미확인] | 약관 주의 |
| E21 | Meta 광고 라이브러리 키 없는 서버 | [열기](https://glama.ai/mcp/servers/rei3cs2fjx) | 커뮤니티 | 경쟁사 Meta 광고 조회 | 마케터 | [미확인] | [미확인] | 읽기 |
| E22 | meta-ad-library-mcp (konstantin-tradient) | [열기](https://glama.ai/mcp/servers/konstantin-tradient/meta-ad-library-mcp/schema) | 커뮤니티 | Playwright로 공개 화면 조작, EU 도달 데이터 | 마케터 | [미확인] | [미확인] | 로컬(Chrome 필요), 데이터센터 IP 차단 가능, 약관 주의 |
| E23 | Similarweb MCP | [열기](https://developers.similarweb.com/docs/similarweb-mcp) | 공식(Similarweb) | 경쟁사 트래픽 등 엔드포인트 75개 넘음 | 대표, 마케터 | 독점 | 2025-09 출시 | 유료(API 포함 요금제, 데이터 크레딧), 디렉터리 등재 |
| E24 | SparkToro MCP | [열기](https://sparktoro.com/blog/sparktoros-mcp-server-is-now-live-connect-audience-research-directly-to-your-favorite-ai-tool/) | 공식(SparkToro) | 타깃 고객이 보는 매체, 계정, 검색어 조사 | 마케터 | 독점 | 운영 중 | 유료, URL 하나로 연결 |
| E25 | Typeform MCP | [열기](https://www.typeform.com/developers/mcp/) | 공식(Typeform) | 폼 생성, 응답 분석 | 마케터, MD | 독점 | 운영 중 | 쓰기(폼), 모든 요금제, OAuth, EU 계정은 별도 주소. "Typeform은 MCP 없음"이라는 Improvado 글은 공식 자료와 충돌 |

## E-3. 문서, 스프레드시트, 데이터, 자동화

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| E26 | xlsx 스킬 | [열기](https://github.com/anthropics/skills/tree/main/skills/xlsx) | 공식(Anthropic) | 수식, 서식 있는 엑셀 만들기와 분석 | MD, 대표, 마케터 | source-available로 정리됨 | 레포 push 2026-12-22 | 무료, Claude 앱 기본 탑재. 포크 중 갱신 중단 스냅샷 있음 |
| E27 | docx 스킬 | [열기](https://github.com/anthropics/skills/tree/main/skills/docx) | 공식(Anthropic) | Word 문서 만들기와 편집 | 전 직군 | source-available로 정리됨 | 레포 push 2026-12-22 | 무료 |
| E28 | pdf 스킬 | [열기](https://github.com/anthropics/skills/tree/main/skills/pdf) | 공식(Anthropic) | PDF 읽기, 만들기, 양식 | 전 직군 | source-available로 정리됨 | 레포 push 2026-12-22 | 무료 |
| E29 | knowledge-work-plugins/data | [열기](https://github.com/anthropics/knowledge-work-plugins) | 공식(Anthropic) | SQL 쿼리, 통계, 대시보드(/data:write-query) | MD, 대표 | Apache-2.0 | 레포 push 2026-12-18 | 무료, 설치 `claude plugin marketplace add anthropics/knowledge-work-plugins` |
| E30 | knowledge-work-plugins/small-business | [열기](https://github.com/anthropics/knowledge-work-plugins) | 공식(Anthropic) | 소규모 사업자용 플러그인 | 대표 | Apache-2.0 | 레포 push 2026-12-18 | 폴더 존재 확인, 세부 내용 [미확인] |
| E31 | knowledge-work-plugins/sales | [열기](https://github.com/anthropics/knowledge-work-plugins) | 공식(Anthropic) | 영업용 플러그인 | 대표, B2B 담당 | Apache-2.0 | 레포 push 2026-12-18 | 무료 |
| E32 | Google MCP Toolbox for Databases | [열기](https://github.com/googleapis/mcp-toolbox) | 공식(Google) | BigQuery(SQL, 스키마 탐색, 시계열 예측), Snowflake, ClickHouse 등 | 데이터 담당, MD(수요 예측) | [미확인] | 운영 중 | 로컬(직접 배포), 개발자용 |
| E33 | Google Workspace 커넥터(Sheets, Drive, Gmail, Calendar, Docs, Slides) | [열기](https://support.claude.com/en/articles/11724452-browsing-and-connecting-to-tools-from-the-directory) | 공식(Google API 기반 Claude 커넥터) | 시트, 문서, 메일, 일정 읽기와 쓰기 | 전 직군 | 독점 | 운영 중 | 디렉터리. 공개 안내 문서 주소 [미확인], Claude 커넥터 목록에서 확인 |
| E34 | Anthropic financial-services 플러그인 | [열기](https://github.com/anthropics/financial-services) | 공식(Anthropic) | 재무 모델링, 주식 리서치, LSEG와 S&P Global 파트너 플러그인 | 대표 | [미확인] | 운영 중 | Pro, Max, Team, Enterprise. 마켓 이름 표기가 출처마다 다름 |
| E35 | Zapier MCP | [열기](https://github.com/zapier/zapier-mcp) | 공식(Zapier) | 9,000개 넘는 앱 자동화 | 전 직군 | [미확인] | 운영 중 | 쓰기, 유료 플랜에 따라 한도, URL. 비개발자 친화도 높음 |
| E36 | Make MCP | [열기](https://chatforest.com/reviews/workflow-automation-mcp-servers/) (레포 integromat/make-mcp-server) | 공식(Make) | Make 시나리오 실행 | 마케터, 대표 | [미확인] | 2025-05-16 출시 | 쓰기 |
| E37 | n8n-mcp | [열기](https://github.com/czlonkowski/n8n-mcp) | 커뮤니티 | n8n 노드 검색, 워크플로 작성과 검증 | 개발자 성향 마케터 | [미확인] | [미확인] | 리뷰에서 완성도 1위. n8n 공식 지원 여부는 출처 충돌 |

## E-4. MD 업무(가격, 아마존 리서치)

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| E38 | Helium 10 MCP | [열기](https://www.helium10.com/blog/helium-10-mcp-the-only-marketplace-intelligence-mcp-with-data-that-amazon-cant-give-you/) | 공식(Helium 10) | 아마존 시장 정보 도구 179개(29개 묶음, 비교 글 기준), 광고는 별도 Ads MCP | MD | 독점 | 운영 중 | 유료(Diamond 전용, 연간 결제 월 279달러, 월 결제 359달러) |
| E39 | Jungle Scout MCP(Cobalt) | [열기](https://www.junglescout.com/products/jungle-scout-mcp/) | 공식(Jungle Scout) | 아마존 시장 데이터 | MD | 독점 | 운영 중 | 유료(엔터프라이즈 Cobalt 고객 전용, 데모 요청) |
| E40 | keepa_MCP (cosjef) | [열기](https://glama.ai/mcp/servers/cosjef/keepa_MCP/tools/keepa_price_history) | 커뮤니티 | 판매 속도, 재고, 가격 이력 도구 10개 | MD | [미확인] | [미확인] | 유료(Keepa API 키). Keepa 공식 MCP 없음 |
| E41 | keepa-mcp(npm) | [열기](https://socket.dev/npm/package/keepa-mcp) | 커뮤니티 | 가격 이력 30일~전체 | MD | [미확인] | [미확인] | 유료(Keepa API 키) |
| E42 | mcp-keepa-price-history | [열기](https://claudemarketplaces.com/mcp/mambalabsdev/mcp-keepa-price-history) | 커뮤니티 | Keepa 가격 이력 | MD | [미확인] | [미확인] | 유료(Keepa API 키) |

## E-5. 한국 데이터

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| E43 | 다나와 MCP(공식 커넥터) | [열기](https://byline.network/?p=9004111222614303) | 공식(커넥트웨이브) | 국내 50여 개 쇼핑몰 실시간 가격, 상품 DB 약 14억 개, 국내 첫 가격비교 MCP | MD, 대표 | 독점 | 2026-08-05 출시 | 읽기, Claude 커넥터 메뉴에서 연결. 공식 안내 주소, 무료 여부, 조회 한도 [미확인] |
| E44 | KOSIS MCP(국가데이터처 공식 시범) | [열기](https://kosis.kr/serviceInfo/noticeDetail.do?boardIdx=2553) | 공식(국가데이터처) | 국가승인통계 1,360여 종, 통계표 26만여 건 | 대표, MD | 공공 | 2026-07-08 공지, 가이드 2026-07-16 수정, 2027 정식 목표 | 읽기, 무료. 서버 주소는 첨부 가이드 안에 있어 [미확인] |
| E45 | korean-stat-mcp | [열기](https://pypi.org/project/korean-stat-mcp/) | 커뮤니티 | KOSIS 통계 조회 | 대표 | [미확인] | [미확인] | 로컬 |
| E46 | vivory-mcp-kosis | [열기](https://pypi.org/project/vivory-mcp-kosis/) | 커뮤니티 | KOSIS 통계 조회 | 대표 | [미확인] | [미확인] | 로컬 |
| E47 | naver-search-mcp | [열기](https://github.com/isnow890/naver-search-mcp) | 커뮤니티(개인) | 네이버 블로그, 카페, 뉴스, 지식iN 검색과 데이터랩(검색어 트렌드, 쇼핑인사이트 분야별, 기기별, 성별, 연령별 클릭 추이) | 마케터, MD | MIT | push 2026-12-11 | 별 91개. 사실상 한국 표준. 로컬(npx, 키). 약관 주의: 2026-09-07 시행 검색 API 특약이 검색 결과를 AI에 넣는 이용을 금지(보도 기준). 추천하지 않음, 키 정책 변경 반영됨. Kakao PlayMCP 연동 종료 |
| E48 | naver-mcp (leedw80) | [열기](https://glama.ai/mcp/servers/leedw80/naver-mcp) | 커뮤니티 | 네이버 API 도구 19개 | 마케터 | [미확인] | [미확인] | 약관 주의(네이버 검색 API) |
| E49 | kimcp | [열기](https://github.com/zeikar/kimcp) | 커뮤니티 | 네이버, 카카오 등 한국 API 묶음 | 마케터 | MIT | push 2026-10-22 | 별 11개 |
| E50 | naver-blog-mcp | [열기](https://github.com/space-cap/naver-blog-mcp) | 커뮤니티 | 네이버 블로그 연동(설명 없음) | 마케터 | 표기 없음 | push 2026-11-03 | 별 14개. 기능 [미확인], 라이선스 없음 |
| E51 | navermap-mcp-server | [열기](https://github.com/flor3z-github/navermap-mcp-server) | 커뮤니티 | 네이버 지도 | 오프라인 매장 대표 | [미확인] | [미확인] | 별 2개 |
| E52 | naver-mcp-server (wookja-0) | [열기](https://github.com/wookja-0/naver-mcp-server) | 커뮤니티 | 네이버 API | 마케터 | [미확인] | [미확인] | 별 0개 |
| E53 | opendart-mcp-server (SongHyojun0228) | [열기](https://mcpservers.org/servers/songhyojun0228/opendart-mcp-server) | 커뮤니티 | DART 공시, 재무(Node.js, 한국어 문서) | 대표 | MIT | [미확인] | 무료(OpenDART 키, 하루 10,000건), 로컬(npx) |
| E54 | OpenDart-mcp (keonho-kim) | [열기](https://github.com/keonho-kim/OpenDart-mcp) | 커뮤니티 | DART 공시(Python, Docker) | 대표 | [미확인] | [미확인] | 무료(OpenDART 키) |
| E55 | opendart-mcp-server(PyPI, gyeongmin100) | [열기](https://pypi.org/project/opendart-mcp-server/) | 커뮤니티 | DART 공시 | 대표 | [미확인] | [미확인] | 무료(OpenDART 키) |
| E56 | opendart-mcp(PyPI) | [열기](https://pypi.org/project/opendart-mcp/) | 커뮤니티 | OpenDART API 83개 | 대표 | [미확인] | [미확인] | 무료(OpenDART 키) |
| E57 | kr-pc-deals-mcp | [열기](https://news.hada.io/topic?id=28249) | 커뮤니티 | 다나와, 컴퓨존 PC 부품 최저가 | MD(PC 부품) | MIT(단 수집 데이터 상업 이용과 재배포 금지) | [미확인] | 약관 주의, PC 부품 한정 |
| E58 | korean-news-mcp | [열기](https://claudemarketplaces.com/mcp/songt-50/korean-news-mcp) | 커뮤니티 | 한국 뉴스 조회 | 대표, 마케터 | [미확인] | [미확인] | 수치 [미확인] |

공공데이터포털(data.go.kr) 직접 MCP, 오픈서베이, 에누리, 쿠팡 리뷰 전용 MCP는 찾지 못했습니다. Google Forms, Airtable, Snowflake, Supabase, Metabase, Looker, Julius의 공식 MCP는 이번에 확인하지 못했습니다.

