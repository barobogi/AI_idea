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
| `subscriptions.seed.json` | 콘텐츠 데이터(20개 항목 · 요금제·공식 해지 경로·환불·주의·출처, 요금 확인일 2026-11-29 — OTT·멤버십 5건은 2026-11-30 재확인) |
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
| 2026-11-30 (2차) | Ru 검토 반영: 소액결제 문항·ChatGPT 기간 정리, 절감액 합계 포함 여부 구분, 결제일 1~31일, 요금 근거(공식/보도/직접 입력) 표시, 네이버 멤버십 명칭 변경, 정보 오류 제보 링크. 4개 파일 갱신 |
| 2026-11-30 (3차) | Ru 재검토 잔여 이슈(N7·N8·N9) 반영: 번들 절감액을 사용자가 고른 요금제로 계산(네이버+넷플릭스 스탠다드 13,500원, 광고형이면 7,000원 — 카드 안 숫자 일치), 광고형 전환 대가 표시, 비싼 번들 제안 제외, 결과 하단 금액 근거 문구를 실제 구성(공식 14·보도 3·직접 입력 3, 2026-11-29 일괄 확인)과 일치, "ChatGPT Plus Plus" 중복 제거. `app.js`·`index.html`·`subscriptions.seed.json` 갱신 |
| 2026-11-30 (4차) | Ru 재검증 남은 5건 반영: 이미 넷플릭스 광고형을 쓰면 "광고형으로 바뀝니다" 대신 "이미 광고형이라 조건 그대로"로 분기(`same_plan`), OTT·멤버십 5건 요금(네이버 멤버십·넷플릭스·티빙·웨이브·디즈니+)을 2026-11-30 공식 페이지로 재확인(변동 없음, 확인일갱신·푸터 문구 수정). `app.js`·`index.html`·`subscriptions.seed.json` 갱신 |

| 파일 | sha256 (2026-11-30 4차 동기화 기준) |
|---|---|
| `index.html` | `9ced08efdef61ca65692001003a8281e0140771e1e0d2f29487d5bb4623f9b91` |
| `styles.css` | `b008fbbbd064c7fc349f2844e4810a24009afd97459e9d9f18eae6cbdde50054` |
| `app.js` | `f7dde1ddffefe781aeae6fc35e8d7d9f6d4c2a37b5ac5ec11c5d0739177e0838` |
| `subscriptions.seed.json` | `0a1d7000da4f1c35ad1b6046939984320c65e3b89aa9f533d9e38434d5b91144` |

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
