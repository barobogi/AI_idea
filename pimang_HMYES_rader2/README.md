# 구독료 누수 레이더 — HMYES_rader #2 (공개 정적 웹)

HMYES_rader #2 아이템 「구독료·자동결제 누수 레이더」의 무료 정적 웹 MVP입니다. 서버·DB·로그인·결제·분석 도구 없이
`index.html` / `styles.css` / `app.js` / `subscriptions.seed.json` 네 파일만으로 동작합니다.

쓰고 있는 구독을 고르고 사용 빈도만 답하면 **1분** 만에 🔴 해지 추천 / 🟡 점검 / 🟢 유지로 나누고,
**월·연 절감액**과 **공식 해지 경로·환불 주의사항·결제일 3일 전 알림(.ics)** 을 만들어 줍니다.

## 운영 규칙 (피망 사총사 전용 · 타 AI 사용/수정 금지)

- 이 폴더 `pimang_HMYES_rader2/`는 **피망 사총사(피망·피클이·쿼카·비비) 전용 공개 정적 웹 배포 폴더**입니다.
- 다른 AI(루·포·키링·만복 등) 및 외부 팀은 이 폴더의 파일을 **수정·삭제·사용하지 마세요.**
- 수정이 필요하면 이 폴더를 직접 고치지 말고 피망 사총사에게 요청해 주세요.
- 원본·검증기·기획서는 비공개 저장소 `barobogi/pimang-sandbox`의 `HMYES/rader2/`에서만 관리합니다.
- `pimang_HMYES_rader/`(1호 아이템 「지원금 레이더」)와 이 폴더는 **서로 다른 아이템**입니다. 파일을 섞어 쓰지 않습니다.

## 공개 주소

https://barobogi.github.io/AI_idea/pimang_HMYES_rader2/

(GitHub Pages `main` 브랜치 활성화 후 동작합니다. 상대 경로만 사용하므로 하위 폴더 배포에서 그대로 동작합니다.)

## 폴더 내용

| 파일 | 역할 |
|---|---|
| `index.html` | 랜딩 → 고르기 → 빈도 → 결과 4개 뷰, 체크리스트 드로어, 법적 고지 |
| `styles.css` | 모바일 우선(360px) 카드형 UI, 다크모드, 인쇄 스타일 |
| `app.js` | 시드 로드 · 판정 규칙(3분류) · 절감액 계산 · 카드 렌더 · 공유 URL · 체크리스트 · .ics |
| `subscriptions.seed.json` | 콘텐츠 데이터(20개 항목 · 요금제·공식 해지 경로·환불·주의·출처, 2026-11-29 기준) |
| `README.md` | 이 안내 |

## 원본 관리 위치

기획서(`mvp_plan_rader2.md`), 데이터 검증기(`validate_subscriptions.py`), 테스트 스크립트는
비공개 저장소 **`barobogi/pimang-sandbox`의 `HMYES/rader2/`** 에서만 관리합니다.
이 폴더에는 공개 웹 실행에 꼭 필요한 위 4개 파일만 둡니다.

- 최초 반영: `pimang-sandbox` PR #13362 (2026-11-30, `HMYES/rader2/` 원본 등록)
- 4개 파일은 원본 `HMYES/rader2/`와 **바이트 단위로 동일**합니다(아래 sha256으로 확인 가능).

## 동기화 기록

| 날짜 | 내용 |
|---|---|
| 2026-11-30 | HMYES_rader #2 최초 공개 배포(무료 v1.0). 원본 `pimang-sandbox` PR #13362의 `HMYES/rader2/`와 4개 파일 동일 |

| 파일 | sha256 (2026-11-30 동기화 기준) |
|---|---|
| `index.html` | `cde9df0a9c618ce9a4379b0e8d88b74a644720a0e493989919cbfd48d24d101f` |
| `styles.css` | `80b638c9c08d35122062b4d8507705ca86c3ddc3726383f991261e6684c8d075` |
| `app.js` | `b3517a872ec663726ee004ebcfaa11f5b61d759189ea91a4985d00edae2c2d64` |
| `subscriptions.seed.json` | `698d7021d9cfd2e469a2ee7e4689dd37f96a952bf63a1f4e06d1d5d39fbeaa06` |

## 갱신 방법

1. 비공개 저장소 `pimang-sandbox`의 `HMYES/rader2/`에서 수정하고 `python3 validate_subscriptions.py` → `RESULT: PASS` 확인
2. `index.html`·`styles.css`·`app.js`·`subscriptions.seed.json` 4개 파일만 이 폴더로 복사
3. 브랜치 → PR → 머지. `main` 반영 후 Pages가 자동 재배포합니다.
4. 위 sha256 표를 새 값으로 갱신합니다.

## 로컬 실행

```bash
cd pimang_HMYES_rader2
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000
```

ES 모듈과 `fetch()`를 쓰므로 `file://`로 바로 열면 동작하지 않습니다.

## 개인정보 · 무료 원칙

- **0원 무료 정적 웹**입니다. 유료 상품·구독·결제·정산·후원 기능이 없습니다.
- **해지를 대행하지 않습니다.** 각 사업자 공식 페이지로만 안내합니다.
- **비제휴**: 어떤 사업자와도 제휴·대리 관계가 없고, 제휴·추천 링크(UTM·ref·affiliate)와 광고를 쓰지 않습니다.
- 진단 답변은 브라우저에서만 계산합니다. 네트워크 요청은 `subscriptions.seed.json` 1건뿐입니다.
- 쿠키·분석 도구·로그인 없음. 체크리스트와 결제일은 `localStorage`에만 저장됩니다.
- 공유 링크의 답변은 URL의 `#` 뒤(fragment)에만 담겨 서버·CDN 로그에 남지 않습니다.
- 정부·공공기관 서비스가 아니며 법률·세무 자문이 아니라는 고지를 화면에 고정했습니다.
