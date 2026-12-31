# 한국 광고 보고서 분석 스킬 (korea-ad-report)

[처음으로](../../README.md) | [사례 보기](../../cases/korea-ad-report-naver.md)

네이버 검색광고, 네이버 GFA, 쿠팡 광고, 카카오모먼트, Meta 광고 관리 화면에서 내려받은 보고서 파일을 올리면, **광고비를 줄일 곳, 늘릴 곳, 판단을 미룰 곳**을 쉬운 한국어로 정리해 줍니다.

- **읽기 전용**: 광고 계정에 접속하지 않습니다. 내려받은 파일만 읽습니다.
- **계산은 스크립트로**: 클릭률, 클릭당 비용, 전환율, ROAS, 손익분기 ROAS를 스크립트가 계산해서 AI가 숫자를 틀리게 더할 일이 없습니다.
- **손익분기 비교**: 마진율을 알려 주면 "ROAS가 몇 %를 넘어야 남는지"와 비교해 줍니다.

## 설치

**claude.ai**: 이 폴더(`korea-ad-report`)를 ZIP으로 묶어 Customize 메뉴의 Skills에 올립니다. 설정에서 코드 실행이 켜져 있어야 합니다.

**Claude Code**: 이 폴더를 `~/.claude/skills/korea-ad-report`에 복사합니다.

## 쓰는 법

보고서 파일을 올리고 이렇게 말합니다.

> 네이버 검색광고 보고서야. 마진율은 35%야. 어디서 광고비가 새는지 봐줘.

## 직접 돌려 보기

```
python3 scripts/analyze.py examples/sample-naver-searchad.csv --margin 35
```

결과 예시는 [examples/sample-output.md](examples/sample-output.md)에 있습니다. 예시 파일은 가상 쇼핑몰의 가상 데이터입니다.

## 라이선스

MIT
