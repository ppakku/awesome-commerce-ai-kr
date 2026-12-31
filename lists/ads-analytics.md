# A. 광고와 분석: 공식 서버는 거의 다 있고, 한국 광고는 비어 있다

[처음으로](../README.md) | [표시 읽는 법](../docs/legend.md) | 기준일 2026-12-25


Meta, Google Ads, GA4, Amazon Ads, TikTok, Microsoft Advertising, Clarity, Amplitude, Mixpanel, PostHog가 2026년 안에 공식 서버를 냈습니다. 이 중 **Meta(도구 29개), Amazon, TikTok 공식 서버는 캠페인을 만들고 고칠 수 있어 광고비가 실제로 나갈 수 있습니다** ([ppc.land](https://ppc.land/meta-opens-its-ad-system-to-claude-and-chatgpt-with-new-ai-connectors/), [Amazon Ads](https://advertising.amazon.com/en-us/library/news/amazon-ads-mcp-server-open-beta/)). Google Ads 공식 서버는 README에 "확인 후 실행" 방식의 제한된 변경(소재, 라벨, 제외 키워드)을 적고 있어서, 여러 정리 글의 "읽기 전용" 설명은 옛 정보입니다 ([googleads/google-ads-mcp](https://github.com/googleads/google-ads-mcp)). LinkedIn, Pinterest, Snapchat, X는 공식 서버가 없고, 한국은 네이버 검색광고 API용 커뮤니티 서버(별 0~5개)만 있으며 카카오모먼트와 쿠팡 광고용은 찾지 못했습니다(2026-12-24 GitHub 검색).

## A-1. 플랫폼 공식 서버

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| A1 | Meta Ads MCP | [열기](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview) (서버 주소 mcp.facebook.com/ads) | 공식(Meta) | 광고 만들기와 수정, 맞춤 오디언스, 카탈로그, A/B 시험 등 도구 29개 | 마케터, 대표 | 독점(호스팅) | 2026-04-29 오픈 베타, 2026-07-16 개발자 블로그 | 쓰기(돈), 베타 기간 무료, URL, Meta 비즈니스 로그인. 읽기 전용 범위 제공 여부 [미확인] |
| A2 | Google Ads MCP | [열기](https://github.com/googleads/google-ads-mcp) | 공식(Google Ads 팀) | GAQL 보고서, 확인 후 실행하는 제한된 계정 변경 | 마케터 | Apache-2.0 | push 2026-12-18 | 별 1,344개. 쓰기(소재, 라벨, 제외 키워드), 예산과 입찰 변경 가능 여부 [미확인], 로컬(개발자 토큰, GCP 프로젝트) |
| A3 | Google Analytics MCP | [열기](https://github.com/googleanalytics/google-analytics-mcp) | 공식(Google Analytics) | GA4 보고서와 속성 설정 조회 | 마케터, 대표, MD | Apache-2.0 | push 2026-12-21 | 별 4,048개. 읽기, 로컬 또는 Cloud Run. 호스팅 공식 주소 [미확인] |
| A4 | Amazon Ads MCP Server | [열기](https://advertising.amazon.com/en-us/library/news/amazon-ads-mcp-server-open-beta/) | 공식(Amazon Ads) | 캠페인 생성, 수정, 삭제, 보고서, 계정 설정, 청구 | 마케터, MD | 독점 | 2026-02-02 오픈 베타 | 쓰기(돈, 청구 포함). API 자격이 있는 Amazon Ads 파트너만 사용 가능 |
| A5 | TikTok for Business MCP | [열기](https://claude.com/connectors/tiktok-for-business) | 공식(TikTok) | TikTok 광고 조회와 변경 | 마케터 | 독점 | 2026-05-13 발표, 2026-06-30 출시(Markifact 기준) | 쓰기(돈), 디렉터리, 계정마다 제공 여부 다름 |
| A6 | Microsoft Advertising MCP | [열기](https://about.ads.microsoft.com/en/solutions/technology/mcp-server) | 공식(Microsoft) | 캠페인 데이터를 Claude, ChatGPT, Copilot Studio에 제공 | 마케터 | 독점 | 2026-06-17 공개 시범 | 읽기(출시 시점), Azure AD 로그인. 한 안내 페이지는 아직 대기 명단 |
| A7 | Microsoft Clarity MCP | [열기](https://github.com/microsoft/clarity-mcp-server) | 공식(Microsoft) | 히트맵, 세션, UX 지표, 2026-11부터 AI Visibility 데이터 | 마케터, 디자이너 | MIT | push 2026-11-17 | 별 161개. 읽기, 로컬(npm, API 토큰) |
| A8 | Amplitude MCP | [열기](https://amplitude.com/docs/mcp) | 공식(Amplitude) | 차트, 이벤트, 실험 조회 | 마케터, MD, 디자이너 | 독점 | 공식 MCP Registry 등재(com.amplitude/mcp-server) | 원격(EU 주소 별도), Claude 마켓 플러그인, 유료 |
| A9 | Mixpanel MCP | [열기](https://chatforest.com/reviews/analytics-mcp-servers/) (서버 주소 mcp.mixpanel.com) | 공식(Mixpanel) | 제품 분석 자연어 조회 | 마케터, MD | 독점 | 2026-03 GA(리뷰 기준) [미확인] | URL, OAuth. 공식 GitHub 저장소 없음 |
| A10 | PostHog MCP | [열기](https://github.com/PostHog/mcp) (현재 코드는 PostHog 모노레포 services/mcp, 서버 주소 mcp.posthog.com/mcp) | 공식(PostHog) | 제품 분석, 기능 플래그, 실험 | MD, 디자이너 | MIT | 단독 레포 보관(마지막 push 2026-01-19) | 옛 레포 별 154개. 쓰기(기능 플래그), URL. 보관된 레포 말고 모노레포를 링크 |

## A-2. 여러 광고 매체를 묶어 주는 유료 서비스

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| A11 | Supermetrics MCP와 Claude 커넥터 | [열기](https://supermetrics.com/mcp) | 공식(Supermetrics) | 여러 광고와 분석 매체 데이터를 Claude에서 조회 | 마케터, 대표 | 독점 | 운영 중 | 읽기, 유료(API 포함 구독), Claude Desktop은 커넥터 방식 권장 |
| A12 | Windsor.ai MCP | [열기](https://mcp.windsor.ai/) (레포 https://github.com/windsor-ai/windsor_mcp) | 공식(Windsor.ai) | 연결 350개 넘는 원격 MCP | 마케터, 대표 | MIT(레포) | push 2026-12-22 | 별 8개. 읽기, 유료, URL(OAuth 또는 API 키) |
| A13 | Funnel MCP | [열기](https://funnel.io/funnel-mcp) | 공식(Funnel) | Funnel에 쌓인 마케팅 데이터 조회 | 마케터, 대표 | 독점 | 운영 중 | 읽기(광고 매체를 바꾸지 않음), 유료(Funnel 계정) |
| A14 | Adzviser MCP | [열기](https://adzviser.com/mcp) | 공식(Adzviser) | 여러 마케팅 데이터를 한 서버로 | 마케터 | 독점 | 운영 중 | 유료(14일 체험 0.99달러), URL |
| A15 | Coupler.io MCP | [열기](https://blog.coupler.io/best-mcp-tools-for-marketing-teams/) | 공식(Coupler.io) | 400개 넘는 앱 데이터를 합쳐 제공, GA와 Google Ads 전용 MCP 별도 | 마케터, 대표 | 독점 | 운영 중 | 읽기, 유료. 출처가 업체 글 |
| A16 | Triple Whale MCP | [열기](https://kb.triplewhale.com/en/articles/15656798-triple-whale-mcp) | 공식(Triple Whale) | DTC 기여도, 주문, 광고 지표 자연어 조회 | 대표, 마케터 | 독점 | 운영 중 | Composio 목록 기준 도구 19개, 주문 원가와 이익 필드 쓰기 포함. 공식 KB가 열리지 않아 [미확인] |
| A17 | SegmentStream MCP | [열기](https://segmentstream.com/blog/articles/best-mcp-servers-for-claude) | 공식(SegmentStream) | 매체 간 기여도와 마케팅 분석 | 대표, 마케터 | 독점 | 운영 중 | 쓰기, 유료. 자사를 1위로 둔 자사 글이 출처 |
| A18 | Pipeboard | [열기](https://pipeboard.co) (옛 레포 https://github.com/pipeboard-co/meta-ads-mcp) | 업체(Meta 아님) | 광고 매체 11개, 도구 700개 넘는 호스팅 MCP | 마케터, 대행사 | NOASSERTION | 레포 보관(마지막 push 2026-12-01), 호스팅은 운영 중 | 별 1,416개. 쓰기(돈, 예산), 읽기 전용 옵션 있음, 유료. 레포 말고 사이트 링크 |
| A19 | Ryze AI 호스팅 MCP | [열기](https://github.com/irinabuht12-oss/google-ads-meta-ads-mcp) | 업체(Ryze AI, 개인 계정으로 게시) | Google Ads, Meta, GA4, GSC 도구 250개 넘음 | 마케터 | MIT | push 2026-10-27 | 별 9,853개(2026-04-06 생성). 승인 후 쓰기, 7일 체험 뒤 유료. 벤더 홍보, 개인 계정 홍보 레포치고 별이 지나치게 많아 실사용 여부 [미확인] |

## A-3. 커뮤니티 서버(글로벌)

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| A20 | facebook-ads-mcp-server | [열기](https://github.com/gomarble-ai/facebook-ads-mcp-server) | 커뮤니티(GoMarble) | Meta 광고 분석 | 마케터 | MIT | push 2026-08-05 | 별 374개. 약 4.5개월 갱신 없음 |
| A21 | meta-ads-mcp (mikusnuz) | [열기](https://github.com/mikusnuz/meta-ads-mcp) | 커뮤니티(개인) | Meta Marketing API v25 도구 135개 | 마케터 | MIT | push 2026-10-19 | 별 103개. 쓰기(돈, 전체 CRUD) |
| A22 | armavita-meta-ads-mcp | [열기](https://github.com/EfrainTorres/armavita-meta-ads-mcp) | 커뮤니티(개인) | Meta Marketing API v26, 토큰 가림 | 마케터 | AGPL-3.0 | push 2026-12-03 | 별 80개. 재배포하면 AGPL 의무 |
| A23 | google-ads-mcp-server (GoMarble) | [열기](https://github.com/gomarble-ai/google-ads-mcp-server) | 커뮤니티(GoMarble) | Google Ads 성과 분석 | 마케터 | MIT | push 2026-08-05 | 별 147개 |
| A24 | AdLoop | [열기](https://github.com/kLOsk/adloop) | 커뮤니티(개인) | Google Ads, Microsoft Ads, Reddit Ads, GA4 | 마케터 | MIT | push 2026-12-23 | 별 319개. 활발 |
| A25 | google-analytics-mcp (surendranb) | [열기](https://github.com/surendranb/google-analytics-mcp) | 커뮤니티(개인) | GA4 데이터 조회 | 마케터 | MIT | push 2026-12-22 | 별 242개. 읽기 |
| A26 | mcp-gsc | [열기](https://github.com/AminForou/mcp-gsc) | 커뮤니티(개인) | Google Search Console 인사이트 | 마케터, SEO | MIT | push 2026-12-09 | 별 2,491개. Search Console 서버 중 별이 가장 많음. Google 공식 GSC MCP는 없음 |
| A27 | search-console-mcp | [열기](https://github.com/saurabhsharma2u/search-console-mcp) | 커뮤니티(개인) | GSC, Bing Webmaster, GA4 통합 | 마케터, SEO | MIT | push 2026-12-20 | 별 346개 |
| A28 | google-search-console-mcp (읽기 전용) | [열기](https://github.com/sarahpark/google-search-console-mcp) | 커뮤니티(개인) | 검색 성과, URL 검사, 사이트맵 조회 | 마케터 | MIT | push 2026-09-19 | 별 9개. 읽기만(쓰기 권한이 없는 점이 장점) |
| A29 | Stape GTM MCP | [열기](https://github.com/stape-io/google-tag-manager-mcp-server) | 커뮤니티(Stape, Google 아님) | Google Tag Manager API | 마케터, 개발자 | Apache-2.0 | push 2026-12-23 | 별 259개. 쓰기(컨테이너 수정과 게시, 추적이 깨질 위험) |
| A30 | tiktok-ads-mcp-server | [열기](https://github.com/AdsMCP/tiktok-ads-mcp-server) | 커뮤니티(AdsMCP) | TikTok 캠페인과 보고서 조회 | 마케터 | MIT | push 2026-12-06 | 별 57개. 읽기 |
| A31 | amazon-ads-mcp | [열기](https://github.com/KuudoAI/amazon-ads-mcp) | 커뮤니티(KuudoAI, Openbridge) | Amazon Ads API(SP, SB, DSP, 보고서) | 마케터, MD | MIT | push 2026-12-20 | 별 82개. 로컬(Docker), 자체 API 앱 또는 Openbridge 게이트웨이 |
| A32 | pinterest-ads-mcp-server | [열기](https://github.com/get-mcp-ads/pinterest-ads-mcp-server) | 커뮤니티(getmcpads) | 읽기 도구 29개, 미리보기 뒤 쓰기 도구 30개(선택) | 마케터 | Apache-2.0 | push 2026-12-21 | 별 1개. 사용자 적음 |
| A33 | snapchat-ads-mcp | [열기](https://github.com/Usame794/snapchat-ads-mcp) | 커뮤니티(개인) | Snap 보고서, 변경은 미리보기 후 기본 일시정지 | 마케터 | MIT | push 2026-12-23 | 별 4개. 사용자 적음 |
| A34 | LinkedIn Ads MCP(제3자) | [열기](https://mcpservers.org/servers/linkedin-ads-mcp-by-adplug) , https://pypi.org/project/linkedin-ads-mcp/ | 커뮤니티와 업체 | LinkedIn 광고 보고서 | 마케터 | 여러 가지 | [미확인] | LinkedIn 공식 MCP 없음. 별과 날짜 [미확인] |
| A35 | Northbeam MCP Server(커뮤니티) | [열기](https://glama.ai/mcp/servers/mattcoatsworth/Northbeam-MCP-Server) | 커뮤니티(개인) | Northbeam 지표, 기여도, 코호트 | 대표, 마케터 | [미확인] | [미확인] | 공식 아님, Northbeam API 키 필요 |
| A36 | google-ecommerce-mcp | [열기](https://github.com/MoonEyes/google-ecommerce-mcp) | 커뮤니티(개인) | GA4, Search Console, Merchant Center, GTM 읽기 전용 | 마케터, MD | [미확인] | 2026-12-24 검색 기준 | 별 5개. 읽기 |

## A-4. 광고 분석 스킬

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| A37 | marketing-engineering-skills | [열기](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills) | 커뮤니티(Ryze AI, 광고 툴 회사) | Google, Meta, TikTok, Microsoft, LinkedIn, Reddit 광고, SEO, 분석 스킬(광고 노트 기준 54개, 글쓰기 노트 기준 49개), "먼저 맞춰 보기" 규칙 | 퍼포먼스 마케터 | 없음 | push 2026-12-23 | 별 10,182개. 내보낸 CSV로 작동. 라이선스가 없어 복사 금지, 링크만. 벤더 홍보(Ryze 호스팅 MCP로 이끎) |
| A38 | Ryze 매체별 스킬 레포(facebook-ads-mcp, google-analytics-mcp, tiktok-ads-mcp, google-search-console-mcp) | [열기](https://github.com/Ryze-AI-Adgent/facebook-ads-mcp) | 커뮤니티(Ryze AI) | 매체별 스킬, 오프라인 CSV 모드 | 마케터 | MIT | push 2026-12-03 | 별 90~148개. 벤더 홍보 |
| A39 | twominutereports/marketing-skills | [열기](https://github.com/twominutereports/marketing-skills) | 커뮤니티(업체) | SEO, PPC, 이커머스 보고 | 마케터 | [미확인] | 2026-12-24 검색 기준 | 별 11개 |

## A-5. 한국 광고 도구

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| A40 | naver-ads-mcp | [열기](https://github.com/2duckchun/naver-ads-mcp) | 커뮤니티(개인) | 네이버 검색광고 캠페인, 광고그룹, 키워드, 소재, 성과를 Claude에서 조회 | 마케터 | MIT | push 2026-09-15 | 별 1개. 읽기, 로컬(npx, Node 20 이상, 검색광고 API 키) |
| A41 | naver_searchad_mcp | [열기](https://github.com/alphago2580/naver_searchad_mcp) | 커뮤니티(개인) | 키워드 통계와 입찰가 추정, Claude Desktop DXT 확장 | 마케터 | MIT | push 2026-02-08 | 별 0개. 한국 도구 중 원클릭 설치에 가장 가까움. 멈춤 |
| A42 | naver-searchad-mcp (packative) | [열기](https://github.com/packative/naver-searchad-mcp) | 커뮤니티(대행사 Packative) | 네이버 검색광고 API, 키워드 검색량 | 마케터 | MIT | push 2026-06-29 | 별 5개. 설명 없음 |
| A43 | naver-searchad(스킬) | [열기](https://github.com/NariP/naver-searchad) | 커뮤니티(개인) | 검색광고 성과(노출, 클릭, 광고비, CTR, CPC) 스킬 | 마케터 | MIT | push 2026-06-19 | 별 1개. 읽기, MCP가 아니라 스킬 |
| A44 | naver-searchad-mcp (slowdevv) | [열기](https://github.com/slowdevv-shinnoah/naver-searchad-mcp) | 커뮤니티(개인) | 키워드 검색량, 경쟁강도, 연관키워드 | 마케터 | 없음 | push 2026-01-12 | 별 1개. 라이선스가 없어 재사용 위험, 멈춤 |

한국 마케팅 글 한 편은 보안 정책 때문에 네이버 검색광고는 커넥터로 붙일 수 없고 API 키나 사내 도구를 써야 한다고 적었습니다 ([ampm](https://inside.ampm.co.kr/insight/61061), 2차 출처, 전문 미확인).

