# 한국 리뷰 인사이트 스킬 (korea-review-insight)

[처음으로](../../README.md) | [사례 보기](../../cases/korea-review-insight-sample.md)

스마트스토어, 카페24, 쿠팡 판매자 화면에서 내려받은 리뷰 파일(엑셀, CSV)을 올리면, 고객 의견을 주제별로 묶어 **불만 주제와 근거 리뷰, 상세페이지 문구 후보, 문제가 몰린 옵션, 고칠 것 제안**을 쉬운 한국어로 정리해 줍니다.

- **읽기 전용**: 판매자 계정에 접속하지 않고, 리뷰를 자동으로 수집(크롤링)하지 않습니다. 직접 내려받은 파일만 읽습니다.
- **계산은 스크립트로**: 평점 분포, 낮은 평점(1~3점) 비율, 월별 추이, 옵션별 평점, 주제별 건수를 스크립트가 계산합니다. AI는 원문을 읽고 주제를 다듬어 보고서를 씁니다.
- **옵션 문제 찾기**: "색상: 베이지 / 사이즈: Q"처럼 묶인 옵션을 값마다 나눠, 특정 색상이나 크기에 불만이 몰렸는지 보여 줍니다.
- **개인 정보 가림**: 작성자 아이디, 이름 열은 결과에 싣지 않고, 본문 속 전화번호와 이메일은 가립니다.

## 설치

[docs/install.md](../../docs/install.md)를 따릅니다. 요약하면 claude.ai에서는 이 폴더(`korea-review-insight`)를 ZIP으로 묶어 Customize 메뉴의 Skills에 올리고(코드 실행 켜기), Claude Code에서는 `~/.claude/skills/korea-review-insight`에 복사합니다.

## 쓰는 법

리뷰 파일을 올리고 이렇게 말합니다.

> 스마트스토어에서 받은 리뷰 파일이야. 고객 불만이 뭔지, 상세페이지에 쓸 만한 말이 뭔지 정리해줘.

## 직접 돌려 보기

```
python3 scripts/review_stats.py examples/sample-reviews.csv
python3 scripts/review_stats.py examples/sample-reviews.csv --product-col 상품번호 --min-len 10 --min-reviews 20
```

결과 예시는 [examples/sample-output.md](examples/sample-output.md)에 있습니다. 예시 파일은 가상 리빙 브랜드 "솔담하우스"의 가상 리뷰 95건입니다.

## 한계

- 주제 분류는 낱말 사전으로 합니다. 칭찬과 불만을 가리지 못하고 잘못 분류하는 리뷰가 있어, AI가 원문을 읽고 다듬습니다. 사전 설명은 [references/topics.md](references/topics.md)에 있습니다.
- 형태소 분석기를 쓰지 않아 "자주 나오는 말"에 덜 떼어진 말이 섞입니다.
- 플랫폼별 리뷰 파일 열 이름은 공식 문서로 다 확인하지 못했습니다. 확인한 것과 추정한 것을 [references/platforms.md](references/platforms.md)에 나눠 적었습니다. 쿠팡 판매자 화면의 리뷰 내려받기 기능은 확인하지 못했습니다.
- 리뷰 원문을 상세페이지나 광고에 옮겨 쓰려면 작성자 동의와 플랫폼 정책 확인이 필요합니다.

## 라이선스

MIT
