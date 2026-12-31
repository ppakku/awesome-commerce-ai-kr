# 대표에게 권하는 8개

[처음으로](../README.md) | 기준일 2026-12-25

아래 묶음은 "공식이고, 비개발자가 연결할 수 있고, 최근까지 관리되는 것"을 먼저 골랐습니다. 쓰기 권한이 있는 커넥터는 처음에는 읽기 전용 모드나 Claude의 도구별 "항상 묻기" 설정으로 시작하기를 권합니다.


| 항목 | 왜 | 연결 | 주의 |
|---|---|---|---|
| Stripe([B16](../lists/commerce-crm-payments.md)) 또는 토스페이먼츠([B19](../lists/commerce-crm-payments.md)) | 결제 현황(Stripe), 결제 연동 안내(토스) | 디렉터리 또는 로컬 | Stripe는 쓰기(돈) |
| Similarweb([E23](../lists/research-data-md.md)) | 경쟁사 트래픽 비교 | 디렉터리 | 유료 |
| 다나와 MCP([E43](../lists/research-data-md.md)) | 국내 50여 개 쇼핑몰 가격 확인 | 커넥터 | 조회 한도 [미확인] |
| KOSIS MCP([E44](../lists/research-data-md.md)) | 시장 규모 통계 | 시범 서버 | 주소 [미확인] |
| OpenDART MCP([E53](../lists/research-data-md.md)) | 경쟁사 재무, 공시 | 로컬 | 무료 키, 하루 10,000건 |
| knowledge-work-plugins/small-business([E30](../lists/research-data-md.md)) | 소규모 사업자용 공식 플러그인 | 플러그인 | 세부 [미확인] |
| Supermetrics([A11](../lists/ads-analytics.md)) 또는 Triple Whale([A16](../lists/ads-analytics.md)) | 광고와 매출을 한 화면에서 | URL | 유료, Triple Whale은 쓰기 포함 |
| Zapier([E35](../lists/research-data-md.md)) | 반복 업무 자동화 | URL | 쓰기 |

## 이렇게 물어보세요

도구를 연결한 뒤 그대로 복사해 쓰고, ○○ 자리와 숫자만 내 상황에 맞게 바꾸세요.

| 쓰는 도구 | 이렇게 말하기 |
|---|---|
| 광고 보고서 분석 스킬 | 이번 달 매체별 광고 보고서 세 개야. 마진율 40%로 광고로 실제 남은 돈이 얼마인지 매체별로 계산해줘. 매체끼리 ROAS를 바로 비교하면 안 되는 이유도 같이 적어줘. |
| 주문, 상품, 문의 점검 스킬 | 오늘 내려받은 주문 파일이야. 발송이 밀린 주문, 취소와 반품이 많은 상품, 어제 객단가를 한 장으로 요약해줘. |
| OpenDART MCP | 경쟁사 ○○의 최근 3년 매출과 영업이익, 광고선전비를 공시에서 찾아 표로 정리해줘. |
| KOSIS MCP | 온라인 쇼핑 거래액 중 가구, 생활용품 분야의 최근 3년 추이를 찾아줘. 출처 표 이름도 적어줘. |

## 이 레포에서 직접 만든 스킬

[광고 보고서 분석](../skills/korea-ad-report/), [쇼핑몰 주문, 상품, 문의 점검](../skills/korea-store-ops/), [한국 리뷰 분석](../skills/korea-review-insight/). 내려받은 파일이나 직접 쓴 글만 읽는 읽기 전용 스킬입니다. 설치는 [5분 따라하기](../docs/quickstart.md)를 보세요.
