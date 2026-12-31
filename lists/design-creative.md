# C. 디자인과 제작물: 계정 로그인만으로 쓰는 원격 커넥터가 대세

[처음으로](../README.md) | [표시 읽는 법](../docs/legend.md) | 기준일 2026-12-25


2026년 하반기에 Figma, Canva, Adobe, Webflow, Framer, Gamma, Photoroom, Recraft, fal, Runway, HeyGen, Kling, Higgsfield, ElevenLabs, 미리캔버스가 "원격 서버 + 계정 로그인" 방식의 공식 서버를 냈습니다. 그래서 비개발자 디자이너도 API 키 없이 쓸 수 있지만, 대부분 해당 서비스의 유료 플랜이나 크레딧을 씁니다. 그 결과 **예전 로컬 공식 레포 5개(ElevenLabs, Webflow, Recraft, Runway, Replicate 커뮤니티판)는 보관 처리돼 링크 대상으로 쓰면 안 됩니다**. 상품 사진은 Photoroom이 가장 직접적입니다(배경 제거, 가상 모델, 고스트 마네킹, 플랫레이, Shopify 카탈로그 연동) ([Photoroom](https://www.photoroom.com/mcp)). 한국 템플릿은 미리캔버스가 2026-12-03 정식 출시한 AI 커넥터가 유일합니다 ([ZDNet Korea](https://zdnet.co.kr/view/?no=20261203102438)).

## C-1. Anthropic 공식 제작 스킬

anthropics/skills 레포 전체는 별 211,661개, push 2026-12-22입니다. README는 많은 스킬이 Apache 2.0이라고 하지만 레포 단위 라이선스는 API에서 표기 없음으로 나오고, 문서 스킬 묶음(docx, pdf, pptx, xlsx)은 source-available이라는 정리도 있어 폴더마다 LICENSE.txt를 확인해야 합니다 ([anthropics/skills](https://github.com/anthropics/skills), [Simon Willison](https://simonwillison.net/2025/Oct/10/claude-skills/)). 아래 한 줄 설명은 SKILL.md 원문을 열지 않고 이름과 분류로 적은 일반 설명입니다.

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| C1 | frontend-design | [열기](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | 공식(Anthropic) | "AI 티" 없는 웹 UI, 랜딩 페이지 제작 지침 | 디자이너, 마케터 | 폴더별 LICENSE.txt | 2026-09-03 | 무료, 코드 실행 기능 필요 |
| C2 | canvas-design | [열기](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | 공식(Anthropic) | PNG, PDF 포스터, 정적 비주얼 | 디자이너, 마케터 | 폴더별 LICENSE.txt | 2026-04-20 | 무료 |
| C3 | brand-guidelines | [열기](https://github.com/anthropics/skills/tree/main/skills/brand-guidelines) | 공식(Anthropic) | Anthropic 브랜드 색, 글꼴 적용 예시. 자사 브랜드 킷 스킬의 틀로 재활용 | 디자이너 | 폴더별 LICENSE.txt | 2026-04-20 | 무료 |
| C4 | theme-factory | [열기](https://github.com/anthropics/skills/tree/main/skills/theme-factory) | 공식(Anthropic) | 슬라이드, 문서, HTML에 테마(색, 글꼴 세트) 적용 | 마케터, MD | 폴더별 LICENSE.txt | 2026-04-20 | 무료 |
| C5 | algorithmic-art | [열기](https://github.com/anthropics/skills/tree/main/skills/algorithmic-art) | 공식(Anthropic) | p5.js 생성 아트(배경, 패턴) | 디자이너 | 폴더별 LICENSE.txt | 2026-04-20 | 무료 |
| C6 | slack-gif-creator | [열기](https://github.com/anthropics/skills/tree/main/skills/slack-gif-creator) | 공식(Anthropic) | Slack용 작은 GIF | 마케터 | 폴더별 LICENSE.txt | 2026-04-20 | 무료 |
| C7 | web-artifacts-builder | [열기](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) | 공식(Anthropic) | React, Tailwind, shadcn 기반 HTML 결과물 | 마케터, MD(상세페이지 시안) | 폴더별 LICENSE.txt | 2026-04-20 | 무료 |
| C8 | pptx | [열기](https://github.com/anthropics/skills/tree/main/skills/pptx) | 공식(Anthropic) | PowerPoint 만들기와 편집 | MD, 마케터 | source-available로 정리됨 | 2026-11-16 | 무료, 복사 재배포 금지 쪽으로 판단 |
| C9 | knowledge-work-plugins/design | [열기](https://github.com/anthropics/knowledge-work-plugins) | 공식(Anthropic) | Cowork용 디자인 플러그인 폴더 | 디자이너 | Apache-2.0 | 레포 push 2026-12-18 | 폴더 존재만 확인, 내용 [미확인] |

## C-2. 디자인 툴 공식 커넥터와 페이지 제작

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| C10 | Figma MCP 서버 | [열기](https://help.figma.com/hc/en-us/articles/35281350665623) (커넥터 https://claude.com/connectors/figma-8ef5e4) | 공식(Figma) | 디자인 읽기, 캔버스에 디자인 생성(원격 서버만), Figma 스킬(베타) | 디자이너 | 독점 | 디렉터리 2026-01 추가 | 쓰기(캔버스), 디렉터리. Claude Code는 `claude plugin install figma@claude-plugins-official`로 서버와 스킬을 함께 설치 |
| C11 | figma/mcp-server-guide | [열기](https://github.com/figma/mcp-server-guide) | 공식(Figma) | Figma MCP 사용 안내 | 디자이너 | 표기 없음 | push 2026-12-17 | 별 2,657개. 라이선스가 없어 복사 금지 |
| C12 | Canva AI Connector | [열기](https://www.canva.dev/docs/connect/canva-mcp-server-setup) | 공식(Canva) | Claude에서 Canva 디자인 생성과 편집 | 마케터, 디자이너 | 독점 | 운영 중 | 쓰기, 디렉터리(Claude 유료 플랜). Canva 요금제 조건 출처 충돌(Pro 이상 vs 전 요금제). 관리자가 끌 수 있음 |
| C13 | Canva Dev MCP | [열기](https://www.canva.dev/docs/apps/dev-mcp-server/) | 공식(Canva) | Canva 앱 개발자용, 사용자 디자인 접근 못 함 | 개발자 | 독점 | 운영 중 | 문서만 |
| C14 | Adobe for creativity 커넥터 | [열기](https://blog.adobe.com/en/publish/2026/04/28/adobe-for-creativity-connector) | 공식(Adobe) | Photoshop, Illustrator, Firefly, Express, Premiere, Lightroom, InDesign, Stock 도구 50개 넘음 | 디자이너, 마케터 | 독점 | 2026-04-28 출시 | 로그인 없이 기본 사용, Adobe 로그인 시 한도 확대. 데스크톱 Photoshop 전체 기능은 아님(제3자 평가) |
| C15 | photoshop-mcp | [열기](https://github.com/alisaitteke/photoshop-mcp) | 커뮤니티(개인) | 데스크톱 Photoshop 직접 조작, 도구 118개 | 디자이너 | MIT | push 2026-12-23 | 별 1,216개. 로컬(Photoshop 설치와 라이선스) |
| C16 | Adobe Creative Cloud 로컬 MCP | [열기](https://www.usecarly.com/blog/adobe-mcp/) | 공식(Adobe) | 로컬 앱용 MCP | 디자이너 | 독점 | 프리뷰 | [미확인] |
| C17 | Webflow MCP | [열기](https://developers.webflow.com/mcp/installing/claude-desktop) | 공식(Webflow) | 사이트 단위 권한으로 사이트, 캔버스 편집(MCP Bridge App) | 디자이너, 마케터 | 독점 | 운영 중(원격, EU 주소 별도) | 쓰기, 디렉터리. 옛 로컬 레포는 보관됨 |
| C18 | Framer MCP | [열기](https://framer.com/mcp) | 공식(Framer) | Framer 사이트 편집 | 디자이너 | 독점 | 운영 중 | 쓰기, URL(mcp.framer.com/mcp) |
| C19 | Gamma 커넥터 | [열기](https://claude.com/marketplace/connectors/gamma) | 공식(Gamma) | 프레젠테이션, 문서, SNS 게시물, 웹사이트 생성, PDF와 PPTX 내보내기 | 마케터, MD, 대표 | 독점 | 운영 중 | 디렉터리, 유료 플랜에 따라 한도 |
| C20 | 미리캔버스 AI 커넥터 | [열기](https://zdnet.co.kr/view/?no=20261203102438) | 공식(미리디) | 한국어 템플릿으로 프레젠테이션, 카드뉴스, 포스터 기획과 제작(회사 발표 기준 73분에서 9분) | 마케터, MD, 디자이너 | 독점 | 2026-12-03 정식 출시 | 가입자는 요금제 무관 사용. 커넥터 주소 [미확인], Claude 검색 연결은 예정 |
| C21 | wixel-mcp | [열기](https://github.com/wix/wixel-mcp) | 공식(Wix) | 이미지, 로고, 슬라이드, 영상, 광고 소재 생성 | 디자이너, 마케터 | MIT | push 2026-12-23 | 별 10개 |
| C22 | landing-page-generator | [열기](https://github.com/uxjoseph/landing-page-generator) | 커뮤니티(개인) | 기획, 카피, 디자인, 개발 에이전트 팀이 13개 섹션 상세페이지 생성, Gemini API 이미지, 1200px 폭 PNG/PDF | MD, 마케터 | 없음 | push 2026-02-17 | 별 45개. 라이선스가 없어 복사 금지, 멈춤. 한국형 상세페이지 스킬의 참고 사례 |

## C-3. 이미지 생성과 편집, 상품 사진

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| C23 | Photoroom MCP | [열기](https://www.photoroom.com/mcp) | 공식(Photoroom) | 배경 제거, AI 그림자, 상품 연출, 가상 모델, 고스트 마네킹, 플랫레이, 다림질, 색 변경, 상품 애니메이션, Shopify 카탈로그 연동 | MD, 디자이너 | 독점 | 운영 중 | 유료(플랜 크레딧, 배경 제거 API는 이미지당 0.02달러 Basic), URL. 커머스 전용 기능이 가장 많음 |
| C24 | fal MCP | [열기](https://fal.ai/learn/tools/how-to-generate-ai-images-in-claude-with-mcp) | 공식(fal) | 여러 이미지, 영상 모델 호출 | 디자이너, 마케터 | 독점 | 운영 중 | 유료, URL(mcp.fal.ai/mcp-relay) |
| C25 | fal-mcp-server (raveenb) | [열기](https://github.com/raveenb/fal-mcp-server) | 커뮤니티(개인) | fal API 호출 | 디자이너 | MIT | push 2026-05-04 | 별 64개. 멈춤 |
| C26 | Recraft MCP | [열기](https://www.recraft.ai/blog/how-to-generate-images-in-claude) | 공식(Recraft) | 생성, 편집, 배경 제거와 교체, 벡터화, 업스케일, 브랜드 스타일 고정, 짧은 영상 | 디자이너 | 독점 | 호스팅 출시 2026-08설과 2026-11설 충돌 | 유료(크레딧), URL(mcp.recraft.ai/mcp). 옛 로컬 레포 보관됨 |
| C27 | Ideogram MCP | [열기](https://mcp.film/mcps/ideogram/) | 공식 표기 | 대량 생성, 편집, 리프레이밍, 업스케일, 사용자 모델 학습 | 디자이너 | 독점 | [미확인] | [미확인]: 제3자 디렉터리만 확인 |
| C28 | nanobanana-mcp (YCSE) | [열기](https://github.com/YCSE/nanobanana-mcp) | 커뮤니티(개인) | Gemini 이미지(Nano Banana) 생성 | 디자이너 | MIT | push 2026-03-03 | 별 32개. 유료(GEMINI_API_KEY), 로컬, 멈춤. Google 공식 MCP 없음 |
| C29 | nanobanana-mcp (cubancodepath) | [열기](https://github.com/cubancodepath/nanobanana-mcp) | 커뮤니티(개인) | Claude Code와 claude.ai 원격 커넥터 둘 다 지원(Cloudflare Workers) | 디자이너 | [미확인] | [미확인] | 유료(Gemini API) |
| C30 | gemini-image-mcp | [열기](https://github.com/JimothySnicket/gemini-image-mcp) | 커뮤니티(개인) | Gemini 이미지 생성, gemini-2.5-flash-image 2026-10-02 종료 예정 안내 | 디자이너 | [미확인] | [미확인] | 유료(Gemini API) |
| C31 | Google Cloud Genmedia MCP(vertex-ai-creative-studio) | [열기](https://github.com/GoogleCloudPlatform/vertex-ai-creative-studio) | Google 직원 레포(공식 지원 아님) | Imagen, Veo, Chirp, Lyria용 MCP 서버 모음 | 디자이너, 마케터 | Apache-2.0 | push 2026-12-23 | 별 1,268개. 레포가 "공식 지원 제품 아님" 명시, 유료(GCP), 로컬 |
| C32 | image-gen-mcp | [열기](https://github.com/lansespirit/image-gen-mcp) | 커뮤니티(개인) | gpt-image-1과 Imagen 4 | 디자이너 | 없음 | push 2026-04-25 | 별 70개. 유료(OpenAI 키), 라이선스 없음, 멈춤. OpenAI 공식 MCP 없음 |
| C33 | Replicate MCP | [열기](https://anycap.ai/page/en-US/ai/claude-code-image-generation) | 공식 여부 출처 충돌 | mcp.replicate.com, npx replicate-mcp 언급 | 디자이너 | [미확인] | [미확인] | [미확인]: 공식 서버가 없다는 글과 있다는 글이 충돌 |
| C34 | MiniMax MCP | [열기](https://github.com/MiniMax-AI/MiniMax-MCP) | 공식(MiniMax) | 음성(TTS), 이미지, 영상 생성 | 마케터, 디자이너 | MIT | push 2026-11-10 | 별 1,622개. 유료(API 키), 로컬 |
| C35 | remove.bg 제3자 래퍼(Pipedream, Composio 등) | [열기](https://mcp.pipedream.com/app/remove_bg) | 제3자 | remove.bg 배경 제거 호출 | MD, 디자이너 | 독점 | 운영 중 | 공식 MCP 아님. "remove.bg 2026-12-01 종료"라는 경쟁사 주장은 [미확인] |

## C-4. 영상과 음성

| # | 이름 | 링크 | 만든 곳 | 하는 일 | 대상 | 라이선스 | 최근 업데이트 | 신뢰도와 위험 |
|---|---|---|---|---|---|---|---|---|
| C36 | Runway MCP | [열기](https://shotstack.io/learn/best-video-mcp-servers/) (서버 주소 mcp.runwayml.com/mcp) | 공식(Runway) | 영상, 이미지, 음악, 효과음 | 마케터, 디자이너 | 독점 | 2026-05 말 출시 | 유료(특정 플랜, 크레딧), URL. 공식 문서 원문 [미확인]. 옛 로컬 레포 보관됨 |
| C37 | HeyGen MCP | [열기](https://www.heygen.com/blog/best-mcp-servers-for-video) | 공식(HeyGen) | 아바타, 프레젠터 영상, Video Agent, 립싱크 번역 | 마케터 | 독점 | 운영 중 | 유료(크레딧), URL(mcp.heygen.com/mcp/v1). 공식 문서 원문 [미확인] |
| C38 | Kling MCP와 공식 스킬 | [열기](https://github.com/klingai-tech/skills) | 공식(Kling) | 텍스트와 이미지에서 영상, 모션 컨트롤(상품 회전, 착용 영상) | 마케터, 디자이너 | MIT(스킬 레포) | push 2026-12-24 | 스킬 레포 별 10개. 유료, URL(kling.ai/mcp), 글로벌 계정 기준, 립싱크 도구 없음 |
| C39 | Higgsfield MCP | [열기](https://higgsfield.ai/mcp) | 공식(Higgsfield) | 광고 소재 이미지, 영상, Claude Code용 CLI와 스킬 | 마케터, 디자이너 | 독점 | 운영 중 | 유료 구독 필수, URL(mcp.higgsfield.ai/mcp). 국내 상세페이지 제작 사례 글 있음 |
| C40 | ElevenLabs MCP | [열기](https://elevenlabs.io/docs/eleven-api/resources/mcp-server) | 공식(ElevenLabs) | 음성, 목소리, 받아쓰기, 에이전트(사용자 지정 커넥터는 전체 도구) | 마케터 | 독점 | 운영 중 | 유료, 디렉터리판은 축소판, URL판은 전체. 옛 로컬 레포(별 1,564개) 보관됨 |
| C41 | 타입캐스트 Typecast MCP | [열기](https://mcpservers.org/servers/neosapience/typecast-api-mcp-server-sample) | 공식(네오사피엔스) | 한국어 TTS 내레이션 | 마케터 | 라이선스 필드 없음(검색 요약은 MIT, 충돌) | push 2026-12-24 | 별 3개. 유료(X-API-KEY) |

Midjourney(공식 API와 MCP 없음), Clipdrop, Synthesia, 망고보드, 캐럿, 한국어 글꼴 적용 스킬은 MCP나 스킬을 찾지 못했습니다.

