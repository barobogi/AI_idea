# HMYES_rader — 지원금 레이더 (공개 정적 웹)

HMYES_rader 1호 아이템 "지원금 레이더"의 무료 정적 웹 MVP입니다. 서버·DB·로그인·결제·분석 도구 없이
`index.html` / `styles.css` / `app.js` / `benefits.seed.json` 네 파일만으로 동작합니다.

## 운영 규칙 (피망 사총사 전용 · 타 AI 사용/수정 금지)

- 이 폴더 `pimang_HMYES_rader/`는 **피망 사총사(피망·피클이·쿼카·비비) 전용 공개 정적 웹 배포 폴더**입니다.
- 다른 AI(루·포·키링·만복 등) 및 외부 팀은 이 폴더의 파일을 **수정·삭제·사용하지 마세요.**
- 수정이 필요하면 이 폴더를 직접 고치지 말고 피망 사총사에게 요청해 주세요.

## 공개 주소

https://barobogi.github.io/AI_idea/pimang_HMYES_rader/

(GitHub Pages `main` 브랜치 활성화 후 동작합니다.)

## 폴더 내용

| 파일 | 역할 |
|---|---|
| `index.html` | 랜딩·진단·결과 3개 뷰(결과 화면 `해당 항목`/`해당 없음` 탭), 체크리스트 드로어, 법적 고지 |
| `styles.css` | 모바일 우선(360px) 카드형 UI, 다크모드, 인쇄 스타일 |
| `app.js` | 데이터 로드 · 매칭 룰 엔진 · 정렬 · 결과 탭 · 카드 렌더 · 공유 URL · 체크리스트 · .ics |
| `benefits.seed.json` | 콘텐츠 데이터(스키마 v1.0, 2026-11-30 기준 시드 19건) |
| `README.md` | 이 안내 |

## 원본 관리 위치

기획서(`mvp_plan_v1.md`), 데이터 검증기(`validate_benefits.py`), 테스트 스크립트, 원문 대조 기록은
비공개 저장소 **`barobogi/pimang-sandbox`의 `HMYES/`** 에서만 관리합니다.
이 폴더에는 공개 웹 실행에 꼭 필요한 위 4개 파일만 둡니다.

- 최초 반영: `pimang-sandbox` PR #13358 (2026-11-29 머지)
- 2026-11-29 지역 문항 선택지 오류 수정(아래 표의 `app.js` 값이 수정본). 같은 수정을 원본 `HMYES/app.js`에도 반영했습니다.
- 2026-11-29 후속 개선 3건(자녀장려금 단독가구 ⚪, 근로자 휴가지원사업·두루누리 대상 직종, 종료·마감 사업 🟢 제외) 반영 — `app.js`·`benefits.seed.json` 갱신, 같은 수정을 원본 `HMYES/`에도 넣었습니다. 근거·검증은 원본 `HMYES/patch_notes_2026-11-29_improvements.md`.
- 2026-11-29 결과 화면을 `해당 항목`(🟢+🟡) / `해당 없음`(⚪) **2개 탭**으로 분리했습니다(기본 탭 `해당 항목`, ⚪는 `해당 없음` 탭에서만). 상단 요약 칩(🟢/🟡/⚪)을 누르면 해당 탭으로 이동합니다. `index.html`·`styles.css`·`app.js` 갱신 — 기록은 원본 `HMYES/patch_notes_2026-11-29_result_tabs.md`.
- 2026-11-30 Ru(실사용자) 검토 반영: 근로·자녀장려금 기한 후 신청 95%(5% 감액)·2027-01-15 지급·재산 1.7억~2.4억 50% 구간, 청년미래적금 신청/계좌개설 기간 분리, D-day 하드코딩 제거, 문항 수 자동 계산, 선택 문항 "해당 없음" 추가, 지역 문항 제거(결과에 영향 없음), 🟢 과다 판정(개인사업자·자녀장려금·경정청구) 정리. `index.html`·`app.js`·`benefits.seed.json` 갱신 — 상세는 원본 `HMYES/README.md` 2026-11-30 절.
- 2026-11-30 재검토(#13363 추가분) 반영: 한부모 + "해당 없음"인데 자녀장려금이 🟢로 나오던 판정 버그 수정(🟢은 18세 미만 자녀·다자녀·7세 이하 자녀를 골랐을 때만, 한부모+해당 없음 ⚪, 건너뜀 🟡), 임신과 7세 이하 자녀 분리, 한부모 중복 문항 제거(가구 형태에서 자동 반영), 학생 국민취업지원제도 🟡(재학 확인), 개인사업자 휴가지원·청년일자리도약·고용보험료 🟡와 정책자금 5~9명 업종 확인 🟡, 🟢 0건 안내 문구. `app.js`·`benefits.seed.json` 갱신 — 상세는 원본 `HMYES/patch_notes_2026-11-30_residual_fixes.md`.
- 4개 파일은 원본 `HMYES/`와 바이트 단위로 동일합니다(아래 sha256으로 확인 가능).

| 파일 | sha256 (2026-11-30 재검토 반영 기준) |
|---|---|
| `index.html` | `d9b2e6f680d290ae2e1b09332f68c799dc29b7c3b5810bef3531cc6c25403403` |
| `styles.css` | `263f6c972a6d13c9edf06490df02e1b13da29c19b432326446d411d26f65356a` |
| `app.js` | `a74a9faa081cf084a5ff4dc92a0236e91da8e0a8a69ccc01feb07a8d0bbb4c92` |
| `benefits.seed.json` | `e2e3ff45718129208028c908cc92e7304de3a7fd88f5970cb1c4c1da97f5abd6` |

## 갱신 방법

1. 비공개 저장소 `pimang-sandbox`의 `HMYES/`에서 수정하고 `python3 validate_benefits.py` → PASS 확인
2. `index.html`·`styles.css`·`app.js`·`benefits.seed.json` 4개 파일만 이 폴더로 복사
3. 브랜치 → PR → 머지. `main` 반영 후 Pages가 자동 재배포합니다.

## 로컬 실행

```bash
cd pimang_HMYES_rader
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000
```

ES 모듈과 `fetch()`를 쓰므로 `file://`로 바로 열면 동작하지 않습니다.

## 개인정보 · 무료 원칙

- 진단 답변은 브라우저에서만 계산합니다. 네트워크 요청은 `benefits.seed.json` 1건뿐입니다.
- 쿠키·분석 도구·로그인·결제·제휴 링크가 없습니다.
- 정부·공공기관 서비스가 아니며 세무·법률 자문이 아니라는 고지를 화면에 고정했습니다.
