# 바이브코딩 사이트, 느린 곳을 찾아 고치기

## 화면이 늦게 뜨고, 클릭이 굼뜨고, 글과 버튼이 밀릴 때

완성 원고(v1.0) — 서문 + 10장 + 결론 + 부록 A~E

| 항목 | 내용 |
|---|---|
| 저자 | 3AI_Labs |
| 집필 | 3AI_Labs 편집팀 |
| 문서 상태 | 완성 원고(v1.0) — 서문 + 10장 + 결론 + 부록 A~E |
| 원고 작성일 | 2026-12-18 |
| 실측 확인일 | 2026-12-18 (로컬 픽스처 실측). 참고 사례(3.7·4.6·5.6·6.5)는 실측이 아니라 규모·비율을 옮긴 일반화 합성 예시 |
| 실측 도구 | Lighthouse 12.8.2 CLI · `@lhci/cli` 0.14.0 · Chrome for Testing 159.0.8154.6(headless) · Playwright 1.65.2(클릭 지연 실측) |
| 실측 규모 | 주 픽스처 2벌 × 3회 = 6회 + 원인별 실험 픽스처 4벌 × 2회 = 8회 + 클릭 상호작용 2벌 × 3회 = 6회 + CI 게이트(1회 실행 2회 + 3회 중앙값 3회×2벌 = 8회) = **주 실측 28회** (참고 사례 3.7·4.6·5.6·6.5는 실측이 아닌 공개 출간용 일반화 합성 예시라 회차에 넣지 않음) |
| 대상 독자 | AI 코딩 도구로 사이트를 만든 비전공 실무자·1인 개발자·작은 팀의 기획자 |
| 제목 | 바이브코딩 사이트, 느린 곳을 찾아 고치기 |
| 부제 | 화면이 늦게 뜨고, 클릭이 굼뜨고, 글과 버튼이 밀릴 때 |

---

## 이 책의 성격과 읽는 법

이 원고는 AI 코딩 도구(바이브코딩)로 사이트를 만든 사람이 **"그럴듯하게 열리지만 느린 사이트"를 숫자로 판정하고, 고치고, 다시 느려지지 않게 막는** 방법을 다룹니다. 화면이 뜨는지 보는 책이 아니라, **얼마나 늦게·얼마나 흔들리며·얼마나 무겁게** 떴는지를 재는 책입니다.

지키는 규칙은 네 가지입니다.

1. **확정한 것과 아직 안 잰 것을 문장에서 구분합니다.** 직접 돌려 본 값은 `실측`이라 쓰고 측정일·버전·조건을 붙입니다. 공개 사양으로 확인한 기준은 `사양`이라 쓰고 확인 경로를 붙입니다. 재지 않은 값은 `미측정`으로 남깁니다.
2. **숫자 없이 "빠르다"고 쓰지 않습니다.** 모든 판정은 합격선과 비교한 값, 또는 `0건`/`1건 이상`으로 끝납니다.
3. **예시는 전부 가상입니다.** 등장하는 사이트·계정·상품·주문은 설명을 위한 예시이며 실제 서비스가 아닙니다. 예시 도메인은 `example.com`, 측정 주소는 로컬 `127.0.0.1`만 씁니다.
4. **이 책은 남의 사이트를 점검하는 책이 아닙니다.** 내가 만들었거나 점검 권한을 받은 사이트(로컬·스테이징·내 계정의 운영 사이트)에만 씁니다. 사용자 데이터가 있는 필드 측정은 허용목록 지표와 비식별 분류만 전송하고, `metric.id`(중복 제거용 가명성 지표 키)와 클라이언트 IP·서버/프록시 접근 로그의 최소화까지 서버 측에서 전제합니다. 이 경계는 서문, 8장, 10장, 부록 D에 같은 문구로 반복해 넣습니다.

> **이 판본의 범위** — 주 픽스처 2벌(결함 판 `slow.html`, 고친 판 `fast.html`)의 실측 수치는 2026-12-18 KST에 이 원고를 쓰는 환경에서 새로 3회씩 돌려 중앙값으로 적었습니다. 원인별 실험(이미지 크기 미지정, 늦은 글꼴, 클릭 핸들러)은 별도 픽스처로 2회씩 측정했고 회차 수를 표에 밝혔습니다. 랩 클릭 응답 지연(Event Timing)은 Lighthouse가 아니라 Playwright로 실제 클릭을 보내 잰 값이며, 3회 측정 중 **유효 회차가 2회 이상**일 때만 중앙값·합격 판정을 내고 부족하면 `보류`로 적습니다. 랩 수치는 로컬 환경의 값이며, 필드(CrUX) 수치는 공개 통계의 원리와 읽는 법을 다루고 이 책에서 새로 수집하지 않았습니다(미측정 항목은 10장에 명시).

## 목차

**바이브코딩 사이트, 느린 곳을 찾아 고치기** — 화면이 늦게 뜨고, 클릭이 굼뜨고, 글과 버튼이 밀릴 때

| 위치 | 제목 | 이 장이 재는 것 |
|---|---|---|
| 서문 | 로딩이 끝났는데 왜 느리다고 하지 | 3지표 합격선·75백분위, 왜 Core Web Vitals인가 |
| 1장 | 합격선 숫자를 먼저 못 박는다 | LCP 2.5s·INP 200ms·CLS 0.1, 등급 경계·판정 규칙 |
| 2장 | 랩 측정 환경을 세운다 | Lighthouse 12.8.2 CLI, headless Chrome, 3회 중앙값 원칙 |
| 3장 | LCP: 가장 큰 요소가 언제 그려지는가 | LCP 요소 판별, 4구간 분해, 실측 개선 |
| 4장 | CLS: 레이아웃이 흔들리는 순간 | 이미지 크기 미지정·늦은 UI 삽입·웹폰트 FOIT/FOUT |
| 5장 | INP와 랩 대리 지표 TBT | 롱태스크 50ms 판별, 이벤트 핸들러 분리, 실제 클릭 측정 |
| 6장 | 리소스 예산: 얼마까지 받을 것인가 | 이미지 ≤200KB·JS ≤170KB·총 ≤500KB, 중복 다운로드 제거 |
| 7장 | CI 회귀 게이트 | `lighthouserc.js` 단언 4개, 종료 코드, 공개 업로드 차단 |
| 8장 | 결과를 고칠 목록으로 | 영향도 × 난이도 우선순위, 회귀 방지 루틴 |
| 9장 | 5대 페이지 판정표와 체크리스트 | 랜딩·목록·상세·결제/폼·대시보드, 체크리스트 14항목 |
| 10장 | CrUX p75 필드 데이터 읽기 | 75백분위, 랩-필드 괴리 해석 |
| 결론 | 30일 성능 유지 루틴 | 주간·월간 점검 주기와 담당 |
| 부록 A | `lighthouserc.js` + GitHub Actions YAML 전문 | CI 게이트 그대로 붙여넣기 |
| 부록 B | 결함/개선 픽스처 2벌 + 4장 실험 4벌 전문 | `slow.html` · `fast.html` · 4장 실험 픽스처 전체 코드와 합성 에셋 생성 명령 |
| 부록 C | 판정표·측정 기록 양식 | 인쇄해서 손으로 채우는 표 |
| 부록 D | 안전 고지 4줄 | 범위·권한·개인정보·면책 |
| 부록 E | 도구 비교표 | Lighthouse CLI vs PageSpeed Insights vs WebPageTest vs CrUX |

> **실측 환경 한 줄 요약** — Lighthouse 12.8.2 CLI, Node v20.18.1, Chrome for Testing 159.0.8154.6(headless shell), Linux x86_64, 모바일 기본값(`formFactor: mobile`, 412×823 CSS px, DPR 1.75), 시뮬레이션 스로틀(RTT 150ms, 1,638.4kbps), CPU 4배 감속. 정적 서버는 `127.0.0.1:8765`. 측정 회차마다 브라우저 프로세스를 새로 띄웠습니다.

---

# 서문 — 로딩이 끝났는데 왜 느리다고 하지

## S1. 세 개의 장면

바이브코딩으로 만든 사이트는 대체로 "잘 열립니다". 요청한 기능이 화면에 있고, 눌렀을 때 반응하고, 배포도 한 번에 됩니다. 그런데 사용자는 다르게 말합니다.

- **첫 장면, 상품 페이지.** 휴대폰에서 링크를 눌렀는데 대표 이미지가 한참 뒤에 툭 나타납니다. 그 사이 화면은 회색 여백뿐입니다. "로딩은 1초쯤에 끝났는데, 왜 3초 넘게 기다린 느낌이지?"
- **둘째 장면, 안내 페이지.** 배너 하나가 뒤늦게 끼어들면서 읽고 있던 글이 아래로 밀립니다. 방금 누르려던 버튼이 손가락 밑에서 달아납니다. 사용자는 "페이지가 흔들린다"고 말합니다.
- **셋째 장면, 주문 버튼.** 눌렀는데 화면이 그대로입니다. 0.4초쯤 지나서야 "담았습니다"가 뜹니다. 두 번 누른 사람도 생깁니다. "버튼이 둔하다"는 말이 여기에 해당합니다.

세 장면은 모두 **겉으로는 정상 동작**입니다. 그래서 기존 점검(링크가 있나, 콘솔 오류가 있나, 버튼이 눌리나)에는 걸리지 않습니다. 그런데 사용자가 느끼는 속도는 이 세 장면에서 결정됩니다.

## S2. "로딩 끝"이 아니라 Core Web Vitals인가

브라우저의 `load` 이벤트는 "필요한 파일을 다 받았다"는 뜻일 뿐입니다. 사용자가 본 것, 누른 것의 반응, 화면이 흔들린 정도는 재지 않습니다. 그래서 구글은 사용자 경험의 핵심 세 가지를 표준 지표로 묶었고, 이것이 **Core Web Vitals(CWV)** 입니다.

| 지표 | 무엇을 재나 | 사용자 질문 | 합격선(좋음) |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | 뷰포트에서 가장 큰 콘텐츠(이미지·제목·텍스트 요소)가 그려진 시각 | "보이는 게 언제 뜨나?" | ≤ 2.5초 |
| **INP** (Interaction to Next Paint) | 사용자가 누르고·입력한 뒤 화면이 다음 반응을 그린 시각까지의 지연 | "누르면 언제 반응하나?" | ≤ 200밀리초 |
| **CLS** (Cumulative Layout Shift) | 페이지 수명 동안 예상치 못하게 콘텐츠가 움직인 정도의 누적 점수 | "읽는 중에 화면이 흔들리나?" | ≤ 0.1 |

이 세 지표는 2024년 3월 12일부터 INP가 FID(First Input Delay)를 대신하면서 현재의 3종 체제가 되었습니다(사양: web.dev Core Web Vitals — https://web.dev/articles/vitals, 2026-12-18 확인). 각 지표의 등급 경계는 이 책 1장에서 표로 한 번 더 고정합니다.

**왜 75백분위(p75)인가.** CWV 판정은 평균이 아니라 사용자 경험의 **75번째 백분위** 값으로 합니다. "방문 100번 중 75번은 이 값 이하에서 좋은 경험을 했다"는 뜻입니다. 평균은 빠른 회선의 소수 방문에 끌려가기 쉽습니다. 느린 방문 4분의 1이 고통받는 사이트는 평균이 멀쩡해 보여도 p75에서는 드러납니다. 그래서 이 책의 랩 측정도 **단일 실행이 아니라 3회 중앙값**으로 적고, 필드 측정은 p75를 읽습니다. 평균 이야기는 최대한 하지 않습니다.

## S3. 세 지표의 관계 — 하나만 좋아도 부족하다

세 지표는 서로 다른 병목을 봅니다.

- **LCP**는 **로딩**의 문제입니다. 이미지가 무겁거나, 렌더를 막는 스크립트가 앞에서 기다리거나, 늦게 요청하면 나빠집니다.
- **CLS**는 **안정성**의 문제입니다. 크기를 모르는 이미지, 나중에 끼어드는 배너, 늦게 도착하는 웹폰트가 원인입니다.
- **INP**는 **반응성**의 문제입니다. 클릭 핸들러가 오래 걸리거나, 긴 스크립트가 메인 스레드를 붙잡으면 나빠집니다.

흔한 착각이 "LCP만 잡으면 된다"입니다. 실제로는 도메인마다 다릅니다. 이 책 9장에서 다루는 5대 페이지(랜딩·목록·상세·결제/폼·대시보드)는 저마다 병목의 순서가 다릅니다. 랜딩은 LCP, 목록은 리소스 예산과 CLS, 상세는 LCP와 폰트, 결제/폼은 INP, 대시보드는 셋 다입니다. 그래서 이 책은 **세 지표를 같이 재고, 각각 합격선과 비교해 통과/실패를 따로 적는** 방식을 씁니다.

## S4. 이 책에서 새로 잰 숫자 한눈에 보기

이 책의 기준점이 되는 실측입니다. 로컬 정적 서버(`127.0.0.1:8765`)의 픽스처 두 벌을 Lighthouse 12.8.2로 3회씩 측정한 중앙값입니다(조건은 2장, 전체 회차 표는 2장과 부록 C).

| 지표 | 결함 판 `slow.html` | 고친 판 `fast.html` | 합격선 | 판정(결함 판) |
|---|---:|---:|---:|---|
| LCP (중앙값) | **3,753ms** | **1,202ms** | ≤ 2,500ms | 초과 — 개선 필요 |
| 랩 클릭 응답 지연(Event Timing, Playwright 3회, 유효 2회 이상) | **360ms**(유효 3/3 중앙값) | **보류** — 16ms 기록 1회·**계측 미기록** 2회(유효 1/3) | ≤ 200ms | 초과 |
| 랩 대리: TBT (3회 중앙값, 편차 큼) | **72ms** | **28ms** | ≤ 200ms | 통과(하지만 INP는 아님) |
| CLS (중앙값) | **0.1385** | **0.0000** | ≤ 0.1 | 초과 |
| 성능 점수(참고) | 83 / 84 / 83 | 100 | — | 점수만으로는 부족 |
| 전송량 | 607,972B | 103,174B | ≤ 500KB(예산 예시) | 초과 |

랩 클릭 응답 지연의 유효 회차 최소 기준은 **3회 측정 중 2회 이상**입니다. 유효 회차가 2회보다 적으면 중앙값이나 합격·통과 판정을 내리지 않고 `보류`로 적습니다 — 고친 판(`fast.html`)은 16ms 기록 1회·계측 미기록 2회(유효 1/3)라 `보류`입니다.

여기서 두 가지가 눈에 띕니다.

1. **성능 점수 83점인데 세 지표 중 둘이 합격선을 넘습니다.** 점수 하나로 "83점이니까 괜찮다"고 판정하면 안 되는 이유입니다. 1장에서 이 함정을 숫자로 다룹니다.
2. **TBT 72ms(3회 중앙값, 편차 큼)는 통과인데 같은 페이지의 클릭 지연은 360ms입니다.** Lighthouse는 버튼을 누르지 않으므로 클릭 핸들러의 비용을 재지 못합니다. 5장에서 이 간극을 직접 측정으로 보여 줍니다.

## S5. 이 책의 진행 순서

1장에서 합격선 숫자를 못 박고, 2장에서 랩 측정 환경을 세웁니다. 3~5장은 LCP·CLS·INP를 원인별로 파고들고, 6장에서 리소스 예산으로 무게를 제한합니다. 7장에서 CI 게이트로 "다시 느려지는 일"을 막고, 8장에서 고칠 목록의 우선순위를 정합니다. 9장은 5대 페이지 판정표와 체크리스트 14항목, 10장은 CrUX p75 필드 데이터 읽기입니다. 부록 A~E에는 그대로 복사해 쓸 수 있는 설정·픽스처·양식·고지·도구 비교표를 넣었습니다.

## S6. 안전 경계 — 먼저 읽으세요

- 이 책의 모든 측정은 **내가 만들었거나 점검 권한을 받은 사이트**에서 합니다. 권한 없는 남의 사이트에 반복 요청·부하를 보내는 것은 점검이 아니라 침해에 가깝습니다.
- 실측은 **로컬(`127.0.0.1`) 픽스처**에서 합니다. 운영 사이트를 잴 때도 **읽기(페이지 열기)만** 합니다. 서버 설정·코드·데이터를 바꾸지 않습니다.
- 필드 데이터(RUM·CrUX)는 **집계 통계**를 다룹니다. RUM 전송은 허용목록 지표·분류로 제한하고 원시 URL·선택자·쿠키·Referer를 보내지 않습니다. 다만 전송 본문의 `metric.id`(중복 제거용 가명성 지표 키)와 HTTP 요청에 수반되는 클라이언트 IP·서버/프록시 접근 로그는 남을 수 있으므로, 서버 측에서 IP·접근 로그의 익명화/마스킹, 보관 기간 제한, 접근 권한 통제, 재식별 위험 검토로 최소화합니다.
- 이 책의 수치는 **측정 조건을 함께 적었을 때만 의미**가 있습니다. 조건 없이 인용된 점수는 인용하지 마세요.

---

# 1장 — 합격선 숫자를 먼저 못 박는다

## 1.1 합격선 표: 세 줄의 숫자

성능을 "좋다/나쁘다"로 말하는 순간 점검은 끝없는 논쟁이 됩니다. 그래서 첫 시간은 숫자를 고정하는 데 씁니다. 이 책이 쓰는 합격선은 Core Web Vitals의 공식 등급 경계입니다(사양: web.dev Core Web Vitals — https://web.dev/articles/vitals, 2026-12-18 확인).

| 지표 | 좋음 (합격) | 개선 필요 | 나쁨 | 필드 판정값(방문 기록) | 랩 확인값(같은 조건 반복) |
|---|---|---|---|---|---|
| LCP | **≤ 2,500ms** | 2,500ms 초과 ~ 4,000ms 이하 | > 4,000ms | CrUX·RUM **p75** | 3회 이상 **중앙값** |
| INP | **≤ 200ms** | 200ms 초과 ~ 500ms 이하 | > 500ms | CrUX·RUM **p75** | 대리 지표: TBT **3회 중앙값, 편차 큼**(합격 200ms), 랩 클릭 응답 지연(Event Timing) **3회 중 유효 2회 이상의 중앙값**(유효 2회 미만이면 `보류`) |
| CLS | **≤ 0.1** | 0.1 초과 ~ 0.25 이하 | > 0.25 | CrUX·RUM **p75** | 3회 이상 **중앙값** |

세 줄을 외웁니다: **2.5초, 200밀리초, 0.1**. 이 숫자는 "권장 목표"가 아니라 판정 경계입니다. 그래서 이 책의 모든 표는 합격선 칸을 항상 같이 적고, 판정은 세 지표를 하나씩 따로 내립니다.

표의 오른쪽 두 칸이 **서로 다른 자**라는 점이 이 책의 출발점입니다. 같은 줄에 있어도 값의 뜻과 재는 방법이 다릅니다.

- **필드 판정값(p75)**: 실제 방문 기록의 75번째 백분위. CrUX(공식 필드 데이터)나 자체 RUM에서 읽습니다. 공식 판정은 이 값으로 합니다(1.2).
- **랩 확인값(중앙값)**: 같은 조건에서 3회 이상 돌린 실행값의 중앙값. 방문자가 아니라 실행이 표본이므로 **분위수(p75)를 쓸 수 없습니다**. "내 환경에서 이 페이지가 이 정도"라는 뜻입니다.
- LCP와 CLS는 화면에 그려지는 값이라 랩(Lighthouse)에서도 직접 잽니다. 다만 랩 값은 필드 p75가 아닙니다.
- INP는 **사용자가 실제로 상호작용해야** 측정됩니다. 랩 도구는 클릭을 하지 않으므로, 랩에서는 TBT(Total Blocking Time)와 실제 클릭 한 번의 응답 지연(Event Timing)을 **대리 지표**로만 씁니다. 이 둘은 필드 INP가 아니며, 필드 INP는 CrUX나 자체 RUM의 p75로만 판정합니다.
- **TBT는 3회 중앙값, 편차 큼**을 함께 적습니다. 같은 픽스처에서도 회차 값이 20ms 안팎(고친 판은 45ms) 흔들리므로(2.9), 한 회차 값이나 작은 차이로 우열을 판정하지 않습니다.
- **랩 클릭 응답 지연의 유효 회차 기준**: 3회 측정 중 **최소 2회 이상**에 Event Timing의 `click` 항목이 기록돼야 유효한 측정으로 봅니다. 기록이 없는 회차(계측 미기록)는 값에 넣지 않으며, 유효 회차가 2회보다 적으면(예: 3회 중 1회만 기록) 그 값으로 중앙값을 내거나 통과·실패 판정을 하지 않고 **`보류`**로 적습니다. `measure_inp.cjs`(5.4)도 유효·미기록 회차 수를 출력하고, 유효 회차가 2회 미만이면 중앙값 대신 `보류`를 출력합니다.

## 1.2 왜 75백분위(p75)인가

공식 판정은 **페이지 방문의 75번째 백분위**가 위 표의 "좋음" 경계 안에 있는지로 합니다(사양: Chrome UX Report 보고서의 페이지·출처별 평가 — https://developer.chrome.com/docs/crux/methodology, 2026-12-18 확인). 방문 4번 중 1번보다 드문 느린 경험은 좋음 판정에서 허용된다는 뜻이기도 하고, 동시에 **방문 4번 중 1번 꼴로 느리면 불합격**이라는 뜻이기도 합니다.

랩 측정에는 방문자가 없으므로 분위수를 쓸 수 없습니다. 실행 3회는 방문 3건이 아니라 "같은 조건의 시도 3번"이므로, 3회를 늘어놓고 75번째 백분위를 말할 수 없습니다. 그래서 랩에서는 **같은 조건에서 3회 이상 측정한 뒤 지표별 중앙값**을 씁니다. 2장에서 이 원칙을 정확히 세웁니다.

두 값을 구분하는 규칙 세 줄을 고정합니다.

1. **이름을 붙여 쓴다.** 랩은 `랩 3회 중앙값`, 필드는 `필드 p75`로 적습니다. 표의 칸 이름도 "랩 중앙값"과 "필드 p75"를 따로 둡니다.
2. **한 칸에 섞지 않는다.** `p75(랩: 3회 중앙값)`처럼 p75와 중앙값을 한 표기에 겹쳐 쓰지 않습니다. 랩에는 p75가 없습니다.
3. **결론의 근거를 밝힌다.** "합격"이라고 쓸 때 그 근거가 필드 p75인지 랩 중앙값인지 문장에 적습니다. 공식 판정의 기준은 필드 p75이고, 랩 중앙값은 원인을 찾고 고친 뒤 확인하는 값입니다.

랩 중앙값은 "내 컴퓨터에서 이 페이지가 이 정도"라는 뜻이고, p75는 "실제 사용자들의 75%가 이 정도 이하의 경험을 했다"는 뜻입니다. 랩 중앙값이 합격선 안이어도 필드 p75가 넘을 수 있고(10.4), 그 반대도 가능합니다.

## 1.3 성능 점수 하나로 판정할 수 없는 이유

Lighthouse는 지표들을 하나의 숫자(0~100)로 합쳐 보여 줍니다. 편하지만 함정이 있습니다. Lighthouse 12의 성능 점수 가중치는 다음과 같습니다(사양: Lighthouse 성능 점수 문서 — https://developer.chrome.com/docs/lighthouse/performance/performance-scoring, 2026-12-18 확인).

| 항목 | 가중치 |
|---|---:|
| TBT | 30% |
| LCP | 25% |
| CLS | 25% |
| FCP | 10% |
| Speed Index | 10% |

TBT가 가장 큰 비중을 차지하므로, **TBT가 좋으면 LCP·CLS가 나빠도 점수가 80점대로 버틸 수** 있습니다. 이 책의 결함 판 실측이 정확히 그런 경우입니다.

다음 표는 결함 판 `slow.html`을 Lighthouse로 3회 측정한 **랩 실측**입니다(필드 p75가 아닙니다).

| 회차 | 랩 LCP | 랩 TBT | 랩 CLS | 랩 FCP | 성능 점수 | 랩 지표별 판정 |
|---|---:|---:|---:|---:|---:|---|
| 1 | 3,753ms | 73ms | 0.1385 | 700ms | **83** | 랩 LCP·CLS 미달 |
| 2 | 3,753ms | 53ms | 0.1385 | 667ms | **84** | 랩 LCP·CLS 미달 |
| 3 | 3,754ms | 72ms | 0.1385 | 618ms | **83** | 랩 LCP·CLS 미달 |
| **중앙값** | **3,753ms** | **72ms** | **0.1385** | **667ms** | **83** | **랩 LCP·CLS 미달** |

83~84점은 주황(보통)으로 보이지만, **랩에서 잰 LCP·CLS가 랩 합격선을 넘은 페이지**입니다. 반대로 랩 점수 79여라도 랩에서 잰 지표가 모두 좋음 경계 안이면 랩 점검은 통과입니다. 다만 **랩 점검 통과는 CWV 판정이 아닙니다** — 공식 CWV 판정은 실제 사용자 필드 p75로 따로 내립니다. 그래서 판정 규칙은 랩 점검과 필드 CWV를 나눠 이렇게 고정합니다.

> **판정 규칙 3줄**
> 1. **랩 점검**: 랩에서 잰 LCP·CLS 중앙값(과 TBT)을 각각 합격선과 비교해 `랩 통과`/`랩 점검 미달`로 적는다. 랩에는 INP가 없으므로 TBT와 랩 클릭 응답 지연은 대리 지표로만 적는다. 랩 클릭 응답 지연은 3회 중 유효 2회 이상일 때만 중앙값·판정을 내고, 유효 회차가 2회 미만이면 `보류`로 적는다.
> 2. **필드 CWV 판정**: 필드(CrUX·RUM)의 LCP·INP·CLS **p75** 세 값을 각각 합격선과 비교해 통과/실패를 적는다. 하나라도 실패면 페이지의 CWV 판정은 **"CWV 미달"**이다. 종합 점수는 참고값으로만 괄호에 적고, 랩 수치만으로 CWV 통과/미달을 적지 않는다.
> 3. "개선 필요" 구간도 실패로 처리한다. 회귀 게이트(7장)는 랩에서 "개선 필요"부터 문을 닫는다.

랩 점검과 필드 CWV 판정은 따로 적습니다. 필드 p75 세 값 중 하나라도 없으면 CWV 판정은 `미측정/보류`로 두며, 랩 수치(중앙값·랩 클릭 응답 지연)만으로 CWV 통과라고 적지 않습니다.

## 1.4 측정 단위와 표기 규칙

숫자를 적을 때는 단위와 자릿수를 맞춥니다. 자릿수가 틀리면 비교가 흔들립니다.

| 항목 | 표기 | 예 |
|---|---|---|
| 시간 | 밀리초(ms), 정수 반올림. 1,000ms 이상은 `3,753ms` | `3,753ms` |
| CLS | 소수점 **넷째 자리까지**. 0은 `0.0000` | `0.1385` |
| 전송량 | 바이트(B) 정수. KiB는 괄호 병기 | `607,972B (593.7KiB)` |
| 점수 | 0~100 정수. 중앙값 표시 | `83` |
| 백분위 | `p75`처럼 소문자 p + 숫자 | `p75` |
| 값의 출처 | 랩은 `랩 3회 중앙값`, 필드는 `필드 p75`로 앞에 붙인다 | `랩 3,753ms` · `필드 p75 3.4s` |

CLS를 넷째 자리까지 적는 이유는, 작은 shift가 여럿 쌓여 합격선 0.1을 넘는 경우가 많기 때문입니다. `0.1`과 `0.10`과 `0.1000`을 섞으면 "0.1 초과인가"가 헷갈립니다. 합격선과 같으면 합격(≤ 0.1)이므로, 표에서는 항상 `0.1000`을 경계로 적을 수 있습니다.

## 1.5 실측을 신뢰하게 만드는 세 가지 조건

같은 페이지도 측정 조건이 다르면 숫자가 달라집니다. 그래서 이 책은 모든 수치에 세 가지를 붙입니다.

1. **도구·버전**: 예) Lighthouse 12.8.2, `@lhci/cli` 0.14.0, Chrome for Testing 159.0.8154.6.
2. **조건**: 예) 모바일 기본값(412×823 CSS px, DPR 1.75), 시뮬레이션 스로틀(RTT 150ms, 1,638.4kbps), CPU 4배 감속.
3. **회차와 집계**: 예) 3회 측정, 지표별 중앙값.

이 세 가지 중 하나라도 빠진 숫자는 이 책에서 인용하지 않습니다. 같은 이유로 1~7호나 다른 자료의 수치를 가져와 비교하지 않고, 8호 본문의 판정·비교용 핵심 수치는 자체 픽스처 실측으로 얻은 값입니다. 다만 3.7·4.6·5.6·6.5의 참고 사례는 실제 측정값이 아니라 규모·비율을 설명하기 위한 **공개 출간용 일반화 합성 예시**이며, 판정용 실측과 구분해 표기합니다.

## 1.6 페이지가 서빙되는 조건도 함께 적는다

성능은 코드만의 함수가 아닙니다. 서버 응답(TTFB), 캐시 정책, 압축(brotli·gzip), HTTP 버전, CDN 유무가 절반을 좌우합니다. 우리 로컬 픽스처는 `127.0.0.1`의 정적 서버라 TTFB가 450ms 안팎으로 일정하게 나옵니다(시뮬레이션 스로틀에 포함된 값). 운영 사이트는 이 값이 훨씬 들쭉날쭉할 수 있으므로, 운영에서 잴 때는 **TTFB를 따로 기록**합니다.

| 조건 항목 | 이 책의 로컬 실측에서 고정한 값 |
|---|---|
| 프로토콜 | HTTP/1.1 (로컬 정적 서버) |
| 압축 | 없음(텍스트 수 KB라 효과는 참고용) |
| 캐시 | 회차마다 새 프로필, 캐시 비움(콜드 방문) |
| 서버 지연 | `127.0.0.1` 즉답 |
| 스로틀 | Lighthouse 시뮬레이션(모바일) |

## 1.7 점수 83이 어떻게 나왔는가 — 가중치를 거꾸로 따라가 보기

결함 판 `slow.html`의 성능 점수는 83이었습니다. 어느 항목 때문에 그렇게 나왔는지 보면, 점수라는 숫자가 왜 판정에 쓸 수 없는지가 분명해집니다.

| 항목 | 가중치 | 결함 판 실측(중앙값) | 등급 | 항목 점수(개략) |
|---|---:|---|---|---|
| TBT | 30% | 72ms | 좋음(≤ 200ms) | 높음(거의 1.0) |
| LCP | 25% | 3,753ms | 개선 필요(2,500~4,000ms) | 낮음(가까운 0.3~0.5) |
| CLS | 25% | 0.1385 | 개선 필요(0.1~0.25) | 중간(0.6안팎) |
| FCP | 10% | 667ms | 좋음 | 높음 |
| Speed Index | 10% | 884ms | 좋음 | 높음 |

- **가중치가 가장 큰 TBT가 좋음**이라, 나머지 둘이 둘 다 실패해도 점수는 80점대 안으로 버틴다.
- 반대로, LCP를 1,202ms로 고치고 CLS를 0으로 고치면(LCP·CLS 둘 다 좋음) 세 지표가 모두 좋음이고 점수는 100이 되었다.
- 점수는 항목 점수의 가중 평균이고, 항목 점수는 로그 정규 곡선으로 매겨집니다(사양: Lighthouse 점수 계산 문서 — https://developer.chrome.com/docs/lighthouse/performance/performance-scoring, 2026-12-18 확인). 그래서 “LCP 3,753ms인데 점수가 83” 같은 조합이 얼마든지 나옵니다.
- 상대 비교에는 점수가 편하지만(100 → 83), **합격 여부**는 반드시 지표별 합격선으로 판정합니다.

## 1.8 이 장의 행동 3가지

1. 합격선 표(2.5초·200ms·0.1)를 저장소 루트 `PERF_THRESHOLDS.md`에 붙인다.
2. 판정 규칙 3줄을 팀 문서에 적는다. "점수 몇 점 이상" 같은 한 줄 규칙은 지운다.
3. 모든 측정 기록에 도구·조건·회차·집계 네 칸을 반드시 채운다(양식은 부록 C).

---

# 2장 — 랩 측정 환경을 세운다

랩 측정은 "실험실"에서 같은 조건으로 반복해 재는 일입니다. 목표는 정확한 절댓값이 아니라 **같은 조건에서 비교할 수 있는 값**입니다. 이 장에서는 어떤 파일을 어디에 두고, 어떤 명령을 3번 돌려, 어떤 표로 합치는지 순서대로 세웁니다.

## 2.1 준비물과 버전 고정

| 항목 | 이 책의 실측 버전 | 비고 |
|---|---|---|
| Node.js | v20.18.1 | 20 LTS 이상 권장 |
| Lighthouse | **12.8.2** | npm CLI, devDependency로 고정 |
| `@lhci/cli` | **0.14.0** | 7장 CI 게이트에서 사용 |
| 브라우저 | Chrome for Testing **159.0.8154.6** (headless shell) | 시스템 Chrome도 가능하나 버전 차이를 기록 |
| Playwright | 1.65.2 | 5장 클릭 지연 실측에 사용 |
| 로컬 서버 | Python 3 `http.server` | `127.0.0.1:8765` |

버전을 고정하는 이유는 재현성입니다. Lighthouse는 버전마다 지표 계산·감사 항목이 조금씩 바뀝니다. 그러니 `package.json`에 버전을 못 박고 잠금 파일을 커밋합니다.

```json
{
  "name": "perf-lab",
  "private": true,
  "devDependencies": {
    "@lhci/cli": "0.14.0",
    "lighthouse": "12.8.2"
  },
  "scripts": {
    "gate": "lhci autorun --config=./lighthouserc.js"
  }
}
```

설치는 `npm install` 한 번이면 됩니다. 브라우저가 없다면 Chrome 또는 Chromium을 설치하고, 경로가 기본값이 아닐 때만 `CHROME_PATH` 환경변수로 알려 줍니다.

## 2.2 폴더 구조

```
perf-lab/
├─ package.json          # lighthouse 12.8.2 · @lhci/cli 0.14.0 고정
├─ lighthouserc.js       # CI 게이트 설정 (7장, 부록 A)
├─ run_lh.sh             # 3회 측정 스크립트
├─ lh-report.mjs         # JSON → 중앙값 표
├─ measure_inp.cjs       # 클릭 상호작용 실측 (5장)
├─ site/
│  ├─ slow.html          # 결함 판 픽스처 (부록 B)
│  ├─ fast.html          # 고친 판 픽스처 (부록 B)
│  ├─ hero.png           # 605,537B — 압축 안 한 대표 이미지
│  ├─ hero-fast.png      # 101,372B — 줄인 대표 이미지
│  ├─ fonts/display.woff2
│  └─ exp/               # 원인별 실험 픽스처 (4장)
└─ results/              # 회차별 JSON · 표 (커밋함)
```

`results/`를 커밋하는 이유는, 나중에 수치가 바뀌었을 때 "어느 회차에서 바뀌었나"를 원자료로 확인하기 위해서입니다. JSON 한 개가 200KB 안팎이라 6회면 1.2MB 정도로 감당할 만합니다. 오래된 원자료는 압축하거나 요약 표만 남겨도 됩니다.

**바이너리 에셋은 이 원고 저장소에 없습니다.** `site/hero.png`·`site/hero-fast.png`·`site/fonts/display.woff2`는 원고에 첨부하지 않았으므로, 독자는 **부록 B.0의 합성 대체 에셋 생성 명령**으로 같은 크기(1200×800·600×400 PNG, 로컬 글꼴 WOFF2)의 파일을 새로 만들어 씁니다. **다른 대체 에셋을 쓰면 바이트 수와 LCP·FCP 수치가 본문 측정값과 달라지며, 그 대체 실행 결과를 본문 수치처럼 인용하지 않습니다.** 실습 에셋의 출처·이용 조건과 대체/미재현 범위는 부록 **B.0.1**에 정리했습니다.

## 2.3 로컬 서버 띄우기

Lighthouse는 `file://`보다 `http://` 대상에서 안정적으로 동작합니다. 픽스처 폴더에서 정적 서버를 띄웁니다.

```bash
# 터미널 A — 정적 서버 (실측하는 동안 켜 둔다)
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

응답을 확인한 뒤 측정합니다.

```bash
curl -s -o /dev/null -w "%{http_code} %{size_download}B\n" http://127.0.0.1:8765/slow.html
# 200 2057B
```

`2057B`는 부록 B.1의 `slow.html` 전문 그대로일 때의 크기입니다. 이미지·폰트 에셋은 부록 B.0에서 만들며, **다른 대체 이미지(다른 바이트 크기)를 쓰면 2.7·3.3·3.4의 전송량·LCP 수치는 재현되지 않습니다.**

4장의 웹폰트 실험처럼 **응답 지연**을 흉내 내야 할 때는 `?delay=밀리초`를 처리하는 작은 서버를 씁니다.

```python
#!/usr/bin/env python3
"""serve.py — 정적 서버에 ?delay=밀리초 응답 지연을 더한다."""
import os, sys, time, urllib.parse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        if "delay" in q:
            try:
                time.sleep(max(0, int(q["delay"][0])) / 1000.0)
            except ValueError:
                pass
        super().do_GET()
    def log_message(self, *a):
        pass

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8765), Handler).serve_forever()
```

## 2.4 Lighthouse CLI 명령과 플래그

최소 명령은 한 줄입니다.

```bash
npx lighthouse http://127.0.0.1:8765/slow.html \
  --only-categories=performance \
  --output=json --output-path=./results/slow/run1.json \
  --chrome-flags="--headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage" \
  --quiet
```

| 플래그 | 의미 | 이 책의 값 |
|---|---|---|
| `--only-categories=performance` | 성능 카테고리만 계산(빠름) | performance |
| `--output=json` | 기계가 읽을 JSON으로 저장 | json |
| `--output-path` | 회차별 파일 경로 | `results/<라벨>/runN.json` |
| `--chrome-flags` | headless·컨테이너용 브라우저 인자 | `--headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage` |
| `--preset=desktop` | 데스크톱 프리셋(기본은 모바일) | 이 책은 기본값(모바일) |
| `--form-factor=mobile` | 모바일 명시 | 기본값과 같음 |
| `--throttling-method=simulate` | 시뮬레이션 스로틀(기본) | simulate |
| `--quiet` | 진행 로그 억제 | 사용 |

**모바일 기본값이 무엇을 하는가.** Lighthouse 12의 모바일 설정은 화면 폭 412 CSS px, 높이 823, DPR 1.75를 흉내 내고, 네트워크는 RTT 150ms·다운로드 1,638.4kbps·업로드 675kbps로 **시뮬레이션**하며, CPU는 4배 감속합니다. 시뮬레이션(simulate)은 실제 관측한 타임라인에 네트워크 모델을 씌워 지표를 계산하는 방식이고, 적용형(`--throttling-method=devtools`)은 실제로 제한된 회선으로 요청을 보냅니다. CI에서는 속도와 안정성 때문에 simulate를 씁니다. 같은 페이지라도 두 방식의 숫자는 다르므로, 한 보고서 안에서 섞지 않습니다.

## 2.5 3회 측정 스크립트

같은 URL을 N회 돌려 JSON으로 남기는 스크립트입니다. 회차마다 브라우저가 새로 뜨므로 앞 회차의 캐시가 다음 회차에 새지 않습니다.

```bash
#!/usr/bin/env bash
# run_lh.sh — Lighthouse 12.8.2 CLI 로 한 URL 을 N회 측정한다.
# 사용법: ./run_lh.sh <라벨> <URL> [회차수]
set -u

if [ "$#" -lt 2 ]; then
  echo "usage: ./run_lh.sh <label> <url> [runs]" >&2
  exit 2
fi
LABEL="$1"; URL="$2"; N="${3:-3}"
case "$LABEL" in ""|*/*|.|..) echo "invalid label: $LABEL" >&2; exit 2 ;; esac
# 회차 수는 1 이상의 정수만 받는다. 0·-1·abc 를 그대로 두면 측정 루프가 조용히
# 0회만 돌고도 "실패 0건"으로 끝나, 재지 않은 것을 성공으로 보고한다.
case "$N" in
  ''|*[!0-9]*) echo "invalid runs: $N (1 이상의 정수)" >&2; exit 2 ;;
esac
if [ "$N" -lt 1 ]; then
  echo "invalid runs: $N (1 이상의 정수)" >&2; exit 2
fi
HERE="$(cd "$(dirname "$0")" && pwd)"
OUTROOT="$HERE/results"
OUTDIR="$OUTROOT/$LABEL"

# 이전 회차 파일을 새 결과로 오인하지 않는다: 실행 전에 이 라벨의 출력만 비운다.
# 지우기·만들기 중 하나라도 실패하면 측정을 시작하지 않는다. 삭제가 실패해 옛
# runN.json 이 남은 채 npx 가 0으로 끝나면, 그 옛 파일을 새 결과로 읽게 된다.
mkdir -p -- "$OUTROOT" || { echo "출력 상위 폴더 생성 실패: $OUTROOT" >&2; exit 1; }
if [ -e "$OUTDIR" ] && ! rm -rf -- "$OUTDIR"; then
  echo "출력 폴더 정리 실패: $OUTDIR — 이전 회차 파일이 남아 있어 중단합니다." >&2
  exit 1
fi
mkdir -p -- "$OUTDIR" || { echo "출력 폴더 생성 실패: $OUTDIR" >&2; exit 1; }
if [ -n "$(ls -A -- "$OUTDIR" 2>/dev/null)" ]; then
  echo "출력 폴더가 비어 있지 않습니다: $OUTDIR — 이전 파일과 섞이므로 중단합니다." >&2
  exit 1
fi

failed=()
for i in $(seq 1 "$N"); do
  out="$OUTDIR/run$i.json"
  # 실행 종료 코드를 버리지 않는다(|| true 금지): 실패를 성공처럼 보고하지 않는다.
  npx lighthouse "$URL" \
    --only-categories=performance \
    --output=json --output-path="$out" \
    --chrome-flags="--headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage" \
    --quiet >/dev/null 2>&1
  code=$?

  if [ "$code" -ne 0 ]; then
    echo "run$i: 실행 실패 (종료 코드 $code)" >&2
    failed+=("run$i(exit=$code)")
    continue
  fi
  if [ ! -s "$out" ]; then
    echo "run$i: 결과 파일 없음 ($out)" >&2
    failed+=("run$i(파일 없음)")
    continue
  fi
  # 결과 파일이 JSON 으로 읽히는지, runtimeError 가 없는지 함께 검사한다.
  check="$(node -e '
    const fs = require("node:fs");
    try {
      const d = JSON.parse(fs.readFileSync(process.argv[1], "utf8"));
      if (!d || typeof d !== "object") { console.log("invalid JSON"); process.exit(0); }
      if (d.runtimeError) { console.log("runtimeError: " + (d.runtimeError.code || d.runtimeError.message || "unknown")); process.exit(0); }
      console.log("ok");
    } catch (e) { console.log("invalid JSON"); }
  ' "$out" 2>/dev/null)"
  if [ "$check" != "ok" ]; then
    echo "run$i: $check" >&2
    failed+=("run$i($check)")
  fi
done

if [ "${#failed[@]}" -gt 0 ]; then
  echo "$LABEL: ${#failed[@]}/$N 실패 — ${failed[*]}" >&2
  echo "경고: 실패 회차가 있습니다. 2.10의 runtimeError 확인 순서를 보세요." >&2
  exit 1
fi
echo "$LABEL: $N runs -> $OUTDIR (실행 코드 0 · JSON 유효 · runtimeError 0건)"
```

실행은 두 번입니다.

```bash
./run_lh.sh slow http://127.0.0.1:8765/slow.html 3
./run_lh.sh fast http://127.0.0.1:8765/fast.html 3
# slow: 3 runs -> /…/results/slow (실행 코드 0 · JSON 유효 · runtimeError 0건)
# fast: 3 runs -> /…/results/fast (실행 코드 0 · JSON 유효 · runtimeError 0건)
```

**실패를 숨기지 않는 일곱 가지 검사.** 시작할 때 ① 출력 상위 폴더 생성 ② 이전 `results/<라벨>/` 삭제 성공 ③ 새 폴더가 비어 있음 — 중 하나라도 실패하면 측정을 시작하지 않고 종료 코드 1로 끝냅니다. 삭제가 실패해 옛 `runN.json`이 남은 채 도구가 종료 코드 0을 내면, 옛 파일을 새 결과로 읽게 되기 때문입니다. 회차마다는 ④ `npx lighthouse` 종료 코드 0 ⑤ 기대한 `runN.json` 파일이 비어 있지 않게 존재 ⑥ JSON 파싱 성공 ⑦ `runtimeError` 없음 — 을 확인합니다. 하나라도 어긋나면 실패한 회차와 사유를 stderr에 적고 전체를 종료 코드 1로 끝냅니다. 회차 수는 1 이상의 정수(`^[1-9][0-9]*$`)만 받고, `0`·`-1`·`abc`는 측정 전에 사용법 오류(종료 코드 2)로 거절합니다.

이 검사들은 이 책에서 `npx lighthouse` 자리에 시험용 대역 명령을 두고 스크립트를 그대로 실행해 확인했습니다(2026-12-18, bash).

| 시험한 경우 | 심은 상황 | 실제 결과 |
|---|---|---|
| 정상 | 유효 JSON 3개, 종료 코드 0 | exit 0 — `slow: 3 runs -> …/results/slow (실행 코드 0 · JSON 유효 · runtimeError 0건)` |
| 실행 실패 | `npx` 종료 코드 127 | exit 1 — `run1: 실행 실패 (종료 코드 127)` 3회, `slow: 3/3 실패 — run1(exit=127) run2(exit=127) run3(exit=127)` |
| 파일 누락 | 종료 코드 0인데 파일 없음 | exit 1 — `run1: 결과 파일 없음 (…)` |
| JSON 손상 | 깨진 JSON | exit 1 — `run1: invalid JSON` |
| 측정 오류 | `runtimeError`가 든 JSON | exit 1 — `run1: runtimeError: NO_FCP` |
| 이전 회차 파일 방지 | 지난 `run1.json`을 남긴 채 `npx` 실패(127) | exit 1 — 시작할 때 디렉터리를 비워 이전 파일을 새 결과로 쓰지 않음 |
| 정리 실패 | `results/`를 쓰기 금지로 두어 삭제 실패 | exit 1 — `출력 폴더 정리 실패: …/results/slow — 이전 회차 파일이 남아 있어 중단합니다.` (측정 0회 실행) |
| 잘못된 회차 수 | `0` · `-1` · `abc` | exit 2 — `invalid runs: 0 (1 이상의 정수)` 등 3건 모두 거절 |

> **정리 실패가 왜 치명적인가(실측).** 수정 전 판본은 `results/`가 쓰기 금지된 상태에서 삭제가 실패해도 `mkdir -p`가 성공해 그대로 진행했고, 도구가 새 파일 없이 종료 코드 0을 내자 **남아 있던 옛 `run1.json`을 읽고 `slow: 1 runs -> … (실행 코드 0 · JSON 유효 · runtimeError 0건)`로 exit 0**을 냈습니다. 같은 조건에서 지금 판본은 exit 1로 멈춥니다. 회차 수도 마찬가지로, 수정 전 판본은 `0`·`-1`·`abc`에서 모두 `slow: 0 runs …`로 exit 0이었습니다.

**회차마다 새 프로세스인지 확인하라.** `run_lh.sh`는 매 회차 `npx lighthouse`를 새로 실행합니다. `@lhci/cli`의 `numberOfRuns`도 회차마다 새 탐색을 하지만, 수동 반복은 브라우저 프로세스 자체를 새로 띄우므로 캐시·메모리 상태가 더 깨끗합니다. 반대로 같은 브라우저에서 새로고침만 반복하면 두 번째 회차부터 캐시 적중으로 LCP가 좋아 보이는 함정이 생깁니다.

## 2.6 JSON에서 중앙값 표를 만든다

6개 파일을 손으로 열지 않습니다. `lh-report.mjs`가 회차 표와 중앙값을 만듭니다.

```js
// lh-report.mjs — 같은 URL을 N회 측정한 Lighthouse JSON 에서 중앙값 표를 만든다.
// 사용법: node lh-report.mjs results/slow
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const dir = process.argv[2];
if (!dir) {
  console.error('usage: node lh-report.mjs <dir-of-lhr-json>');
  process.exit(2);
}

const files = readdirSync(dir).filter((f) => f.endsWith('.json')).sort();
const rows = files.map((f) => {
  const d = JSON.parse(readFileSync(join(dir, f), 'utf8'));
  const a = d.audits ?? {};
  // 측정 실패 회차(서버 다운, URL 오타)는 audits 가 비고 runtimeError 가 붙는다
  const failed = Boolean(d.runtimeError);
  const lcpEl = a['largest-contentful-paint-element']?.details?.items ?? [];
  const phases = {};
  for (const item of lcpEl.at(-1)?.items ?? []) phases[item.phase] = item.timing;
  // 폴백(Lighthouse 12.8.1+/13): largest-contentful-paint-element가 없으면 lcp-breakdown-insight의 subpart/duration에서 읽는다
  // 이 값은 스로틀 없는 '관측'값이라, LCP 칸의 '시뮬레이션' 값과 구간 합이 맞지 않는다 → 표에 표시한다
  let observedPhases = false;
  if (!Object.keys(phases).length) {
    const subparts = { timeToFirstByte: 'TTFB', resourceLoadDelay: 'Load Delay', resourceLoadDuration: 'Load Time', elementRenderDelay: 'Render Delay' };
    for (const it of (a['lcp-breakdown-insight']?.details?.items ?? []).flatMap((t) => t.items ?? [])) {
      if (subparts[it.subpart]) {
        phases[subparts[it.subpart]] = it.duration;
        observedPhases = true;
      }
    }
  }
  const shifts = a['layout-shifts']?.details?.items ?? [];
  const summary = a['resource-summary']?.details?.items ?? [];
  const byType = Object.fromEntries(summary.map((s) => [s.resourceType, s.transferSize]));
  const hasSummary = summary.length > 0;
  return {
    file: f,
    failed,
    observedPhases,
    score: d.categories?.performance?.score != null ? d.categories.performance.score * 100 : null,
    lcp: a['largest-contentful-paint']?.numericValue ?? null,
    fcp: a['first-contentful-paint']?.numericValue ?? null,
    tbt: a['total-blocking-time']?.numericValue ?? null,
    cls: a['cumulative-layout-shift']?.numericValue ?? null,
    ttfb: phases.TTFB ?? null,
    loadDelay: phases['Load Delay'] ?? null,
    loadTime: phases['Load Time'] ?? null,
    renderDelay: phases['Render Delay'] ?? null,
    bytes: a['total-byte-weight']?.numericValue ?? null,
    imageBytes: hasSummary ? byType.image ?? 0 : null, // 실패 회차는 0이 아니라 '없음'
    scriptBytes: hasSummary ? byType.script ?? 0 : null,
    shiftNodes: shifts.map((s) => s.node?.selector ?? '?'),
  };
});

const median = (xs) => {
  const v = xs.filter((x) => typeof x === 'number').sort((a, b) => a - b);
  if (!v.length) return null;
  const m = Math.floor(v.length / 2);
  return v.length % 2 ? v[m] : (v[m - 1] + v[m]) / 2;
};
const keys = ['score', 'lcp', 'fcp', 'tbt', 'cls', 'ttfb', 'loadDelay', 'loadTime', 'renderDelay', 'bytes', 'imageBytes', 'scriptBytes'];
const med = Object.fromEntries(keys.map((k) => [k, median(rows.map((r) => r[k]))]));
// null(실패 회차·감사 없음)과 0을 구분한다. undefined.toFixed() 로 죽지 않게 x == null 을 먼저 본다
const fmt = (k, x) => (x == null || Number.isNaN(x) ? '-' : k === 'cls' ? x.toFixed(4) : k === 'score' ? String(Math.round(x)) : Math.round(x).toLocaleString('en-US'));

const failedRows = rows.filter((r) => r.failed);
const observed = rows.some((r) => r.observedPhases);
const suffix = observed ? '(관측·스로틀 없음)' : '';

if (failedRows.length) {
  console.error(`⚠ 실패 회차 ${failedRows.length}/${rows.length}건: ${failedRows.map((r) => r.file).join(', ')}`);
  console.error('  runtimeError를 확인하세요(2.10). 표에서는 FAILED로 표시합니다.');
}
if (observed) {
  console.error('⚠ largest-contentful-paint-element가 없어 lcp-breakdown-insight(관측·스로틀 없음)로 4구간을 채웠습니다.');
  console.error('  4구간은 스로틀 없는 관측값이고 LCP 칸은 시뮬레이션 값이라, 한 행에서 합이 맞지 않습니다.');
}

console.log(`| 회차 | 점수 | LCP(ms) | FCP(ms) | TBT(ms) | CLS | TTFB${suffix} | Load Delay${suffix} | Load Time${suffix} | Render Delay${suffix} | 전송(B) |`);
console.log('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|');
for (const r of rows) {
  const mark = r.failed ? ' **FAILED**' : '';
  console.log(`| ${r.file}${mark} | ${fmt('score', r.score)} | ${fmt('lcp', r.lcp)} | ${fmt('fcp', r.fcp)} | ${fmt('tbt', r.tbt)} | ${fmt('cls', r.cls)} | ${fmt('ttfb', r.ttfb)} | ${fmt('loadDelay', r.loadDelay)} | ${fmt('loadTime', r.loadTime)} | ${fmt('renderDelay', r.renderDelay)} | ${fmt('bytes', r.bytes)} |`);
}
console.log(`| **중앙값** | **${fmt('score', med.score)}** | **${fmt('lcp', med.lcp)}** | **${fmt('fcp', med.fcp)}** | **${fmt('tbt', med.tbt)}** | **${fmt('cls', med.cls)}** | ${fmt('ttfb', med.ttfb)} | ${fmt('loadDelay', med.loadDelay)} | ${fmt('loadTime', med.loadTime)} | ${fmt('renderDelay', med.renderDelay)} | ${fmt('bytes', med.bytes)} |`);
console.log('\nCLS 원인 요소:', [...new Set(rows.flatMap((r) => r.shiftNodes))].join(', ') || '없음');
console.log('리소스(중앙값 B):', JSON.stringify({ total: med.bytes, image: med.imageBytes, script: med.scriptBytes }));
process.exitCode = failedRows.length ? 1 : 0;

```

이 스크립트는 지표 중앙값과 함께 **LCP 4구간**(TTFB·Load Delay·Load Time·Render Delay)과 **CLS 원인 요소**, **리소스 유형별 전송량**까지 뽑습니다. 3장·4장·6장에서 바로 쓰는 값들입니다. Lighthouse 12.8.1 이상·13에서는 옛 `largest-contentful-paint-element` 감사가 없어질 수 있어, 그 경우 `lcp-breakdown-insight`의 `subpart`/`duration` 키에서 4구간을 읽는 폴백을 넣었습니다(12.8.2의 두 감사가 모두 있는 환경에서는 기존 `largest-contentful-paint-element` 값을 먼저 씁니다).

- **실패 회차**(서버 다운, URL 오타 → `runtimeError`)는 표에 `**FAILED**`로 표시하고, stderr에 몇 건이 실패했는지 출력하며 종료 코드 1로 끝냅니다. 2.10이 안내하는 `FAILED_DOCUMENT_REQUEST` 상황에서 스택트레이스 대신 표를 보게 됩니다.
- **폴백을 쓸 때**는 4구간 열 제목에 `(관측·스로틀 없음)`이 붙고 경고가 나옵니다. 폴백값은 스로틀 없는 관측값이고 LCP 칸은 시뮬레이션 값이라, 한 행에서 네 구간의 합과 LCP가 크게 다를 수 있기 때문입니다.

## 2.7 이 책의 실측 결과 — 결함 판

`node lh-report.mjs results/slow`의 출력입니다(2026-12-18, 로컬). 이 표의 TBT 열은 **3회 중앙값, 편차 큼**(run1~3: 73·53·72ms)이라는 점을 함께 읽습니다.

| 회차 | 점수 | LCP(ms) | FCP(ms) | TBT(ms) | CLS | TTFB | Load Delay | Load Time | Render Delay | 전송(B) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run1 | 83 | 3,753 | 700 | 73 | 0.1385 | 452 | 802 | 136 | 2,364 | 607,972 |
| run2 | 84 | 3,753 | 667 | 53 | 0.1385 | 451 | 1,214 | 146 | 1,941 | 607,972 |
| run3 | 83 | 3,754 | 618 | 72 | 0.1385 | 452 | 1,318 | 193 | 1,791 | 607,972 |
| **중앙값** | **83** | **3,753** | **667** | **72** | **0.1385** | 452 | 1,214 | 146 | 1,941 | 607,972 |

> **각주 — 정수 표기의 합.** 각 구간을 정수로 반올림한 값의 합(452 + 802 + 136 + 2,364 = 3,754)이 LCP 칸(3,753)과 1ms 다른 것은 반올림 차이입니다. 소수 표기 합(run1: 451.7 + 802.1 + 135.5 + 2,364.1 = 3,753.4)을 반올림하면 3,753입니다(3.3 표). 한 가지 더: 중앙값 행은 **구간별 중앙값을 따로 구한 값**이라, 네 구간 중앙값의 합이 LCP 중앙값과 0.5~1.2ms 다를 수 있습니다(3.3: 3,752.9 vs 3,753.4, 3.4: 1,202.9 vs 1,201.7). 행마다 중앙값이 되는 회차가 다를 수 있기 때문입니다.

- CLS 원인 요소: `body > div#cards`
- 리소스: total 607,972B, image 605,727B, script 0B
- TBT는 **3회 중앙값, 편차 큼**: run1~3이 73·53·72ms(중앙값 72ms)로 20ms 차이가 났고, 고친 판도 4·28·49ms로 45ms 차이가 났습니다(2.8·2.9).

## 2.8 이 책의 실측 결과 — 고친 판

`node lh-report.mjs results/fast`의 출력입니다(같은 날, 같은 조건).

| 회차 | 점수 | LCP(ms) | FCP(ms) | TBT(ms) | CLS | TTFB | Load Delay | Load Time | Render Delay | 전송(B) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run1 | 100 | 1,201 | 610 | 4 | 0.0000 | 451 | 252 | 49 | 449 | 103,174 |
| run2 | 100 | 1,202 | 691 | 28 | 0.0000 | 451 | 0 | 17 | 734 | 103,174 |
| run3 | 100 | 1,204 | 613 | 49 | 0.0000 | 452 | 86 | 21 | 645 | 103,174 |
| **중앙값** | **100** | **1,202** | **613** | **28** | **0.0000** | 451 | 86 | 21 | 645 | 103,174 |

- CLS 원인 요소: 없음
- 리소스: total 103,174B, image 101,562B, script 0B

## 2.9 3회 중앙값 원칙이 필요한 이유

두 표에서 **흔들리는 지표**와 **흔들리지 않는 지표**가 갈립니다.

| 지표 | 결함 판 3회 | 흔들림 | 고친 판 3회 | 흔들림 |
|---|---|---|---|---|
| LCP | 3,753 · 3,753 · 3,754 | ±1ms 이내 | 1,201 · 1,202 · 1,204 | ±3ms 이내 |
| CLS | 0.1385 · 0.1385 · 0.1385 | 0 | 0 · 0 · 0 | 0 |
| TBT | 73 · 53 · 72 | 20ms | 4 · 28 · 49 | 45ms |

- LCP와 CLS는 같은 픽스처에서 거의 고정값이 나옵니다. 시뮬레이션 스로틀과 결정적 레이아웃 덕분입니다.
- TBT는 회차마다 흔들립니다. 고친 판은 4ms에서 49ms까지 12배 차이가 났습니다. **1회만 돌려 "TBT 4ms"라고 적으면 그 숫자는 우연**입니다. 반드시 3회 이상 돌리고 중앙값을 씁니다.
- 기본은 3회이고, 판정 경계 근처(TBT 150~300ms)라면 최소 5회는 돌리세요. 이 책의 3회 측정에서도 고친 판 run1의 TBT 4ms가 같은 판의 다른 회차(28·49ms)와 크게 달랐습니다.

## 2.10 측정 실패를 걸러내는 법

- **`runtimeError` 확인**: JSON에 `runtimeError`가 있으면 지표가 `null`입니다. 서버가 꺼졌거나 페이지가 안 열린 경우입니다(이 책도 첫 시도에서 서버가 내려가 회차 6개가 `FAILED_DOCUMENT_REQUEST`로 비어 있었습니다. 원인은 터미널 세션이 끝나며 서버가 같이 종료된 것이었습니다). 측정 전 `curl`로 200을 확인하고, 측정이 끝난 뒤 `runtimeError`가 없는지 봅니다.
- **`benchmarkIndex` 기록**: L1~L2의 환경 차이를 보여 주는 지수입니다. 이 책의 6회는 2,708~2,873 범위였습니다. 회차 간 값이 크게 다르면 기계 부하를 의심합니다.
- **페이지가 정말 내 픽스처인가**: LCP 요소 선택자(`body > img#hero`)와 전송량이 예상과 맞는지 확인합니다.

---

# 3장 — LCP: 가장 큰 요소가 언제 그려지는가

## 3.1 LCP가 재는 것

LCP(Largest Contentful Paint)는 **뷰포트 안에서 가장 큰 콘텐츠가 화면에 그려진 시각**입니다(사양: W3C Largest Contentful Paint API — https://w3c.github.io/largest-contentful-paint/, web.dev LCP 문서 — https://web.dev/articles/lcp, 2026-12-18 확인). 후보 요소는 다음과 같습니다.

- `<img>` 이미지
- SVG 안의 `<image>` 요소
- `<video>`의 포스터 이미지
- 텍스트 노드를 포함한 **`display: block` 계열 요소**(제목, 문단, 목록 등)
- 배경 이미지 등은 브라우저 구현에 따라 후보가 되므로, 실제 후보는 Lighthouse의 LCP 요소 판별 결과로 확인합니다(이 책의 판별 결과가 바로 그 확인입니다).

페이지가 로드되는 동안 더 큰 요소가 나타나면 후보가 바뀝니다. 사용자가 상호작용(탭·스크롤·키 입력)하면 그 순간의 후보로 LCP가 확정됩니다. 그래서 **LCP 요소는 "처음 보이는 것"이 아니라 "가장 크게 보이는 것"**입니다. 작은 로고가 먼저 떠도 LCP는 큰 대표 이미지를 기다립니다.

LCP를 한 줄로 줄이면 이렇게 됩니다.

> **LCP = TTFB + Load Delay + Load Time + Render Delay**

이 네 구간을 "LCP 4구간"이라 부릅니다. web.dev의 최적화 안내는 잘 최적화된 페이지의 구간별 권장 비중을 **TTFB 약 40%, Load Delay <10%, Load Time 약 40%, Render Delay <10%**로 제시합니다(사양: web.dev Optimize LCP, 2025-03-31 갱신 — https://web.dev/articles/optimize-lcp, 2026-12-18 확인). 이름에 "delay"가 붙은 두 구간(Load Delay·Render Delay)은 0에 가깝게 줄이는 것이 목표이고, 두 구간이 10%를 넘으면 먼저 확인합니다. 다만 원문도 이 비중은 엄격한 규칙이 아니라 가이드라인이며, LCP가 2.5초 안에 안정적으로 들어오면 비중 자체는 문제 삼지 않는다고 밝힙니다. 우리 실측에서 합격선을 넘길 때는 이 비중이 어긋난 구간부터, 합격선 안일 때는 절댓값이 남은 구간부터 봅니다.

## 3.2 LCP 요소를 찾는 법

### 랩에서 — Lighthouse JSON

Lighthouse는 `largest-contentful-paint-element` 감사 항목에 LCP 요소의 선택자·스니펫·크기와 4구간 표를 담습니다. 이 책의 결함 판은 이렇습니다.

| 항목 | 값 |
|---|---|
| 선택자 | `body > img#hero` |
| 스니펫 | `<img class="hero" id="hero" src="/hero.png?late=1" alt="대표 이미지" width="1200" height="800">` |
| 화면 상자 | 412 × 275 CSS px (y=176~451) |
| 4구간 | TTFB 451.7ms · Load Delay 802.1ms · Load Time 135.5ms · Render Delay 2,364.1ms (run1) |

`src` 끝의 `?late=1`이 힌트입니다. 원래 마크업의 `src="/hero.png"`가 아니라 **스크립트가 2.5초 뒤에 갈아 끼운 주소**입니다.

### 브라우저에서 — PerformanceObserver

필드(RUM)에서 같은 정보를 얻으려면 `largest-contentful-paint` 항목을 관찰합니다.

```js
new PerformanceObserver((list) => {
  const entries = list.getEntries();
  const last = entries[entries.length - 1];
  console.log('LCP', Math.round(last.startTime), last.element?.tagName, last.url ?? '');
}).observe({ type: 'largest-contentful-paint', buffered: true });
```

`last.url`이 비어 있으면 텍스트 요소가 LCP 요소라는 뜻이고, `element`는 그 DOM 노드입니다. 이 값은 10장의 필드 수집 스니펫으로 이어집니다.

## 3.3 결함 판의 4구간 분해

결함 판 `slow.html`의 3회 측정입니다(2장과 같은 실행).

| 회차 | TTFB | Load Delay | Load Time | Render Delay | LCP |
|---|---:|---:|---:|---:|---:|
| 1 | 451.7 (12%) | 802.1 (21%) | 135.5 (4%) | 2,364.1 (63%) | 3,753.4 |
| 2 | 451.3 (12%) | 1,214.1 (32%) | 146.4 (4%) | 1,940.7 (52%) | 3,752.6 |
| 3 | 452.1 (12%) | 1,317.6 (35%) | 193.1 (5%) | 1,791.5 (48%) | 3,754.2 |
| **중앙값** | **451.7** | **1,214.1** | **146.4** | **1,940.7** | **3,753.4** |

> **각주 — 4구간 숫자는 어느 단계의 값인가.** 이 표의 4구간은 Lighthouse 12.8.2 CLI를 시뮬레이션 스로틀(기본값)로 돌렸을 때 `largest-contentful-paint-element` 감사가 보고한 값입니다. 12.8.2는 4구간의 총합(LCP)에는 Lantern 시뮬레이션 값을 쓰지만, **구간을 나누는 방식**은 관측된 LCP 이미지 요청 시각에 '시뮬레이션 LCP ÷ 관측 LCP' 배율을 곱하는 것입니다. 예를 들어 run1은 로컬 `127.0.0.1`에서 `/hero.png`(**전송량** 605,727B = 파일 605,537B + 응답 헤더 190B)가 65.5→72.6ms(약 7.1ms)에 전송됐고, 배율 19.05(3,753.4 ÷ 197)를 곱한 135.5ms가 Load Time으로 보고됐습니다. 그래서 표의 Load Time 146.4ms는 6.1의 이론 처리량 204.8KB/s로 605,727B를 받는 시간(약 2.96초)이 아니라 **로컬 전송 시간에 배율을 곱한 시뮬레이션 분해값**입니다. 6.1·6.2의 처리량 표는 예산을 거꾸로 계산하기 위한 이론값이고, 이 표는 Lighthouse가 보고한 분해값이라 서로 다른 단계의 숫자입니다. 참고로 같은 실행의 스로틀 없는 관측값(`lcp-breakdown-insight`, run1)은 TTFB 19.1 · Load Delay 42.6 · Load Time 11.1 · Render Delay 123.8ms입니다.

읽는 법은 세 가지입니다.

1. **TTFB 452ms**는 로컬 정적 서버 + 시뮬레이션 RTT의 고정 몫입니다. 여기서 줄일 것은 없고, 운영이라면 서버·CDN·캐시로 줄일 몫입니다.
2. **Load Delay가 802~1,318ms로 회차마다 다릅니다.** 이 값은 바로 위 각주의 분해값입니다. 관측된 이미지 요청 시각(예: run1의 65.5ms)에 배율(19.05)을 곱해 구간을 나누므로, 회차마다 관측 LCP가 달라져 배율이 바뀌면 Load Delay도 같이 흔들립니다. **2.5초 타이머는 이 구간에 들어 있지 않습니다** — 2.5초가 통째로 들어간다면 Load Delay가 2,500ms 이상이어야 하는데 표는 802~1,318ms입니다. 같은 각주의 관측 LCP(197ms)가 보여 주듯, 이 픽스처의 LCP는 첫 이미지 페인트에서 이미 확정되고 2.5초 뒤 교체 요청은 LCP 엔트리를 새로 만들지 않습니다(3.5 결함 1). 회차 간 차이는 배율 변동에서 옵니다.
3. **Render Delay가 1,792~2,364ms(48~63%)로 가장 크고, 사양 가이드라인(<10%)을 크게 넘습니다.** 다만 이 값에도 **이미지 다운로드 시뮬레이션의 잔여분**이 들어 있습니다. 같은 실행의 스로틀 없는 관측 element render delay는 123.8ms이고, 나머지는 배율이 만든 몫입니다. 관측 기준으로도 123.8ms는 남아 있어, 첫 페인트 전에 카드 60개를 렌더하는 스크립트가 메인 스레드를 잡는 시간을 줄일 여지는 있습니다. Render Delay가 10%를 넘으면 확인 대상입니다(3.1).

## 3.4 고친 판의 4구간 분해

| 회차 | TTFB | Load Delay | Load Time | Render Delay | LCP |
|---|---:|---:|---:|---:|---:|
| 1 | 450.5 (38%) | 252.3 (21%) | 49.0 (4%) | 449.2 (37%) | 1,201.0 |
| 2 | 450.9 (38%) | 0 (0%) | 17.2 (1%) | 733.7 (61%) | 1,201.7 |
| 3 | 452.0 (38%) | 86.1 (7%) | 20.8 (2%) | 645.1 (54%) | 1,203.9 |
| **중앙값** | **450.9** | **86.1** | **20.8** | **645.1** | **1,201.7** |

고친 판은 LCP 1,202ms로 합격선 2,500ms 안에 넉넉히 들어옵니다. 구간별로 무엇이 달라졌는지가 핵심입니다.

| 구간 | 결함 판 중앙값 | 고친 판 중앙값 | 줄어든 폭 | 무엇을 바꿨나 |
|---|---:|---:|---:|---|
| TTFB | 451.7 | 450.9 | 0.8 | HTML 크기만 다름(변화 없음) |
| Load Delay | 1,214.1 | 86.1 | **−1,128.0** | 이미지 크기 감소(파일 605,537B→101,372B)로 배율(시뮬레이션 LCP ÷ 관측 LCP)이 낮아진 몫. 관측 이미지 요청 시각은 두 판이 사실상 같음 |
| Load Time | 146.4 | 20.8 | **−125.6** | 605,537B PNG → 101,372B PNG(**−83.3%**) |
| Render Delay | 1,940.7 | 645.1 | **−1,295.6** | 이미지 표시 크기 고정·배너 자리 예약(레이아웃 시프트 차단)으로 첫 페인트 경합 감소(카드 렌더 스크립트는 유지, 다른 변경과 합산). 2.5초 뒤 교체 제거는 첫 페인트 **전**의 요청이 아니므로 이 감소의 원인이 아니다(3.5 결함 1) |
| **LCP** | **3,753.4** | **1,201.7** | **−2,551.7** | |

**'2.5초 뒤 교체'를 없앤 효과는 어디에 나타나는가.** 이 처방은 첫 페인트 **전**의 요청을 바꾸지 않습니다. 사라지는 것은 첫 LCP가 확정된 뒤(2.5초) 발생하던 두 번째 이미지 요청과, 그 순간 첫 화면이 통째로 바뀌는 UX 결함입니다. 그래서 위 표의 Render Delay 감소에는 ① 이미지 표시 크기 고정·배너 자리 예약으로 첫 페인트 경합이 줄어든 몫과 ② 시뮬레이션 배율이 바뀌어 생긴 분해값 차이가 섞여 있고(3.3 각주), 2.5초 교체 제거는 그 원인에 넣지 않습니다. 분해값은 같은 사이트에서도 배율에 따라 달라지므로, "Render Delay가 1,296ms 줄었다"를 다른 사이트의 기대 개선폭으로 읽지 않습니다.

> **일반 독자를 위한 한 줄** — 여기 보이는 개선폭(LCP −2,551.7ms, Load Delay −1,128.0ms, 이미지 −83.3%)은 이 로컬 픽스처를 시뮬레이션 스로틀 조건에서 잰 값이며, **다른 사이트에 그대로 적용되는 개선폭이 아닙니다.** 실제 사이트는 이미지·회선·캐시·다른 자원 경합이 달라 개선폭이 훨씬 작을 수 있습니다. 또 여기의 `Load Delay` 감소는 이미지 용량 변화에 따른 시뮬레이션 배율 차이로 보고된 분해값이지, 일반적으로 'Load Delay의 원인은 이미지 용량'이라는 단정이 아닙니다(3.3 각주). 그래서 처방을 적용한 뒤에는 내 사이트에서 다시 재서 확인합니다.

이 표가 3장의 결론입니다. **LCP를 줄이는 일은 어느 구간이 큰지 재는 일에서 시작합니다.** 사양의 권장 비중(TTFB 약 40%, Load Delay <10%, Load Time 약 40%, Render Delay <10%)과 견주면, 결함 판은 두 "delay" 구간이 모두 10%를 크게 넘습니다(Load Delay 32%, Render Delay 52%). 고친 판은 LCP가 합격선 안(1,202ms)이고 TTFB(38%)는 사양의 약 40%에 가깝지만, Render Delay는 645ms(54%)로 아직 10%를 넘습니다. 다만 사양도 이 비중은 절대 기준이 아니라 가이드라인이고 LCP가 2.5초 안에 안정적으로 들어오면 비중 자체는 문제 삼지 않는다고 밝힙니다. 합격선을 넘길 때는 비중이 큰 "delay" 구간부터, 합격선 안일 때는 **절댓값**이 남은 구간부터 봅니다.

> **각주 — 4구간의 산출 단계.** 고친 판 4구간도 결함 판과 같은 방식(Lighthouse 12.8.2 `largest-contentful-paint-element`, 시뮬레이션 LCP를 관측 요청 시각의 배율로 나눈 분해값)입니다. `hero-fast.png`의 **전송량** 101,562B(파일 101,372B + 응답 헤더 190B)의 Load Time 20.8ms도 로컬 전송 시간(관측 2.4~2.6ms)에 배율을 곱한 값이지, 204.8KB/s 이론 처리량(약 0.50초)이 아닙니다(3.3 각주). 이 장에서 605,727B·101,562B는 **전송량**(응답 헤더 포함), 605,537B·101,372B는 **파일 크기**입니다.

## 3.5 원인별 처방 — 결함 판 `slow.html`

```html
<div id="banner-slot" class="slot"></div>
<img class="hero" id="hero" src="/hero.png" alt="대표 이미지" width="1200" height="800">
…
<script>
// 결함 1: LCP 이미지를 늦게 요청한다(플레이스홀더 뒤 스왑).
setTimeout(function () {
  var img = document.getElementById('hero');
  img.src = '/hero.png?late=1';
}, 2500);
</script>
```

| # | 결함 | 왜 문제인가 | 처방 |
|---|---|---|---|
| 1 | `setTimeout` 2.5초 뒤 `src` 교체 | 교체 요청은 2.5초 뒤에 실제로 발생하지만, LCP는 첫 이미지 페인트에서 이미 확정되어 이 교체로 밀리지 않는다. 대신 첫 화면이 2.5초 뒤에 통째로 바뀌는 UX 결함이다 | LCP 이미지는 **HTML에 최종 주소로 한 번에** 쓴다. 지연 로딩(`loading="lazy"`)·플레이스홀더 교체 금지 |
| 2 | `fetchpriority` 없음 | 다른 자원과 같은 우선순위로 줄을 선다 | `<img … fetchpriority="high">`로 우선순위를 올린다 |
| 3 | 605,537B 원본 PNG(1200×800) | 412px 폭 화면에 1200px 이미지를 받는다. Load Time이 길어진다 | 화면 크기에 맞게 리사이즈·압축. 이 픽스처는 600×400 PNG 101,372B로 **83.3% 감소** |
| 4 | 첫 페인트 전에 카드 60개를 `innerHTML`로 렌더 | 스크립트 실행이 첫 페인트를 막아 Render Delay를 키운다 | 초기 화면에 필요한 것만 먼저 그린다. 나머지 목록은 `requestIdleCallback`·`content-visibility`·페이지네이션으로 미룬다(이 책의 고친 판은 비교 기준을 유지하려고 이 처방을 적용하지 않고 카드 렌더 스크립트를 그대로 두었다) |
| 5 | 버튼 클릭 핸들러의 350ms 동기 루프 | 첫 페인트 전 스크립트 파싱·평가에 포함되지는 않지만 같은 메인 스레드를 공유한다 | 5장 참고. 핸들러는 클릭 때만 실행되므로 LCP보다는 INP에 직결 |

## 3.6 고친 판의 핵심 세 줄

```html
<img class="hero" id="hero" src="/hero-fast.png" alt="대표 이미지"
     width="600" height="400" fetchpriority="high" decoding="async">
```

```css
.hero { display: block; width: 100%; height: auto; aspect-ratio: 3/2; }
```

1. **`src`를 바로 쓴다.** 주소 교체·지연 로딩 없음.
2. **`width`·`height`와 `aspect-ratio`를 함께 준다.** LCP 이미지의 자리를 미리 잡아 CLS도 0이 된다(4장).
3. **`fetchpriority="high"`, `decoding="async"`.** 발견 우선순위를 올리고 디코딩을 비동기로 둔다.

추가로 운영 사이트에서는 다음과 같은 처방이 효과가 큽니다(이 책의 픽스처에는 해당 없음).

- **`<link rel="preload" as="image" href="…" fetchpriority="high">`**: CSS 배경이나 스크립트가 뒤에서 삽입하는 LCP 이미지를 일찍 발견하게 한다. 이미 `<img>`로 HTML에 있는 이미지에는 보통 불필요하다.
- **최신 포맷(AVIF·WebP)과 반응형 `srcset`**: 같은 화질에 더 적은 바이트. 단, 이 책의 실측은 PNG 2종만 쟀으므로 포맷별 절감률은 인용하지 않는다(`미측정`).
- **CDN·캐시**: TTFB를 줄인다. TTFB가 800ms를 넘으면 LCP 합격선 2.5초 중 3분의 1이 서버 대기에 사라진다.

## 3.7 다른 유형의 LCP 병목 — "안내 문구가 늦게 페인트되는" 경우

로컬 픽스처는 이미지가 LCP지만, 운영 사이트는 **텍스트가 LCP**인 경우가 흔합니다. 아래는 그 유형을 설명하기 위한 **공개 출간용 일반화 합성 참고 예시**입니다. 실제로 잰 사이트가 아니라 지도·대시보드형 웹앱의 세 화면(가벼운 화면·보통 화면·무거운 화면)을 가정해 규모와 비율만 옮긴 값이며, 2~7장의 판정용 실측과 섞어 쓰지 않습니다.

| 화면 | LCP | TBT | CLS | 성능 점수 |
|---|---:|---:|---:|---:|
| 가벼운 화면 | 2,412ms | 58ms | 0.000 | 93 |
| 보통 화면 | 2,876ms | 386ms | 0.004 | 79 |
| 무거운 화면 | 3,418ms | 892ms | 0.038 | 63 |

> TBT 값은 **3회 중앙값, 편차 큼**을 전제로 읽습니다. 이 합성 예시에서도 무거운 화면의 TBT는 회차별로 748ms → 892ms → 1,041ms로 흔들렸습니다(5.6).

세 화면 모두 LCP 요소는 **상단 안내 문구(텍스트 요소)** 이고, 4구간을 나누면 이렇게 됩니다.

| 화면 | TTFB | Load Delay | Load Time | Render Delay | Render Delay 비중 |
|---|---:|---:|---:|---:|---:|
| 가벼운 화면 | 548ms | 0 | 0 | 1,864ms | 약 77% |
| 보통 화면 | 561ms | 0 | 0 | 2,315ms | 약 81% |
| 무거운 화면 | 552ms | 0 | 0 | 2,866ms | 약 84% |

읽어 낼 결론은 세 가지입니다.

1. **텍스트가 LCP면 Load Delay·Load Time은 0**입니다. 이미지 다운로드 구간이 없기 때문입니다. 남는 것은 TTFB와 Render Delay뿐입니다.
2. **Render Delay가 77~84%(1,864~2,866ms)** 라는 것은, HTML에 이미 들어 있는 글자가 화면에 그려지기까지 그만큼을 메인 스레드의 스크립트가 잡고 있었다는 뜻입니다. 이 예시에서는 렌더 차단 스크립트(지도·차트 라이브러리 번들 214KB 등)의 절감 추정이 화면마다 1,180~1,640ms로 잡힙니다.
3. **그래픽스(지도·차트 캔버스)는 LCP에 반영되지 않습니다.** 첫 프레임을 그리는 비용은 TBT·TTI로 드러납니다. 이 구성에서 "LCP를 낮추는 일"은 안내문을 먼저 페인트하고 지도 라이브러리를 `defer`·동적 import로 미루는 것이고, "사용자가 실제로 보는 지도가 뜨는 순간"은 TTI 쪽에 가깝습니다. 그래서 LCP가 좋아도 체감이 안 좋을 수 있습니다.

**처방**: 첫 화면에 꼭 필요한 텍스트·레이아웃을 그리는 스크립트만 HTML 앞에 두고, 무거운 라이브러리는 `type="module"` + `defer` 또는 사용자 동작 후 동적 `import()`로 미룹니다. 그리고 LCP가 텍스트인 경우에는 **웹폰트가 첫 페인트를 막지 않는지**(4장 FOIT)를 함께 봅니다.

## 3.8 운영 사이트 LCP 점검을 10분에 끝내는 순서

로컬 픽스처가 아니라 운영·스테이징 사이트의 LCP를 볼 때는 다음 순서로 움직입니다. 10분 안에 "어느 구간이 문제인지"까지 나옵니다.

### 1분 — 대상과 조건 확정

- 잴 URL 1개와 **페이지 유형**(9장의 5대 페이지 중 어느 것인지)을 정합니다.
- 모바일 기본값으로 3회 측정한다고 적습니다. 운영 사이트는 캐시가 있으므로 Lighthouse 기본값(회차마다 새 탐색)으로 콜드 방문을 잽니다.
- `curl -sI <URL>`로 상태 코드·서버 응답 헤더(`server`, `cache-control`, `content-encoding`)를 같이 적어 둡니다. TTFB가 큰 원인이 서버·CDN인지 확인할 단서입니다.

### 3분 — 3회 실행과 표 만들기

```bash
./run_lh.sh prod-home https://www.example.com/ 3
node lh-report.mjs results/prod-home
```

표에서 먼저 보는 것은 세 줄입니다.

1. **LCP 요소 선택자** — 이미지인가 텍스트인가.
2. **4구간 중 절댓값이 가장 큰 구간** — TTFB / Load Delay / Load Time / Render Delay.
3. **회차 간 흔들림** — 큰 값이 판정을 바꿀 수 있는지.

### 4분 — 원인 후보 좁히기

| 가장 큰 구간 | 먼저 볼 감사 항목 | 흔한 원인 |
|---|---|---|
| TTFB(> 800ms) | 서버 응답, 리다이렉트, 캐시 | 서버 렌더링 지연, CDN 미경유, 리다이렉트 사슬, 캐시 미스 |
| Load Delay | `lcp-discovery-insight`, `lcp-lazy-loaded` | LCP 이미지가 JS로 삽입, `loading="lazy"`, CSS 배경, 느린 발견 |
| Load Time | 이미지 크기·포맷 | 원본 대용량, 압축률 낮은 포맷, 경쟁 요청 |
| Render Delay | `render-blocking-resources`, `mainthread-work-breakdown` | 렌더 차단 CSS·JS, 웹폰트, 첫 페인트 전 동기 스크립트, 과도한 DOM |

- Lighthouse JSON의 `lcp-discovery-insight`와 `lcp-breakdown-insight`가 있으면 함께 봅니다(버전에 따라 이름이 다를 수 있으므로 없는 경우 `largest-contentful-paint-element`로 대체합니다).
- `render-blocking-resources`의 절감 추정(예: "210KB, 620ms")은 **그 리소스를 미뤘을 때 기대되는 절감**입니다. 실제 개선 효과는 적용 뒤 다시 재야 합니다.

### 2분 — 처방 1개 고르기

가장 큰 구간의 원인 중 **난이도 하**인 것을 1개만 고릅니다(8장의 칸). 예를 들어 Load Delay가 가장 크면 "LCP 이미지를 HTML에 바로 두기(JS 삽입·`loading="lazy"` 제거)" 하나만 바꿉니다. 여러 개를 한꺼번에 바꾸지 않습니다.

### 재측정으로 닫기

같은 조건 3회. 전후 표에서 LCP가 합격선 안에 들고, 다른 지표(CLS·TBT)가 나빠지지 않았으면 닫습니다.

> **운영 사이트에서 흔한 함정 세 가지**
> 1. **로그인 뒤 페이지를 재지 않는다.** 랩 측정은 비로그인 상태가 기본입니다. 로그인 화면이 먼저 나오면 LCP는 그 화면의 요소를 잽니다. 재려는 화면을 비로그인으로 열 수 있게 하거나, Playwright의 저장 세션으로 여는 별도 시나리오를 씁니다.
> 2. **지역·시간대에 따라 TTFB가 달라진다.** 아침·저녁 한 번씩 재어 흔들림을 확인합니다.
> 3. **개인정보가 없는 URL로 잰다.** 쿼리 문자열에 토큰·이메일·검색어가 들어간 URL은 절대 측정 기록·보고서·PR에 남기지 않습니다.

## 3.9 LCP 판정 체크리스트

| # | 확인 | 통과 기준 |
|---|---|---|
| 1 | LCP 요소가 무엇인지 선택자로 적었다 | `body > img#hero` 처럼 |
| 2 | LCP 요소가 HTML에 최종 주소로 있는가 | `src` 교체·`loading="lazy"` 없음 |
| 3 | 4구간을 적었다 | TTFB·Load Delay·Load Time·Render Delay |
| 4 | 합격선과 비교했다 | 중앙값 ≤ 2,500ms |
| 5 | 가장 큰 구간의 원인을 찾았다 | 예: Load Delay ← LCP 이미지 JS 삽입·`loading="lazy"` |
| 6 | 수정 후 같은 조건 3회로 다시 쟀다 | 전후 표 나란히 |

---

# 4장 — CLS: 레이아웃이 흔들리는 순간

## 4.1 CLS가 재는 것

CLS(Cumulative Layout Shift)는 **페이지가 살아 있는 동안 예상치 못하게 콘텐츠가 움직인 정도**를 0 이상의 점수로 누적한 값입니다(사양: web.dev CLS — https://web.dev/articles/cls, Layout Instability API — https://wicg.github.io/layout-instability/, 2026-12-18 확인). 화면이 얼마나 많이, 얼마나 멀리 밀렸는지를 보지만, **적격 입력(클릭·탭·키 입력) 직후 500ms 이내에 발생한 움직임은 "예상한 것"으로 보고 제외**합니다. 버튼을 눌러 펼친 메뉴가 아래를 밀어도, 그 시프트가 **적격 입력 후 500ms 이내**에 일어났다면 CLS에 포함되지 않습니다. 반대로 클릭으로 펼친 메뉴라도 시프트가 **500ms를 넘겨** 발생하면 CLS에 포함될 수 있습니다. 그런데도 아무것도 누르지 않았는데 배너가 끼어들어 글이 밀리면 CLS에 들어갑니다.

한 번의 shift 점수는 다음 두 비율의 곱입니다.

> **shift 점수 = 영향 비율(impact fraction) × 거리 비율(distance fraction)**

- **영향 비율**: 뷰포트에서 움직인 요소의 영역이 차지하는 비율(움직이기 전과 후 영역의 합집합).
- **거리 비율**: 뷰포트 높이(가장 큰 축) 대비 요소가 움직인 거리.

Chrome은 2021년 이후 **세션 창(session window)** 방식을 씁니다. 간격이 1초 미만이고 총 길이가 최대 5초인 shift들의 창을 만들고, 그중 **가장 점수가 큰 창 하나**를 CLS로 보고합니다. 그래서 작은 shift가 1초 안에 계속 이어지면 한 창으로 합산되어 점수가 커지고, 시간이 떨어져 있으면 가장 큰 한 번만 봅니다. 합격선은 **0.1 이하**입니다.

CLS를 낮추는 가장 흔한 착각 하나를 먼저 정리합시다. **"애니메이션은 다 CLS다"가 아닙니다.** `transform`과 `opacity`는 레이아웃을 다시 계산하지 않으므로 CLS를 만들지 않습니다. CLS는 `top`·`height`·`margin`·`display`처럼 **주변 요소의 위치를 다시 계산하게 하는 변경**에서 생깁니다.

## 4.2 CLS 원인은 세 갈래다

| 갈래 | 전형적인 장면 | 이 장에서 확인하는 방법 |
|---|---|---|
| **이미지 크기 미지정** | 이미지가 도착할 때까지 높이가 0이었다가, 로드되는 순간 아래 내용이 쓱 밀림 | 실험 픽스처 `exp/cls-image.html` |
| **늦은 UI 삽입** | 스크립트가 배너·공지·쿠키 배너·컨트롤 열을 뒤늦게 끼워 넣음 | 주 픽스처 `slow.html` |
| **웹폰트 FOIT/FOUT** | 빈 칸으로 기다렸다 글자가 나타나거나(FOIT), 대체 글꼴로 그렸다가 도착한 글꼴로 바뀌며 줄이 밀림(FOUT) | 실험 픽스처 `exp/font-swap.html` · `exp/font-opt.html` |

이 세 갈래를 하나씩 실측으로 보여 줍니다. 모든 수치는 2026-12-18, Lighthouse 12.8.2, 모바일 기본값, 시뮬레이션 스로틀의 로컬 실측입니다.

## 4.3 주 픽스처의 CLS — 늦게 삽입된 배너

`slow.html`은 본문 위에 배너 자리를 두고, 1.2초 뒤에 높이 120px짜리 배너를 넣습니다.

```html
<div id="banner-slot" class="slot"></div>   <!-- min-height: 0 — 자리를 비워 두지 않았다 -->
<img class="hero" id="hero" src="/hero.png" alt="대표 이미지" width="1200" height="800">
<div class="grid" id="cards"></div>
…
<script>
// 결함 2: 광고 배너를 콘텐츠 위에 나중에 삽입한다(자리 예약 없음 → CLS).
setTimeout(function () {
  var slot = document.getElementById('banner-slot');
  slot.style.minHeight = '120px';
  slot.innerHTML = '<div style="height:120px;background:#ffd;border:1px solid #cc9">광고 배너</div>';
}, 1200);
</script>
```

Lighthouse 실측 결과는 3회 모두 같았습니다.

| 항목 | 값 |
|---|---|
| CLS | **0.1385** (run1·run2·run3 동일) |
| 합격선 | ≤ 0.1 → **초과** |
| 원인 요소 | `body > div#cards` — 상품 카드 그리드 전체가 아래로 밀림 |
| shift 개수 | 1건 (`layout-shifts` 감사: 1 layout shift found) |
| 화면 상자 | `div#cards` 상단 y=451, 높이 2,184 CSS px |

해석 포인트가 두 가지 있습니다.

1. **원인 요소로 표시된 것이 "움직인 것"(카드 그리드)** 이지 "움직이게 한 것"(배너 슬롯)이 아닙니다. Lighthouse의 `layout-shifts` 항목은 이동한 큰 덩어리를 보여 줍니다. 실제 범인은 그 위에 자리를 예약하지 않고 끼어든 요소입니다. 코드를 볼 때는 **삽입 시각(1,200ms)과 삽입 전후 높이 차이**를 찾습니다.
2. **shift 하나로 0.1385**가 나왔습니다. 배너 120px가 뷰포트(823px)의 약 15%이고, 대형 그리드가 그만큼 아래로 밀리며 영향·거리 비율이 곱해졌습니다. 큰 영역이 밀리면 한 번의 shift만으로도 0.1을 넘습니다.

### 고친 판 — 자리를 처음부터 잡아 둔다

```css
/* 고친 판: 배너는 처음부터 HTML에 있고, 높이를 CSS로 못 박는다 */
.banner { height: 120px; background: #ffd; border: 1px solid #cc9; }
```

```html
<div class="banner">광고 배너</div>          <!-- 자리를 잡은 채 처음부터 그린다 -->
<img class="hero" id="hero" src="/hero-fast.png" alt="대표 이미지"
     width="600" height="400" fetchpriority="high" decoding="async">
```

고친 판의 CLS는 3회 모두 **0.0000**, `layout-shifts` 항목은 비어 있습니다. 배너를 굳이 뒤에 끼워 넣어야 한다면 **자리(높이)를 CSS로 먼저 예약**하고 내용만 나중에 채웁니다. 자리 예약의 다른 방법은 `min-height`, `aspect-ratio`, `grid-template-rows` 고정, 그리고 "사라진다면 CLS가 되지 않는" `position: fixed` 오버레이(쿠키 배너 등)입니다. 단, 오버레이는 사용자가 닫을 수 있어야 하고 본문을 가리지 않게 해야 합니다.

## 4.4 실험 1 — 크기 미지정 이미지의 늦은 삽입 (0.1783 → 0.0000)

> **재현 범위 — 먼저 밝혀 둡니다.** 4.4·4.5의 실험 픽스처 4벌(`exp/cls-image.html`·`exp/cls-image-fixed.html`·`exp/font-swap.html`·`exp/font-opt.html`)은 전문을 **부록 B.3**에 실었습니다. 다만 바이너리 에셋(`hero.png`·`hero-fast.png`·`display.woff2`)은 원고 저장소에 없으므로 **부록 B.0의 합성 대체 에셋 생성 명령**으로 준비합니다. 대체 에셋은 이 책이 쓴 원본과 바이트 크기·글꼴 파일이 달라 **CLS·LCP·FCP 수치가 본문 표와 달라집니다.** 대체 실행 결과를 이 책의 기존 측정값처럼 쓰지 말고, 독자 환경의 새 기준값으로만 쓰십시오. 에셋의 출처·이용 조건과 원본 미확보 범위는 부록 B.0.1에 있습니다.

본문 맨 위 빈 슬롯에 0.6초 뒤 이미지를 끼워 넣되, `width`/`height`도 `aspect-ratio`도 주지 않은 픽스처입니다(이미지 파일은 고친 판과 같은 101,372B `hero-fast.png`).

| 픽스처 | 회차 | CLS | 원인 요소 | LCP(ms) | FCP(ms) | 점수 |
|---|---:|---:|---|---:|---:|---:|
| `exp/cls-image.html` (크기 미지정) | 1 | **0.1783** | `body > main > div.card` | 1,203 | 678 | 92 |
| | 2 | **0.1783** | `body > main > div.card` | 1,203 | 663 | 92 |
| `exp/cls-image-fixed.html` (자리 예약) | 1 | **0.0000** | 없음 | 679 | 679 | 100 |
| | 2 | **0.0000** | 없음 | 1,202 | 658 | 100 |

두 판의 이미지 크기·개수·타이밍은 같습니다. 다른 것은 **자리를 미리 잡았는지** 하나뿐입니다.

```css
/* 결함: 슬롯 높이 0 → 이미지가 붙는 순간 아래 카드들이 밀린다 */
#promo-slot { }

/* 고친 판: 이미지가 차지할 높이를 비율로 미리 잡는다 */
#promo-slot { aspect-ratio: 3 / 2; background: #f3f3f3; }
.promo { display: block; width: 100%; height: 100%; object-fit: cover; }
```

```js
// 고친 판: 삽입 전에 width/height 속성도 함께 준다
img.width = 600; img.height = 400;
```

`width`·`height` 속성과 CSS `aspect-ratio`를 함께 주면, 브라우저는 이미지 데이터가 도착하기 전에 **종횡비를 알고** 높이를 계산해 자리를 잡습니다. 이미지가 아직 없을 때 레이아웃 시프트가 0이 됩니다. 이미 아는 규칙이지만, 바이브코딩 생성 코드에서는 `img` 태그에 크기 속성이 빠지는 일이 매우 흔합니다.

## 4.5 실험 2 — 늦게 도착하는 웹폰트 (FOUT)

`exp/font-swap.html`은 1,200ms 지연 응답하는 웹폰트(`display.woff2`, 148,444B)를 `font-display: swap`으로 붙이고(`?delay=1200` 지연 요청, preload 없음), 56px 제목 영역을 대체 글꼴(serif)로 먼저 그린 뒤 폰트가 도착하면 글꼴이 바뀌도록 의도한 설정입니다. 다만 **원본 픽스처에서 실제로 글꼴 교체가 일어났는지는 확인하지 못했습니다**(원본 `display.woff2`의 내부 글리프 미확인 — 아래 해설 1). `exp/font-opt.html`은 **여러 설정을 한꺼번에 바꾼 판**입니다 — `font-display: optional`, `preload`, 크기 보정(`size-adjust`·`ascent-override`·`descent-override`·`line-gap-override`), 그리고 지연 요청 제거(`?delay=1200` 없음)입니다. **두 픽스처는 한 변수만 다른 비교가 아닙니다.** 전체 파일은 부록 B.3, 에셋 준비는 부록 B.0에 있습니다. 대체 에셋을 쓰면 아래 FCP·LCP·CLS 수치는 본문과 달라지며, B.0의 새 기본값(한글 글리프가 있는 SIL OFL 글꼴)을 쓰면 제목 글자의 글꼴 모양도 원본과 달라집니다.

| 픽스처 | 회차 | CLS | 원인 요소 | FCP(ms) | LCP(ms) | 점수 |
|---|---:|---:|---|---:|---:|---:|
| `exp/font-swap.html` (`swap`, 지연 1,200ms, preload 없음) | 1 | **0.0020** | `body > main > div.headline` | 1,212 | 1,246 | 100 |
| | 2 | **0.0020** | `body > main > div.headline` | 1,212 | 1,245 | 100 |
| `exp/font-opt.html` (`optional` + preload + 크기 보정, 지연 없음) | 1 | **0.0000** | 없음 | 611 | 1,502 | 99 |
| | 2 | **0.0000** | 없음 | 612 | 1,503 | 99 |

> **비교 조건 메모** — 두 픽스처는 `font-display`(`swap`↔`optional`), preload 유무, 지연 요청(`?delay=1200`), 크기 보정의 **네 가지가 함께** 다릅니다. 따라서 이 표는 특정 처방 하나의 단독 효과가 아니라 **두 설정 묶음의 차이**로만 읽습니다.

솔직하게 읽어야 할 숫자입니다.

1. **관측: swap 판의 CLS는 0.0020, 고친 판은 0.0000이었습니다.** 원인 요소는 `div.headline`으로 잡혔고 2회 모두 같은 값이었습니다. **다만 이 값을 '글꼴 교체의 효과'로 단정하지 않습니다.** 두 픽스처는 네 설정을 함께 바꾸었고, 원인 요소가 제목이라는 사실만으로 교체가 원인이라고 확정할 수 없습니다. 그리고 원본 `display.woff2`(Liberation Sans Bold의 WOFF2 변환본)의 **내부 글리프는 확인하지 못했으므로**, 원본 픽스처에서 제목 글자가 웹폰트 글리프로 바뀌었는지도 확인된 사실이 아닙니다. 라틴 전용 글꼴로는 한글 제목을 그릴 수 없다는 점은 부록 B.0에서 확인해 기본값을 바꾸었습니다. 일반적으로 **글꼴 교체 하나만으로는 합격선 0.1을 넘기기 어렵고, 큰 제목이 여러 줄에 걸쳐 있거나 본문 전체가 바뀌면 점수가 커집니다**(이 문장은 처방의 경향이고 이 표의 측정값이 아닙니다).
2. **첫 페인트는 612ms → 1,212ms로 600ms 밀렸습니다. 원인은 가설입니다.** 두 픽스처가 `font-display`·preload·지연 요청·크기 보정을 함께 바꿨으므로, '폰트 요청·CSS 때문에 600ms 지연됐다'거나 'preload로 FCP가 회복됐다'고 인과를 단정할 수 없습니다. 가능한 설명은 지연 응답하는 폰트 요청이 첫 페인트 경로에 끼어 있었고, preload·`optional`이 그 대기를 줄였을 수 있다는 것입니다. 확인하려면 **같은 픽스처에서 한 변수씩 바꾼 추적 측정**(지연만/지연 없음, preload만, `font-display`만, 크기 보정만)으로 FCP·LCP·CLS를 다시 재야 합니다. 이 책에서는 그 단변수 추적을 하지 않았으므로 가설로 둡니다.
3. **고친 판의 LCP는 1,502ms로 더 높습니다**(swap 판 1,246ms → 1,502ms, +256ms). **LCP 상승(1,246→1,502ms)은 관측값이고, 그 원인이 가설입니다.** 여러 설정이 함께 바뀌었기 때문에 특정 처방 하나의 효과로 단정할 수 없습니다. `font-display: optional`이면 늦은 폰트를 쓰지 않고 대체 글꼴로 확정하므로 제목 영역의 최종 렌더 시점이 달라졌을 수 있다는 설명은 가능하지만, 지연 요청 제거·preload·크기 보정과 구분하려면 한 변수씩 비교한 추적이 필요합니다. **한 지표를 좋게 하려고 다른 지표를 나쁘게 하면 안 되므로**, 처방을 적용할 때는 FCP·CLS 개선과 LCP 악화를 함께 기록하고 같은 픽스처에서 단변수로 확인합니다. 이 예시에서 권장되는 순서는 '폰트를 미리 받아 도착을 앞당기기 + 크기 보정'이며, 적용 뒤에는 반드시 다시 재야 합니다(가설 검증).

### 웹폰트 CLS를 줄이는 처방

```css
@font-face {
  font-family: "Display";
  src: url("/fonts/display.woff2") format("woff2");
  font-display: swap;            /* 긴 FOIT(최대 3초 무표시)를 피한다 */
  size-adjust: 100%;             /* 대체 글꼴과 폭을 맞춘다 */
  ascent-override: 90%;
  descent-override: 22%;
  line-gap-override: 0%;
}
```

```html
<link rel="preload" href="/fonts/display.woff2" as="font" type="font/woff2" crossorigin>
```

| 방법 | 효과 | 주의 |
|---|---|---|
| `font-display: swap` | FOIT(글자 안 보임)를 줄인다. 대신 FOUT로 줄이 밀릴 수 있다 | 대체 글꼴과 지표가 비슷해야 CLS가 작다 |
| `font-display: optional` | 늦은 폰트는 아예 쓰지 않는다 → CLS 0에 가깝다 | 첫 방문에서 폰트가 안 쓰일 수 있다(캐시되면 다음 방문부터 적용) |
| `preload` | 폰트 도착 시각을 앞당긴다 | 모든 폰트에 걸면 대역폭 경쟁이 생긴다. 화면에 보이는 1~2개만 |
| `size-adjust`·`ascent-override` | 대체 글꼴의 폭·높이를 웹폰트에 맞춰 shift를 줄인다 | 실제 폰트 지표로 값을 맞춰야 한다 |
| 서브셋·자가 호스팅 | 전송량을 줄여 도착을 앞당긴다 | 이 책에서 절감률은 미측정 |

## 4.6 다른 유형 — 늦게 채워지는 컨트롤 열

운영 사이트에서 자주 보는 유형 하나를 3.7과 같은 **공개 출간용 일반화 합성 참고 예시**로 보겠습니다. 세 화면 중 shift가 난 회차(보통 화면 0.004, 무거운 화면 0.038·0.046)는 모두 **우측 도구 패널**이 원인이었습니다. 초기에는 패널이 비어 있다가 스크립트 실행 후 항목이 채워지며 높이·위치가 바뀐 것입니다. shift 구성 성분은 `0.0194 + 0.0148(+ 0.0038)`처럼 2~3조각이었습니다. 언뜻 작아 보이는 0.004~0.046도 3회 중 한두 회차에 나왔고, **필드에서는 그런 회차가 그대로 통계에 들어갑니다**(p75 판정은 방문 하나하나를 세므로, 3회 중 1회의 작은 shift도 전체 방문 분포에서는 사라지지 않습니다). 처방은 같습니다 — **초기 CSS에서 패널의 높이·위치를 확정**하거나, 항목을 DOM에 미리 두고 `visibility`·`opacity`(레이아웃 불변)로만 토글합니다.

## 4.7 CLS를 필드에서 재는 스니펫

CLS는 **개별 shift 점수를 모두 더한 값이 아닙니다.** 2021년 이후 공식 정의는 **세션 창(session window)** 방식입니다. 간격이 1초 미만으로 이어지고 전체 길이가 5초를 넘지 않는 창을 만들고, 그중 **가장 점수가 큰 창 하나**를 CLS로 씁니다(사양: web.dev CLS — https://web.dev/articles/cls, 2026-12-18 확인). 예전 구현처럼 페이지 전체 shift를 단순 합산하면, 시간이 떨어져 일어난 작은 shift들까지 한 값에 더해져 공식 CLS보다 **크거나 같게** 나옵니다(최대 창만 남기는 대신 모든 shift를 더하므로). 두 값이 같은 경우는 shift가 모두 한 창 안에 들어올 때뿐입니다.

아래 스니펫은 공식 정의(최대 세션 창)를 그대로 구현합니다. `web-vitals` 라이브러리의 `onCLS`도 같은 규칙(1초 간격·5초 상한, 최대 창)으로 계산하므로, 라이브러리를 쓸 수 있으면 그쪽이 안전합니다.

```js
// CLS — 공식 정의(최대 세션 창). 개별 shift 점수의 단순 합이 아니다.
let cls = 0;             // 지금까지 본 세션 창 중 가장 큰 점수
let sessionValue = 0;    // 현재 세션 창의 합
let sessionStart = 0;    // 현재 세션 창의 첫 shift 시각
let lastShift = 0;       // 현재 세션 창의 마지막 shift 시각
const MAX_GAP = 1000;    // shift 사이 간격이 1초 미만이면 같은 창
const MAX_WINDOW = 5000; // 창 전체 길이는 최대 5초

new PerformanceObserver((list) => {
  for (const e of list.getEntries()) {
    if (e.hadRecentInput) continue; // 상호작용 500ms 안의 shift는 제외
    const sameWindow =
      sessionValue > 0 &&
      e.startTime - lastShift < MAX_GAP &&
      e.startTime - sessionStart < MAX_WINDOW;
    if (sameWindow) {
      sessionValue += e.value;      // 같은 창에 이어 붙인다
    } else {
      sessionValue = e.value;       // 새 창을 연다
      sessionStart = e.startTime;
    }
    lastShift = e.startTime;
    if (sessionValue > cls) cls = sessionValue; // 최대 창만 남긴다
  }
}).observe({ type: 'layout-shift', buffered: true });
// 페이지 숨김 시점에 cls 값만 집계 엔드포인트로 보낸다(원인 요소 진단은 로컬 확인 전용, 전송 금지)
```

`e.sources`에 원인 요소가 들어 있습니다. 원인을 찾으려면 **가장 큰 shift 하나**의 시각·대상·점수를 로컬 콘솔에서 확인합니다(서버로는 보내지 않습니다). 10장의 `web-vitals/attribution` `onCLS`에서는 `largestShiftTarget`·`largestShiftTime`·`largestShiftValue`가 같은 역할을 하며, 이 값들도 외부 전송 없는 로컬 진단 예제에서만 씁니다(10.5).

## 4.8 CLS 디버깅 10분 순서

CLS는 "어디서, 언제" 움직였는지를 알면 거의 끝납니다. 다음 순서로 좁힙니다.

### 1단계 — 원인 요소부터 본다

Lighthouse JSON의 `layout-shifts` 항목에서 `node.selector`를 읽습니다. 예: `body > div#cards`, `body > main > div.card`, `body > main > div.headline`, `div#tool-panel`. 원인 요소가 **움직인 쪽**이면, 그 위·옆에 있으면서 자리를 바꾼 요소를 찾습니다.

### 2단계 — shift 시각과 삽입 코드를 맞춘다

필드나 Playwright에서 shift의 `startTime`을 찍으면 "몇 ms에 움직였나"를 알 수 있습니다. 그 시각에 실행되는 타이머·데이터 도착·폰트 로드를 코드에서 찾습니다.

```js
new PerformanceObserver((list) => {
  for (const e of list.getEntries()) {
    if (e.hadRecentInput) continue;
    console.log(Math.round(e.startTime) + 'ms', 'score', e.value.toFixed(4),
      (e.sources || []).map((s) => s.node?.tagName + '.' + (s.node?.className || '')).join(' '));
  }
}).observe({ type: 'layout-shift', buffered: true });
```

- 1,200ms에 shift → `setTimeout(…, 1200)`이 배너를 넣었는지 확인
- 600ms에 shift → 늦게 삽입한 이미지·카드가 원인인지 확인
- 폰트가 도착하는 시각에 shift → `@font-face`의 `font-display`·도착 시각 확인

### 3단계 — 자리 예약 여부를 본다

| 요소 | 자리 예약이 있나 | 없으면 |
|---|---|---|
| `<img>` | `width`/`height` 속성 또는 CSS `aspect-ratio` | 로드 시 높이 0 → 실제 높이 |
| 배너·공지 | 초기 CSS 높이·`min-height` 또는 `position: fixed` | 삽입 시 아래 내용 밀림 |
| 폰트 | `preload` + `font-display` + 크기 보정 | FOIT/FOUT |
| 동적 컨트롤(필터·탭·우측 열) | 초기 CSS 높이·위치 고정, 또는 `visibility` 토글 | 항목 채워질 때 이동 |
| 차트·캔버스·iframe 컨테이너 | `aspect-ratio`·고정 높이 | 렌더 시 높이 확정 |

### 4단계 — 예약했는데도 움직이면

- 예약 높이와 실제 콘텐츠 높이가 달라서(예: `aspect-ratio`와 실제 비율 불일치)
- 반응형 분기에서 높이를 다시 계산해서
- `transform` 대신 `top`·`margin` 애니메이션을 써서

이 세 가지를 확인합니다. 애니메이션이 원인이면 `transform`·`opacity`로 바꾸는 것만으로 CLS 기여가 사라집니다.

### 5단계 — 다시 3회 측정

중앙값이 0.1 이하이고, `layout-shifts` 원인 요소가 비었거나 원인으로 남은 것이 "의도된 것"뿐인지 확인합니다. 의도한 상호작용 직후 500ms 이내 shift는 원래 CLS에서 빠지지만, **그보다 늦게 일어나면 포함**됩니다.

## 4.9 CLS 체크리스트

| # | 확인 | 통과 기준 |
|---|---|---|
| 1 | 모든 `<img>`에 `width`·`height` 또는 `aspect-ratio` | 크기 미지정 이미지 0건 |
| 2 | 나중에 삽입되는 UI(배너·공지·쿠키·컨트롤 열)의 자리 예약 | 초기 CSS에 높이·위치 확정 |
| 3 | 웹폰트: `preload` + `font-display` + 크기 보정 | FOUT로 인한 shift 0 또는 허용치 |
| 4 | `layout-shifts` 원인 요소 확인 | 요소 이름을 기록 |
| 5 | 3회 중앙값이 0.1 이하 | 중앙값 0.1000 이하 |
| 6 | shift가 0인 페이지도 원인 배제를 기록 | "원인 요소 없음" |

---

# 5장 — INP와 랩 대리 지표 TBT

## 5.1 INP가 재는 것

INP(Interaction to Next Paint)는 사용자가 페이지와 **상호작용한 뒤 화면이 다음 반응을 그리는 시각까지의 지연**입니다(사양: web.dev INP — https://web.dev/articles/inp, 2026-12-18 확인). 클릭·탭·키 입력 같은 상호작용이 대상이고, 페이지 수명 동안 일어난 거의 모든 상호작용 중 **가장 늦은 값**(아주 드문 이상치는 제외)을 INP로 봅니다.

INP는 한 번의 상호작용을 세 구간으로 쪼갭니다.

> **INP = Input Delay + Processing Duration + Presentation Delay**

| 구간 | 뜻 | 커지는 원인 |
|---|---|---|
| **Input Delay** | 이벤트가 발생한 순간부터 핸들러가 실행을 시작할 때까지 | 메인 스레드가 다른 작업(긴 스크립트·파싱·레이아웃)으로 바빠 대기 |
| **Processing Duration** | 이벤트 핸들러들이 실행되는 시간 | 핸들러 안의 동기 연산·DOM 조작·네트워크 대기 |
| **Presentation Delay** | 핸들러가 끝난 뒤 브라우저가 다음 프레임을 그릴 때까지 | 스타일 계산·레이아웃·페인트 비용, 큰 DOM 변경 |

합격선은 **≤ 200ms**(좋음), 200ms 초과~500ms(개선 필요), 500ms 초과(나쁨)입니다.

## 5.2 Lighthouse는 INP를 재지 않는다

Lighthouse는 페이지를 불러오고 **가만히 지켜봅니다.** 버튼을 누르지 않고, 글자를 입력하지 않습니다. 그러니 클릭 핸들러의 실행 시간은 Lighthouse 점수에 들어갈 방법이 없습니다. 대신 Lighthouse는 로딩 중 메인 스레드가 얼마나 막혔는지를 **TBT(Total Blocking Time)** 로 잽니다.

- **롱태스크(long task)**: 메인 스레드를 **50ms를 초과**해 점유한 작업. 브라우저·PerformanceObserver의 정의입니다.
- **TBT**: FCP 이후부터 TTI까지의 롱태스크마다 `(지속시간 − 50ms)`를 더한 값. 예를 들어 130ms 롱태스크 하나는 80ms를 TBT에 더합니다.
- Lighthouse 기준 TBT 좋음 ≤ 200ms, 개선 필요 200~600ms, 나쁨 > 600ms.

TBT는 "로딩 중에 사용자가 눌렀다면 얼마나 기다렸을까"(주로 Input Delay)에 대한 대리 지표입니다. **이미 로딩이 끝난 뒤의 클릭 핸들러 비용(Processing·Presentation Delay)은 TBT에 잡히지 않습니다.** 이 간극을 실측으로 확인해 봅시다.

여기서 이름을 분명히 하고 갑니다. 아래에서 재는 값은 **랩 대리지표**이지 필드 INP가 아닙니다.

| 값 | 무엇을 재나 | 어느 구간을 덮나 | 이 책에서 부르는 이름 |
|---|---|---|---|
| **TBT** | 로딩 중 롱태스크가 50ms를 넘긴 시간의 합 | FCP~TTI(로딩 구간) | 랩 대리지표 TBT |
| **랩 클릭 응답 지연** | Playwright가 보낸 클릭 1회의 `duration`(입력→다음 페인트) | 클릭 1회 | 랩 클릭 응답 지연(Event Timing) |
| **필드 INP** | 방문 동안 일어난 상호작용 중 가장 늦은 값(이상치 제외), 방문별로 모아 **p75** | 페이지 생애 전체 | 필드 INP p75 |

## 5.3 랩 실측 — TBT는 통과인데 랩 클릭 응답은 360ms

결함 판 `slow.html`의 `#buy` 버튼에는 350ms 동안 메인 스레드를 붙잡는 핸들러가 있습니다.

```js
// 결함 3: 클릭 핸들러가 메인 스레드를 오래 잡는다(랩 TBT·INP 악화).
var buy = document.getElementById('buy');
buy.addEventListener('click', function () {
  var t = performance.now();
  while (performance.now() - t < 350) {}   // 350ms 동기 대기
  var d = document.createElement('div');
  d.textContent = '담았습니다.';
  buy.after(d);
});
```

Lighthouse(2장)에서 이 페이지의 TBT는 **73 · 53 · 72ms(3회 중앙값 72ms, 편차 큼)** 로 "좋음"이었습니다. 그런데 같은 페이지를 Playwright로 실제 클릭(CPU 4배 감속, 412×823)해 Event Timing으로 재면 이렇습니다. 유효 회차 최소 기준은 **3회 측정 중 2회 이상**입니다. 한 회차에 Event Timing `click` 항목이 1건 이상 기록되면 유효 회차, 없으면 계측 미기록 회차입니다. 유효 회차가 2회보다 적으면 중앙값을 내지 않고 `보류`로 적습니다(5.4 `measure_inp.cjs`의 `MIN_VALID_RUNS = 2`, `summarize()`).

| 픽스처 | 회차 | 클릭 → 다음 페인트 (Event Timing duration) | 클릭 때 롱태스크 | 로딩 중 롱태스크 | Lighthouse TBT |
|---|---:|---:|---:|---:|---:|
| `slow.html` | 1 | **392ms** | 384ms | 0건 | 73ms |
| | 2 | **360ms** | 357ms | 0건 | 53ms |
| | 3 | **360ms** | 355ms | 0건 | 72ms |
| | **중앙값** (유효 3/3) | **360ms** | | | **72ms** |
| `fast.html` | 1 | **16ms** | 0건 | 0건 | 4ms |
| | 2 | **계측 미기록** | 0건 | 0건 | 28ms |
| | 3 | **계측 미기록** | 0건 | 0건 | 49ms |
| | **판정** (유효 1/3) | **보류** — 유효 2회 미만 | | | |

> 표의 `로딩 중 롱태스크`는 클릭 직전에 센 값(`measure_inp.cjs`의 `loadLongTasks`)입니다. 기계·회차에 따라 로딩 구간에 롱태스크가 1건 이상 잡힐 수 있으므로, 결함 판의 0건은 이 책 회차의 값으로 읽습니다. `클릭 때 롱태스크`는 클릭 전후 배열에서 클릭 시각에 잡힌 값입니다. 고친 판 run2·run3의 **계측 미기록**은 Event Timing 항목이 보고되지 않았다는 뜻입니다. 그 회차의 대상 도달·가시성·관찰기 설치 시점 같은 계측 조건 확인 근거가 보존되지 않았으므로 **16ms 미만으로 단정하지 않고 값·중앙값·합격 판단에도 넣지 않습니다.** 유효 회차 최소 기준은 3회 중 **2회**이며, 유효 회차가 1회뿐인 `fast.html`은 중앙값 대신 **보류**입니다.

- **결함 판: 랩 TBT 72ms(통과) vs 랩 클릭 응답 지연 360ms.** 같은 페이지인데 두 숫자가 정반대 방향입니다. 360ms는 필드 INP 합격선(200ms)과 같은 경계에 놓고 보면 "개선 필요" 구간에 해당하지만, **필드 INP p75가 아니라 랩에서 클릭 한 번을 잰 값**입니다.
- **기록이 없다고 바로 "정상"이라 쓰지 않습니다.** Event Timing 항목이 비어 있을 때는 먼저 **계측 조건**을 하나씩 확인합니다.
  1. **`durationThreshold`**: 기본값은 **104ms**이고, 옵저버에서 내릴 수 있는 최소값이 **16ms**입니다(사양: Event Timing — https://w3c.github.io/event-timing/, 2026-12-18 확인). 이 스크립트는 `durationThreshold: 16`을 명시했습니다. 16ms 미만 duration은 어떤 설정에서도 기록되지 않습니다.
  2. **상호작용이 실제로 발생했는지**: 버튼이 다른 요소에 가려졌거나 `pointer-events: none`이면 클릭 이벤트가 대상에 도달하지 않습니다. `page.click('#buy')`이 성공했는지, 좌표의 실제 대상이 `#buy`인지 확인합니다.
  3. **페이지가 보이는 상태였는지**: 백그라운드 탭·비활성 문서에서는 이벤트 항목이 전달되지 않을 수 있습니다. 클릭은 foreground에서 보냅니다.
  4. **`buffered`의 한계**: `buffered: true`는 **과거 항목을 기본 104ms 기준으로만** 돌려줍니다. 옵저버를 늦게 붙였거나 클릭 뒤 페이지를 이동했다면 항목을 놓칩니다.
  5. 위 네 가지를 확인하고 그 근거(대상 도달, 페이지 가시성, 관찰기 설정·설치 시점)를 함께 남긴 회차에서만 기록 없음을 **"16ms 미만"** 으로 해석할 수 있습니다. 이 책의 고친 판 run2·run3은 그 확인 근거가 보존되지 않았으므로, 기록이 없었다는 사실만 남기고 **"계측 미기록"** 으로 적습니다. 계측 미기록 회차는 값·중앙값·합격 판단에 넣지 않으며, 유효 회차가 2회(3회 중 최소 2회)보다 적으면 중앙값·판정 대신 `보류`로 적습니다.
- 클릭 때 잡힌 롱태스크 355~384ms는 핸들러의 350ms 루프와 거의 일치합니다. `performance.now()`는 벽시계 시각이므로 CPU 4배 감속이어도 루프는 벽시계 350ms에서 멈춥니다(고정 벽시계 작업은 CPU 감속으로 길어지지 않습니다). 클릭 응답 360~392ms는 이 350ms에 처리·다음 프레임 페인트 대기가 더해진 값입니다. CPU 감속은 이 루프 자체가 아니라 주변 스크립트 실행·페인트 시간에 영향을 줍니다.

## 5.4 실제 클릭을 재는 스크립트

Lighthouse가 못 재는 부분을 Playwright 1.65.2로 채웁니다. `page.click('#buy')`로 진짜 입력을 보내고, Event Timing의 `click` 항목 `duration`을 읽습니다.

```js
// measure_inp.cjs — 실제 클릭을 보내 랩 클릭 응답 지연(Event Timing duration)을 3회 잰다.
// 실행: npm i -D playwright && npx playwright install chromium
//       node measure_inp.cjs
const CHROME = process.env.CHROME_PATH; // 비우면 Playwright 기본 chromium 사용
const MIN_VALID_RUNS = 2;   // 3회 측정 중 최소 2회 이상 유효해야 중앙값·합격 판정을 낸다
const PASS_MS = 200;        // 랩 클릭 응답 지연 합격선(≤ 200ms)
const CASES = [
  { label: 'slow', url: 'http://127.0.0.1:8765/slow.html', wait: 3200 },
  { label: 'fast', url: 'http://127.0.0.1:8765/fast.html', wait: 3200 },
];

const median = (xs) => {
  const s = [...xs].sort((a, b) => a - b);
  const m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
};

// 회차별 기록을 모아 유효 회차 수와 중앙값·합격 판정을 낸다.
// 유효 회차 = Event Timing의 click 항목이 1건 이상 기록된 회차(미기록 회차는 값에 넣지 않는다).
// 유효 회차가 MIN_VALID_RUNS(2회)보다 적으면 중앙값과 판정을 내지 않고 '보류'를 돌려준다.
const summarize = (runs) => {
  const validRuns = runs.filter((r) => r.clickDurations.length > 0).length;
  const missingRuns = runs.length - validRuns;
  if (validRuns < MIN_VALID_RUNS) {
    return { validRuns, missingRuns, median: '보류', judgment: '보류' };
  }
  const vals = runs.flatMap((r) => r.clickDurations);
  const med = median(vals);
  return { validRuns, missingRuns, median: med, judgment: med <= PASS_MS ? '통과' : '미달' };
};

async function main() {
  const { chromium } = require('playwright');
  const browser = await chromium.launch({
    ...(CHROME ? { executablePath: CHROME } : {}),
    headless: true,
    args: ['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage'],
  });
  const out = {};
  for (const c of CASES) {
    out[c.label] = [];
    for (let i = 1; i <= 3; i++) {
      const ctx = await browser.newContext({
        viewport: { width: 412, height: 823 },
        deviceScaleFactor: 1.75,
      });
      const page = await ctx.newPage();
      const cdp = await ctx.newCDPSession(page);
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });

      await page.addInitScript(() => {
        window.__ev = [];
        window.__lt = [];
        new PerformanceObserver((list) => {
          for (const e of list.getEntries()) {
            if (e.entryType === 'event' && e.name === 'click') {
              window.__ev.push({ duration: e.duration, processingStart: e.processingStart, startTime: e.startTime });
            }
          }
        }).observe({ type: 'event', buffered: true, durationThreshold: 16 });
        new PerformanceObserver((list) => {
          for (const e of list.getEntries()) {
            window.__lt.push({ startTime: e.startTime, duration: e.duration });
          }
        }).observe({ type: 'longtask', buffered: true });
      });

      await page.goto(c.url, { waitUntil: 'load' });
      await page.waitForTimeout(c.wait); // 로딩 중 롱태스크가 끝난 뒤 클릭한다
      // 클릭 직전에 롱태스크를 세어 둔다 — 클릭 전(로딩 중)과 후를 나누기 위해서다
      const before = await page.evaluate(() => ({
        ltCount: window.__lt.length,
        ltTotal: window.__lt.reduce((s, e) => s + e.duration, 0),
      }));
      await page.click('#buy');
      await page.waitForTimeout(1200);   // 다음 페인트까지 기다린다
      const r = await page.evaluate(() => ({ ev: window.__ev, lt: window.__lt }));
      out[c.label].push({
        run: i,
        clickDurations: r.ev.map((e) => Math.round(e.duration)),
        longTasks: r.lt.map((e) => Math.round(e.duration)),
        loadLongTasks: before.ltCount,          // 클릭 전(로딩 구간) 롱태스크 건수
        loadLongTaskTotal: Math.round(before.ltTotal),
      });
      await ctx.close();
    }
    // 유효 회차가 MIN_VALID_RUNS(2회)보다 적으면 median·judgment 자리에 '보류'가 들어간다
    out[c.label + '_summary'] = summarize(out[c.label]);
  }
  console.log(JSON.stringify(out, null, 2));
  await browser.close();
}

if (require.main === module) main();
module.exports = { summarize, median, MIN_VALID_RUNS, PASS_MS };
```

**읽을 때 주의할 점 여섯 가지.**

1. **클릭 전에 로딩 롱태스크가 끝나기를 기다립니다**(`wait: 3200`). 로딩 중에 누르면 Input Delay가 섞여 값이 과대해집니다. 로딩 후 반응성을 재려면 충분히 기다린 뒤 클릭합니다.
2. **이벤트 항목의 `duration`은 입력 시각부터 다음 페인트까지**입니다. INP를 이루는 한 상호작용과 같은 구간 정의를 씁니다. 다만 필드 INP는 방문마다 가장 늦은 상호작용을 골라 모은 **p75**이고, 여기서 재는 값은 클릭 1회입니다. 상호작용이 많은 페이지에서는 여러 버튼·입력을 시나리오로 클릭해 봐야 합니다.
3. **CPU 4배 감속**은 Lighthouse 모바일과 맞추기 위함입니다(`Emulation.setCPUThrottlingRate`). 다만 `performance.now()` 기반 벽시계 루프는 감속 여부와 관계없이 350ms에서 멈추므로(5.3), 감속을 풀어도 이 루프 자체는 짧아지지 않습니다. 감속은 루프 주변의 스크립트 처리·페인트 시간에 영향을 줍니다.
4. **기록이 없을 때는 계측 조건부터 봅니다**(`durationThreshold` 16ms 명시, 클릭이 대상에 도달했는지, 페이지가 보이는 상태였는지, `buffered`로 과거 항목을 놓치지 않았는지). 조건을 확인한 근거를 남긴 회차에서만 기록 없음을 "16ms 미만"으로 해석할 수 있습니다. 이 책의 고친 판 run2·run3은 확인 근거가 보존되지 않아 **"계측 미기록"** 으로 적으며, 기록 없음을 곧바로 "통과"로 쓰지 않습니다.
5. **롱태스크는 클릭 전후를 나눠 셉니다.** 위 코드는 클릭 직전에 `before.ltCount`를 찍어 로딩 구간 롱태스크를 따로 남깁니다(5.3 표의 `로딩 중 롱태스크` 열). 로딩 중 롱태스크는 기계·회차에 따라 0건이거나 1건 잡힐 수 있으므로, 결함 판의 "0건"은 이 책 회차의 값으로 읽습니다.
6. **유효 회차가 2회 미만이면 중앙값 대신 `'보류'`를 출력합니다.** `summarize()`는 회차별 `clickDurations`를 세어 유효 회차(`validRuns`)·미기록 회차(`missingRuns`)를 함께 남기고, `validRuns < MIN_VALID_RUNS`(2)이면 `median: '보류'`, `judgment: '보류'`를 돌려줍니다. 최소 기준을 충족하면 유효 회차 값만 모은 중앙값과 합격선(≤ 200ms) 대비 `통과`/`미달`을 함께 출력합니다. 3회 중 1회만 기록된 입력은 그 1회 값(예: 16ms)으로 통과 판정을 내리지 않습니다.

## 5.5 롱태스크를 직접 관찰하기

로딩 중이든 상호작용 중이든 50ms를 넘는 작업을 찾으려면 `longtask` 항목을 봅니다.

```js
new PerformanceObserver((list) => {
  for (const e of list.getEntries()) {
    if (e.duration > 50) {
      console.log('롱태스크', Math.round(e.duration) + 'ms', '시작', Math.round(e.startTime) + 'ms', e.attribution?.[0]?.containerName ?? '');
    }
  }
}).observe({ type: 'longtask', buffered: true });
```

**50ms가 기준인 이유**: 브라우저가 입력에 반응해 다음 프레임을 그릴 여유를 남기려면, 한 번의 작업이 50ms를 넘지 않아야 한다는 것이 사용자 경험 연구에서 나온 실용 기준입니다. 이 기준을 넘기면 사용자가 그 사이에 눌렀을 때 Input Delay가 생깁니다.

## 5.6 로딩 롱태스크(TBT)가 큰 페이지의 처방 — 합성 참고 예시

로컬 픽스처의 TBT는 72ms로 작았지만, 운영 사이트는 그렇지 않은 경우가 많습니다. 3.7의 **공개 출간용 일반화 합성 참고 예시**(가상의 지도·대시보드형 웹앱 3개 화면)에서 TBT는 **58ms · 386ms · 892ms**로 **약 15배**(892 ÷ 58) 차이가 났습니다. 무거운 화면(892ms)은 "나쁨"(> 600ms) 구간이고, 회차별로 748ms → 892ms → 1,041ms였습니다. 메인 스레드 작업 분해를 보면:

- Script Evaluation이 가장 큼(화면별 268~1,344ms)
- Style & Layout 142~412ms, GC 88~246ms가 뒤를 이음
- 흔한 최대 병목: **지도·차트 라이브러리 번들 214KB가 렌더 차단 스크립트로 620~780ms**, 그 위에 화면별 초기 데이터 스크립트 96KB가 480ms 더해짐
- 미사용 JS: 132~176KB(번들 208KB 중 대부분이 이 화면에 필요 없음)

**처방 순서** (TBT/INP 공통):

1. **번들 줄이기**: 이 화면에 필요한 모듈만 import한다. 쓰지 않는 코드가 번들의 70%면, 그 코드의 파싱·평가 시간이 그대로 TBT가 된다.
2. **작업 쪼개기**: 한 번에 50ms 넘게 걸리는 초기화를 여러 덩어리로 나눠 `setTimeout`·`scheduler.yield()`·`requestIdleCallback` 사이에 숨을 준다.
3. **필요할 때 로드**: 첫 화면에 꼭 필요한 것만 먼저 실행하고, 3D·차트·지연 영역은 보이거나 눌렀을 때 동적 `import()`.
4. **DOM 크기 줄이기**: 이 책의 `slow.html`도 카드 60개로 DOM 189개를 만들며 Style & Layout이 163~230ms(3회, 중앙값 166ms) 걸렸다. 화면 밖 목록은 페이지네이션·`content-visibility: auto`로 미룬다.

## 5.7 클릭 핸들러의 처방

| 패턴 | 문제 | 고치기 |
|---|---|---|
| 핸들러 안 동기 루프·무거운 계산(350ms) | Processing Duration이 그대로 INP | 계산을 쪼개거나 Worker로 옮긴다. 최소한 `await new Promise(r => setTimeout(r))`로 양보 |
| 핸들러 안에서 레이아웃 읽고 쓰기 반복 | 강제 동기 레이아웃(thrashing)으로 Processing·Presentation Delay | 읽기는 먼저 모아서, 쓰기는 `requestAnimationFrame` 뒤로 |
| 클릭 후 큰 DOM을 한 번에 추가 | Presentation Delay | 다음 프레임에 그리거나, 작은 단위로 나눠 점진 렌더 |
| "담았습니다" 같은 즉시 피드백이 늦음 | 사용자는 반응 없음으로 느낌 | **낙관적 UI**: 먼저 표시(작은 변경) → 서버 응답 뒤 확정 |
| 이벤트 위임 대신 수십 개 리스너 | 리스너마다 처리 비용 | 컨테이너 한 곳에 위임 |

```js
// 고친 판: 작은 반응(DOM 변경)을 먼저 넣고, 무거운 일은 다음 작업으로 미룬다
buy.addEventListener('click', async () => {
  const d = document.createElement('div');
  d.textContent = '담았습니다.';
  buy.after(d);                       // DOM에 반영 — 언제 페인트될지는 보장되지 않는다(보통 다음 프레임)
  await new Promise((r) => setTimeout(r, 0));  // 브라우저가 다른 작업을 처리하고 페인트할 기회를 준다
  await updateCartInBackground();      // 무거운 계산·동기화는 뒤 작업으로 분리
});
```

**`setTimeout(r, 0)`은 "페인트가 먼저 끝났다"는 보장이 아닙니다.** DOM 삽입과 화면 페인트는 다른 단계이고, 0ms 타이머는 브라우저에 **페인트할 기회를 제공**할 뿐입니다. 같은 태스크에 다른 작업이 밀려 있으면 콜백이 페인트 전에 먼저 실행될 수도 있습니다. `requestAnimationFrame`도 같습니다 — 콜백이 불리는 시점은 '다음 프레임을 그리기 직전'이고, 그 프레임의 페인트가 끝나고 나서 다음 rAF가 불린다는 보장은 없습니다. 다만 스타일·레이아웃 계산이 끝난 뒤에 시작하는 편이 낫기 때문에, 프레임 경계를 기준으로 분리할 때는 rAF를 씁니다. 어느 쪽도 "실제 페인트가 끝났다"를 확정해 주지 않습니다.

```js
// 프레임 경계 기준 분리: 다음 프레임 뒤에 무거운 작업을 시작한다
buy.addEventListener('click', () => {
  const d = document.createElement('div');
  d.textContent = '담았습니다.';
  buy.after(d);
  requestAnimationFrame(() => {
    // 두 번째 rAF는 '그 다음 프레임 직전'을 뜻할 뿐, 실제 페인트가 끝났다는 보장은 아니다
    requestAnimationFrame(() => updateCartInBackground());
  });
});
```

**실제로 화면이 먼저 그려졌는지 확인하는 방법**: 개발자 도구 Performance 패널에서 클릭 이벤트 종료 시각과 다음 Paint/Frame 시각을 비교하거나, Event Timing(`event` 항목)으로 응답 지연을 측정합니다(5.4). `requestAnimationFrame` 콜백 안에서 `performance.now()`를 기록해 페인트 전후 프레임 시각을 비교할 수도 있지만, **주장하려면 그 측정 결과를 함께 남겨야 합니다.** 이 책에서는 `setTimeout(0)`·rAF 분리 패턴의 프레임 순서를 실제로 계측하지 않았으므로, "페인트할 기회를 제공한다"는 표현까지만 씁니다.

## 5.8 필드에서 INP를 보는 법

랩에는 사용자가 없으니, 진짜 INP는 필드(RUM)에서 봅니다. 판정에 쓰는 값은 방문별 INP를 모은 **p75**입니다. `web-vitals` 라이브러리의 `onINP`로 INP 값을 모으되, **서버로 보내는 값은 아래 허용목록의 지표 값, 사전에 정한 비식별 분류, 그리고 중복 제거용 가명성 지표 키 `metric.id`만**으로 제한합니다. 원시 경로·쿼리·요소 선택자(`interactionTarget`)·요소·자원 주소·`attribution` 전체는 보내지 않습니다. 다만 `metric.id`는 방문 단위로 생성되는 고유 키이고 HTTP 요청에는 클라이언트 IP·서버/프록시 접근 로그가 수반되므로, 서버 측 최소화가 함께 필요합니다(아래).

```js
// inp-rum.mjs — INP 값을 허용목록 필드만 골라 집계 엔드포인트로 보낸다.
// npm i web-vitals@4.2.4
import { onINP } from 'web-vitals/attribution';

// 사전에 정한 비식별 라우트 이름만 쓴다. 원시 경로·쿼리·ID는 보내지 않는다.
const ROUTES = [
  [/^\/$/, 'home'],
  [/^\/items\/[^/]+\/?$/, 'item_detail'],
  [/^\/cart\/?$/, 'cart'],
  [/^\/checkout\/?$/, 'checkout'],
];
const routeGroup = (pathname) => (ROUTES.find(([re]) => re.test(pathname)) || [null, 'other'])[1];
const deviceClass = () => (matchMedia('(pointer: coarse)').matches ? 'touch' : 'desktop');
const loadState = () => document.readyState;   // 'loading' | 'interactive' | 'complete'

// 같은 출처로만 보낸다. 쿠키(Cookie 헤더)와 리퍼러(Referer 헤더)를 싣지 않는다.
// 단, 이 설정은 본문의 metric.id와 클라이언트 IP·서버 접근 로그까지 지우지 않는다(서버 측 최소화 필요).
function post(body) {
  return fetch('/rum/vitals', {
    method: 'POST',
    body,
    keepalive: true,                  // 페이지가 숨겨진 뒤에도 전송을 마칠 수 있게 한다
    credentials: 'omit',              // Cookie 헤더를 붙이지 않는다(세션 값 차단)
    referrerPolicy: 'no-referrer',    // Referer 헤더를 붙이지 않는다(원시 경로·쿼리 차단)
    mode: 'same-origin',
    cache: 'no-store',
    headers: { 'Content-Type': 'application/json' },
  }).catch(() => {});
}

// 같은 방문·같은 지표(name+id)의 같은 값은 다시 보내지 않는다(중복 보고 방지).
const lastSent = new Map();

function send(metric) {
  const key = `${metric.name}:${metric.id}`;
  if (lastSent.get(key) === metric.value) return;
  lastSent.set(key, metric.value);

  // 허용목록만 본문에 넣는다. metric.attribution 은 통째로 넣지 않는다.
  const body = JSON.stringify({
    name: metric.name,                // 'INP'
    value: metric.value,              // ms
    delta: metric.delta,              // 같은 id의 이전 보고 대비 증가분
    rating: metric.rating,            // 'good' | 'needs-improvement' | 'poor'
    id: metric.id,                    // 중복 제거용 가명성 지표 키(방문 단위 고유 값)
    navigationType: metric.navigationType, // 'navigate' | 'reload' | 'back-forward' | 'prerender'
    routeGroup: routeGroup(location.pathname), // 사전에 정한 비식별 라우트 이름
    deviceClass: deviceClass(),       // 'touch' | 'desktop'
    loadState: loadState(),           // 'loading' | 'interactive' | 'complete'
  });
  post(body);
}

onINP(send);
```

**전송 헤더도 개인정보입니다 — `sendBeacon`을 쓰지 않는 이유.** 본문을 허용목록으로 줄여도, 브라우저는 같은 출처로 보내는 요청에 `Referer`(현재 페이지의 원시 경로·쿼리)와 `Cookie`(세션 값)를 스스로 붙입니다. 이 책은 로컬 HTTP 서버와 Chromium을 띄워 `/items/999?token=secret_abc`·`session=secret_sess_123` 상태에서 두 방식을 실제로 실행해 확인했습니다.

| 전송 방식 | 본문(허용목록 9개 필드) | `Referer` 헤더 | `Cookie` 헤더 |
|---|---|---|---|
| `navigator.sendBeacon('/rum/vitals', blob)` | 허용목록 9개 필드만 | `http://127.0.0.1:8899/items/999?token=secret_abc&snip=…` — **원시 경로·쿼리 그대로** | `session=secret_sess_123` — **세션 값 그대로** |
| `fetch(…, {credentials:'omit', referrerPolicy:'no-referrer', keepalive:true})` | 허용목록 9개 필드만(`metric.id` 포함) | 없음 | 없음 |

`sendBeacon`은 요청 헤더를 바꿀 수 없어 이 문제를 고칠 수 없습니다. 그래서 위 `post()`처럼 `fetch`로 보내고 **`credentials: 'omit'`으로 쿠키를, `referrerPolicy: 'no-referrer'`로 리퍼러를 끕니다.** 같은 조건에서 새 방식은 `Referer`·`Cookie`가 모두 사라졌고, 본문은 9개 필드 그대로였습니다(로컬 서버 수신 기록). `Origin` 헤더는 `http://127.0.0.1:8899`처럼 출처(스킴·호스트·포트)만 실립니다. `keepalive: true`는 페이지가 숨겨진 뒤에도 전송을 마치게 하며, 이 옵션의 본문 상한은 64KB입니다(9개 필드라 넉넉합니다).

**이 설정이 지우지 않는 것 — `metric.id`·클라이언트 IP·접근 로그.** `credentials: 'omit'`과 `referrerPolicy: 'no-referrer'`는 `Cookie`·`Referer` 헤더 전송을 줄일 뿐, 전송 페이로드에 들어가는 `metric.id`나 HTTP 요청에 수반되는 클라이언트 IP·서버/프록시 접근 로그까지 자동으로 제거하지 않습니다. `metric.id`는 같은 방문·같은 지표의 중복 보고를 묶어 제거하기 위한 **가명성 지표 키**입니다(무작위 고유 값이지만 방문을 구분할 수 있음). 따라서 서버/프록시 측에서 ① 클라이언트 IP와 접근 로그의 익명화·마스킹(또는 미저장), ② 원시 이벤트·IP·접근 로그의 보관 기간 제한(예: 30일, 이후 집계만 보존), ③ 접근 권한 통제, ④ 재식별 위험 검토와 최소화(예: 희소 조합 억제·표본 하한)를 수행해야 합니다. 이 책의 로컬 확인은 브라우저가 보내는 본문·헤더 범위이며, 서버·프록시의 IP·접근 로그 처리는 확인 범위 밖입니다.

> **확인 범위** — 확인한 것은 전송 경로(본문·헤더)이고, INP 콜백 자체는 이 확인 환경의 headless Chromium이 보고하지 않아 `send()`에 같은 형태의 metric 객체를 넘겨 실행했습니다(전송 코드는 위 스니펫 그대로). LCP·CLS 스니펫(10.5)은 실제 `web-vitals` 4.2.4 콜백으로 끝까지 돌려 같은 결과를 얻었습니다.

**전송 본문 필드 표(§5.8·§10.5 공통 허용목록 — 코드의 `send()`가 보내는 필드와 정확히 같습니다)**

| 필드 | 내용 | 성격 |
|---|---|---|
| `name` | `'LCP'`·`'INP'`·`'CLS'` | 지표 이름 |
| `value` | 지표 값(LCP·INP는 ms, CLS는 무단위) | 수치 |
| `delta` | 같은 `id`의 이전 보고 대비 증가분 | 수치 |
| `rating` | `'good'`·`'needs-improvement'`·`'poor'` | 등급 |
| `id` | 라이브러리가 만든 방문 묶음 키(무작위 고유 값 `metric.id`) | **가명성 지표 키** — 중복 제거용(익명 값이 아님) |
| `navigationType` | `'navigate'`·`'reload'`·`'back-forward'` 등 | 비식별 분류 |
| `routeGroup` | 사전에 정한 라우트 이름(`home`·`item_detail`·`cart`·`checkout`·`other`) | 비식별 분류 |
| `deviceClass` | `'touch'`·`'desktop'` | 비식별 분류 |
| `loadState` | `document.readyState` 값 | 비식별 분류 |

**같은 `id`의 반복 보고 처리** — 같은 방문·같은 `name`+`id`로 보고가 여러 번 올 수 있습니다(예: hidden → 다시 보임, bfcache 복원). 클라이언트는 같은 `name`+`id`의 같은 `value`를 다시 보내지 않고(위 `lastSent`), 서버는 **`name`+`id`별 마지막 `value` 1건**만 그 방문의 값으로 집계합니다. `delta`는 변경 흐름 확인용이며 `value`에 다시 더하지 않습니다.

**상세 진단(`attribution`)은 로컬 확인 전용 — 외부 전송 금지.** `interactionTarget`(요소 선택자 문자열)에는 ID·속성처럼 식별 문자열이 들어갈 수 있고, `attribution` 전체에는 요소 객체·자원 주소가 들어 있습니다. "어느 버튼이, 어느 구간에서 느린지"를 찾는 진단은 아래처럼 콘솔에서만 보고 서버로 보내지 않습니다(로컬 디버깅 전용).

```js
// 로컬 진단 예제 — console.debug 로만 확인한다. 어떤 값도 외부로 보내지 않는다.
import { onINP } from 'web-vitals/attribution';
onINP((metric) => {
  const a = metric.attribution || {};
  console.debug('[INP 로컬 진단]', {
    value: metric.value,
    target: a.interactionTarget,            // 선택자 — 로컬 확인 전용, 서버 전송 금지
    type: a.interactionType,                // 'pointer' | 'keyboard'
    inputDelay: a.inputDelay,
    processingDuration: a.processingDuration,
    presentationDelay: a.presentationDelay,
    loadState: a.loadState,
  });
});
```

상호작용이 한 번도 없는 방문은 INP가 보고되지 않으므로, 수집 건수 0을 "INP 좋음"으로 읽지 않습니다.

## 5.9 메인 스레드를 비우는 기법 — 양보와 스케줄링

TBT도 INP도 결국 **메인 스레드를 한 번에 얼마나 오래 잡는가**의 문제입니다. 브라우저는 한 스레드에서 자바스크립트 실행·스타일 계산·레이아웃·페인트를 차례로 합니다. 어떤 작업이 50ms를 넘기면 그 사이 들어온 입력은 기다립니다. 그래서 "일을 쪼개서 스레드를 돌려준다"는 습관이 중요합니다.

### 양보(yield)의 기본

```js
// 한 번에 50ms를 넘길 것 같으면, 12~20ms 단위로 끊고 제어를 돌려준다
async function processInChunks(items, workFn, chunkMs = 12) {
  let start = performance.now();
  for (let i = 0; i < items.length; i++) {
    workFn(items[i]);
    if (performance.now() - start > chunkMs) {
      await new Promise((r) => setTimeout(r, 0)); // 다음 태스크로 양보
      start = performance.now();
    }
  }
}
```

| 기법 | 언제 | 주의 |
|---|---|---|
| `setTimeout(r, 0)`로 양보 | 가장 호환적인 방법 | 양보 뒤 새 태스크로 시작 |
| `scheduler.yield()` | 최신 브라우저에서 "남은 일을 같은 우선순위로 이어서" | 미지원 브라우저 폴백 필요 |
| `requestIdleCallback` | 화면에 급하지 않은 일(분석·프리페치) | 브라우저가 빈 시간이 있을 때만 실행 |
| `requestAnimationFrame` | 화면 갱신 직전에 DOM 쓰기 | 콜백 안에서 무거운 계산 금지 |
| Web Worker | 순수 계산(정렬·암호화·이미지 처리) | DOM 접근 불가. 메시지 복사 비용 |
| `startTransition`(UI 프레임워크) | 렌더를 낮은 우선순위로 | 프레임워크 지원 여부 확인 |

### DOM 읽기·쓰기를 분리한다

핸들러 안에서 `offsetHeight`를 읽고 `style.width`를 쓰고 다시 읽는 식으로 반복하면, 브라우저는 읽을 때마다 레이아웃을 다시 계산합니다(강제 동기 레이아웃). 읽기는 먼저 몰아서 하고, 쓰기는 `requestAnimationFrame` 뒤로 모읍니다.

```js
// 나쁜 예: 읽을 때마다 레이아웃 재계산
box.style.width = box.offsetWidth + 10 + 'px';
box.style.height = box.offsetHeight + 10 + 'px';

// 좋은 예: 읽기 먼저, 쓰기 나중
const w = box.offsetWidth, h = box.offsetHeight;
requestAnimationFrame(() => {
  box.style.width = w + 10 + 'px';
  box.style.height = h + 10 + 'px';
});
```

### 즉시 피드백 — 낙관적 UI

사용자가 누른 순간 반응이 보이지 않으면, 실제 처리 시간이 50ms여도 "느리다"고 느낍니다. 버튼을 누르면 **스피너·"처리 중"·버튼 상태 변경 같은 작은 DOM 변경을 먼저** 그리고, 계산·요청·화면 갱신은 그 뒤에 합니다. 단, 결제처럼 중복 실행이 위험한 동작은 "처리 중" 상태에서 버튼을 비활성화해 두 번 눌림을 막아야 합니다(7호의 결제 검증과 겹치는 대목).

### 양보를 넣었는지 확인하는 법

5.4의 `measure_inp.cjs`를 전후로 돌립니다. 클릭 지연의 **Processing Duration**이 줄고 **Presentation Delay**가 늘지 않았는지 봅니다. 롱태스크가 50ms 미만 여러 개로 쪼개졌으면 잘한 것입니다.

## 5.10 INP 판정 체크리스트

| # | 확인 | 통과 기준 |
|---|---|---|
| 1 | TBT 3회 중앙값 | ≤ 200ms |
| 2 | 대표 버튼·입력 3개 이상 랩 클릭 응답 지연 측정(Playwright) | 유효 회차(3회 중 최소 2회) 중앙값 ≤ 200ms(유효 회차가 2회 미만이면 보류) |
| 3 | 50ms 초과 롱태스크 목록 | 원인 스크립트를 이름으로 적음 |
| 4 | 핸들러 안 동기 루프·강제 레이아웃 | 0건 |
| 5 | 즉시 피드백(낙관적 UI) | 클릭 → 첫 표시 ≤ 100ms |
| 6 | 필드 INP p75(있으면) | ≤ 200ms · 없으면 `미측정/보류` |

---

# 6장 — 리소스 예산: 얼마까지 받을 것인가

## 6.1 예산이 필요한 이유 — 숫자로 계산한다

성능을 "코드가 빠른가"의 문제로만 보면, 페이지는 매 기능마다 조금씩 무거워집니다. 이미지 하나, 폰트 하나, 분석 스크립트 하나가 각각 "별것 아니다"라고 통과되다가 어느 날 LCP가 4초가 됩니다. **리소스 예산(Resource Budget)** 은 "첫 진입에 이만큼만 받는다"를 숫자로 정해 두고, 넘으면 빌드를 멈추는 장치입니다.

예산 숫자는 감이 아니라 **느린 회선의 속도에서 거꾸로 계산**합니다. 이 책의 실측 조건(모바일 시뮬레이션 스로틀)에서 다운로드 처리량은 1,638.4kbps입니다.

| 계산 | 값 |
|---|---:|
| 1,638.4kbps ÷ 8 | **204.8KB/s** 이론 처리량 |
| 200KB 받는 시간 | 약 **0.98초** |
| 170KB 받는 시간 | 약 **0.83초** |
| 500KB 받는 시간 | 약 **2.44초** |
| 합격선 LCP | **2.5초** |

500KB를 모두 받는 데만 2.44초가 걸립니다. 실제로는 연결 설정·TTFB·렌더 지연이 더해지므로, 첫 진입 전송량이 500KB를 넘으면 LCP 2.5초를 지키기 어렵다고 봅니다. 그래서 이 책의 예시 예산은 다음과 같습니다.

## 6.2 이 책의 예시 예산 표

| 자원 유형 | 예산(전송 크기) | 근거 | 넘으면? |
|---|---:|---|---|
| **이미지(LCP 포함 첫 화면)** | **≤ 200KB** | 204.8KB/s로 약 1초. LCP 합격선의 절반 안쪽 | CI 게이트 실패(7장 단언 4) |
| **JS(첫 진입)** | **≤ 170KB** | 약 0.83초 + 파싱·평가 비용. TBT 200ms 안에 들어오려면 이 선이 현실적 | 경고 → 예산 조정 후 오류 |
| **총 첫 진입** | **≤ 500KB** | 약 2.44초. LCP 2.5초의 상한 | CI 게이트 실패 |
| CSS | ≤ 50KB | 첫 페인트를 막는 렌더 차단 자원 | 경고 |
| 웹폰트 | ≤ 100KB, 1~2개 | FOUT/FOIT·경쟁 비용 | 경고 |
| 요청 수 | ≤ 50건 | RTT 150ms × 왕복이 누적 | 경고 |
| 서드파티 스크립트 | ≤ 2개 | 통제 밖 비용 | 검토 |

이 숫자들은 **사양이 아니라 이 책의 예시 예산**입니다. 사이트 성격(이미지 중심 상점, 텍스트 위주 문서, 3D 뷰어)에 따라 조정합니다. 중요한 것은 숫자 자체가 아니라 **"정해 두고, 측정하고, 넘으면 막는다"**는 구조입니다.

## 6.3 실측으로 예산을 대조한다

로컬 픽스처 두 벌의 `resource-summary` 감사 결과입니다(3회 모두 동일).

| 항목 | 결함 판 `slow.html` | 고친 판 `fast.html` | 예산 | 결함 판 판정 |
|---|---:|---:|---:|---|
| 총 전송 | **607,972B** (593.7KiB) | **103,174B** (100.8KiB) | ≤ 500KB | **초과** |
| 이미지 | **605,727B** | 101,562B | ≤ 200KB | **초과 (3.0배)** |
| 문서(HTML) | 2,245B | 1,612B | — | — |
| 스크립트 | 0B | 0B | ≤ 170KB | 통과 |
| 스타일시트 | 0B | 0B | ≤ 50KB | 통과 |
| 요청 수 | 2건 | 2건 | ≤ 50건 | 통과 |

- **결함 판은 이미지 하나가 예산의 3배**입니다. 605,537B 원본 PNG가 1장뿐인데 총 전송의 99.6%를 차지합니다. "이미지 최적화 하나"가 총 예산의 전부인 경우입니다.
- **고친 판은 이미지 101,562B(예산의 51%)**, 총 103,174B(예산의 20.6%)입니다. 같은 화면(상품 카드 60개, 대표 이미지, 배너, 버튼)을 그대로 두고 이미지 파일과 요청 시점만 바꿔 **전송량 −83.0%**(607,972 → 103,174B)를 얻었습니다.
- HTML 문서는 2,245B → 1,612B로 거의 같습니다. **"화면이 무거운 것"과 "코드가 무거운 것"은 별개**라는 것을 보여 줍니다. 이 픽스처는 이미지가 병목이고, 다음 사례는 코드·중복이 병목입니다.

## 6.4 Lighthouse JSON에서 예산을 읽는 법

`resource-summary` 감사 항목의 `details.items`에는 유형별 `requestCount`와 `transferSize`가 들어 있습니다. 2장의 `lh-report.mjs`는 그중 image와 script만 뽑았지만, 전체를 보려면 다음을 찍으면 됩니다.

```bash
node -e "const d=require('./results/slow/run1.json'); console.table(d.audits['resource-summary'].details.items.map(x=>({type:x.resourceType,n:x.requestCount,bytes:x.transferSize})))"
```

| resourceType | requestCount | transferSize |
|---|---:|---:|
| total | 2 | 607,972 |
| image | 1 | 605,727 |
| document | 1 | 2,245 |
| stylesheet | 0 | 0 |
| media | 0 | 0 |
| font | 0 | 0 |
| script | 0 | 0 |
| other | 0 | 0 |
| third-party | 0 | 0 |

CI 단언 이름은 `<resourceType>:size` 형식입니다. 예를 들어 `resource-summary:image:size`는 이미지 전송 크기, `resource-summary:script:size`는 스크립트 전송 크기를 뜻합니다(7장 `lighthouserc.js`).

## 6.5 중복 다운로드는 예산을 두 배로 쓴다

예산은 "받는 양"이므로 **같은 파일을 두 번 받으면 두 번 계산**됩니다. 그리고 이 중복은 화면에는 아무 증상이 없어서, `resource-summary`만 보면 "총 2.37MB"처럼 보이고 어디가 낭비인지 안 보입니다. `network-requests`를 URL 단위로 묶어 보면 드러납니다.

```js
// dup-report.mjs — Lighthouse JSON 의 network-requests 에서 같은 URL 을 두 번 이상 받은 항목을 찾는다.
// 사용법: node dup-report.mjs results/slow/run1.json
import { readFileSync } from 'node:fs';

const file = process.argv[2];
if (!file) {
  console.error('usage: node dup-report.mjs <lhr.json>');
  process.exit(2);
}
const lhr = JSON.parse(readFileSync(file, 'utf8'));
const items = lhr.audits['network-requests']?.details?.items ?? [];

const byUrl = new Map();
for (const r of items) {
  const key = r.url.split('?')[0];
  const prev = byUrl.get(key) ?? { count: 0, transferSize: 0, bytes: 0 };
  prev.count += 1;
  prev.transferSize += r.transferSize ?? 0;
  prev.bytes += r.resourceSize ?? 0;
  byUrl.set(key, prev);
}

const dup = [...byUrl.entries()].filter(([, v]) => v.count > 1);
console.log('요청', items.length, '건 / 고유 URL', byUrl.size, '개 / 중복', dup.length, '개');
for (const [url, v] of dup) {
  console.log(`- ${url} × ${v.count}회, 전송 ${v.transferSize.toLocaleString('en-US')}B`);
}
const totals = lhr.audits['resource-summary']?.details?.items ?? [];
for (const t of totals) {
  if (t.resourceType === 'total') console.log('total transferSize', t.transferSize.toLocaleString('en-US') + 'B');
}
```

이 픽스처에서 실행하면 `요청 2 건 / 고유 URL 2 개 / 중복 0 개`가 나옵니다. 픽스처에는 중복이 없습니다. 그런데 실제 서비스워커를 쓰는 웹앱에서는 이 스크립트가 긴 목록을 찍어 냅니다.

### 합성 참고 예시 — 서비스워커의 중복 프리캐시

**공개 출간용 일반화 합성 참고 예시**입니다. 가상의 지도·대시보드형 웹앱에서 앱 셸 1개와 하위 화면 1개를 390×844 새 프로필·스로틀 없음 조건으로 비교했다고 가정한 값이며, 실제 측정값이 아니라 규모와 비율을 이해하기 위한 예시입니다.

| 항목 | 앱 셸 | 개별 화면 |
|---|---:|---:|
| 네트워크 요청 | **168건** | **103건** |
| 전송 바이트 | **1,842,300B (1.76MiB)** | **1,518,900B (1.45MiB)** |
| 그중 서비스워커가 받은 비율 | 54.8% | 71.2% |
| `load` 이벤트까지 전송량 | 712,400B | 268,100B |
| 중복·불필요 | **214.5KB (11.6%)** | **288.4KB (19.0%)** |
| 서비스워커를 끈 순수 비용 | 148요청 / 1,596,000B | 86요청 / 1,218,400B |

같은 화면을 서비스워커를 끈 상태와 비교하면, 끈 쪽이 오히려 가볍습니다(앱 셸 1,842,300B ÷ 1,596,000B = +15.4%, 개별 화면 요청 수 103 ÷ 86 = 1.20배). 중복의 구체적인 내역은 이랬습니다.

- **지도·그래픽 라이브러리 번들이 2회** 받힘(258,140B와 258,300B). 같은 파일인데 경로·쿼리가 달라 별도 항목으로 받힘.
- **앱 셸 HTML이 3회**(142,800B), **개별 화면 HTML이 2회**(163,400B) 받힘.
- 개별 화면이 첫 진입에 직접 요청하지도 않은 **앱 셸(96,700B)** 을 프리캐시로 끌어옴.

**원인과 처방**

| 원인 | 왜 두 번 받히나 | 처방 |
|---|---|---|
| 프리캐시 목록이 전역 | 개별 페이지용 캐시에 앱 셸 전체가 들어감 | **경로별 프리캐시 분리**(install 시 필요한 것만, 라우트별 manifest) |
| 설치 시점 캐시 + 첫 요청의 이중 다운로드 | `addAll(urls)`로 받은 자원을 곧바로 문서가 다시 요청 | 설치 중 받은 응답을 그대로 캐시에서 응답하거나, 문서 요청을 캐시 우선으로 |
| 쿼리·해시가 다른 같은 파일 | `/lib.js`와 `/lib.js?v=2` | 자산 URL을 정규화, 버전은 파일명 해시로 |
| HTML을 캐시함 | 문서가 바뀔 때마다 무효화·재요청 | HTML은 네트워크 우선, 자산만 캐시 우선 |
| 캐시 버전 올릴 때 전체 재다운로드 | 버전 단위로 새 캐시 이름을 쓰면 모든 자산 재요청 | 변경된 자산만 새 캐시에 넣기 |

이 사례에서 얻을 교훈은 분명합니다. **리소스 예산은 "새로 받는 고유 자산의 크기" 기준으로 잡아야 하고, 총 전송량은 네트워크 로그로 따로 확인해야 합니다.** 서비스워커가 있는 사이트는 Lighthouse의 기본 방문(새 프로필)에서도 설치·활성화 비용이 첫 진입에 섞입니다.

## 6.6 예산을 코드로 강제하는 방법

예산은 문서에 적어 두는 것만으로는 지켜지지 않습니다. 세 곳에 박습니다.

1. **CI 게이트**: 7장의 `lighthouserc.js` 단언으로 이미지·총 전송 크기를 검사합니다. 예:
   ```js
   'resource-summary:image:size': ['error', { maxNumericValue: 200000 }],
   'resource-summary:total:size': ['warn', { maxNumericValue: 500000 }],
   'resource-summary:script:size': ['warn', { maxNumericValue: 170000 }],
   ```
   (바이트 단위이므로 KB를 10진수로 보고 200KB = 200,000, 500KB = 500,000, 170KB = 170,000으로 적습니다. KiB 기준으로 적으면 500KiB = 512,000B입니다.)
2. **빌드 경고**: 번들러의 자산 크기 경고 기준을 예산에 맞춥니다. 예: Vite `build.chunkSizeWarningLimit: 170`. (설정 이름은 도구 버전에 따라 확인 필요)
3. **PR 체크리스트**: 이미지·폰트 추가 PR마다 표를 채웁니다(부록 C).

## 6.7 이미지 예산을 지키는 실무 절차

실측에서 예산 초과의 대부분은 이미지였습니다(605,727B ↔ 101,562B). 도구 없이 손으로 할 수 있는 순서입니다.

1. **화면 크기를 잰다.** 모바일 412 CSS px, DPR 1.75면 실제 필요한 픽셀은 412×1.75 ≈ 721px입니다. 1200px 원본은 화면보다 큰 낭비입니다.
2. **리사이즈한다.** 표시 크기의 1.5~2배를 상한으로 합니다. 이 픽스처는 1200×800 → 600×400으로 줄여 **605,537B → 101,372B(−83.3%)**
3. **압축한다.** PNG는 사진에 불리합니다. 사진은 JPEG·WebP·AVIF가 유리하지만 이 책에서는 포맷별 실측을 하지 않았습니다(`미측정`). 효과는 같은 그림으로 직접 비교해 확인합니다.
4. **반응형 `srcset`·`sizes`를 준다.** 데스크톱에 600px, 모바일 2배 화면에 1200px를 고를 수 있게 합니다.
5. **`width`·`height`·`aspect-ratio`를 함께 쓴다.** 크기를 줄이면서 자리 예약을 빠트리면 CLS가 생깁니다(4.4).
6. **`loading="lazy"`는 첫 화면 밖에만.** LCP 후보 이미지에는 절대 붙이지 않습니다.
7. **예산 검사에 넣는다.** `resource-summary:image:size` 단언(7장)과 PR 양식으로 막습니다.

### 흔히 밟는 함정

| 함정 | 결과 | 예방 |
|---|---|---|
| 썸네일과 원본을 같은 파일로 씀 | 목록·상세 모두 원본을 받음 | 썸네일 생성·`srcset` |
| CSS `background-image`로 큰 그림 | 발견이 늦고 크기 예약이 어려움 | 가능하면 `<img>`로, 배경이면 `preload` |
| 캐럿·스프라이트를 큰 PNG로 | 여러 화면에서 반복 전송 | SVG·아이콘 폰트·스프라이트 |
| 상세 이미지 여러 장을 한 번에 | 전송량 10배 | 첫 장만 eager, 나머지는 슬라이더 동작 후 |
| 서비스워커 프리캐시에 원본 포함 | 중복 다운로드(6.5) | 프리캐시 목록 정리·경로별 분리 |
| 압축 단계에서 품질 손실 | 화질 불만 | 품질 파라미터를 비교해 결정·기록 |

### 예산 초과를 만났을 때의 판단

예산은 우리가 정한 내부 기준입니다. 초과했다고 무조건 그 기능을 빼는 것이 아니라, **세 선택지 중 하나를 문서로 고릅니다**: ① 자원을 줄인다(리사이즈·압축·지연 로드) ② 예산을 조정한다(근거를 PR에 기록) ③ 기능을 줄인다. 문서화하지 않은 예산 초과를 방치하지 않습니다.

## 6.8 예산 대조 체크리스트

| # | 확인 | 기준 |
|---|---|---|
| 1 | 첫 진입 총 전송(중앙값) | ≤ 500KB |
| 2 | 이미지 전송 | ≤ 200KB |
| 3 | JS 전송 | ≤ 170KB |
| 4 | 요청 수 | ≤ 50건 |
| 5 | 같은 URL 2회 이상 요청 | 0건 (서비스워커 포함) |
| 6 | 서드파티 스크립트 수 | ≤ 2개 |
| 7 | 예산 초과 시 처리 | 붙이지 못하게 막거나, 예산을 문서로 조정한 뒤 커밋 메시지에 근거 기록 |

---

# 7장 — CI 회귀 게이트: 다시 느려지지 않게 막는다

## 7.1 왜 CI인가

성능은 한 번 고쳐도 **다음 커밋에서 조용히 되돌아갑니다.** 누군가 원본 이미지를 다시 올리고, `setTimeout`을 하나 더 붙이고, 폰트를 하나 더 받으면 LCP·CLS가 다시 넘어갑니다. 사람이 매 PR마다 Lighthouse를 손으로 돌리지 않으므로, 기계가 PR마다 돌려서 **실패하면 병합을 막는** 장치가 필요합니다. 그것이 회귀 게이트(regression gate)입니다.

이 장의 게이트는 네 단계로 동작합니다.

1. `lighthouserc.js`에 **단언(assertion) 4개**를 적는다.
2. CI(GitHub Actions)가 PR마다 로컬 서버를 띄우고 `lhci autorun`을 실행한다.
3. 단언이 하나라도 실패하면 `lhci`가 **종료 코드 1**로 끝나고, 그 잡이 빨간색이 된다.
4. 브랜치 보호 규칙에서 그 잡을 **필수 상태 검사**로 지정하면 병합 버튼이 잠긴다.

## 7.2 `lighthouserc.js` 전문

```js
// lighthouserc.js — 성능 회귀 게이트 (Lighthouse CI 0.14.0 / Lighthouse 12.8.2)
// 사용법: TARGET_URL=http://127.0.0.1:8765/slow.html npx lhci autorun
module.exports = {
  ci: {
    collect: {
      url: [process.env.TARGET_URL || 'http://127.0.0.1:8765/slow.html'],
      numberOfRuns: 3,
      settings: {
        onlyCategories: ['performance'],
        chromeFlags: '--headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage',
      },
    },
    assert: {
      // 3회 수집값을 지표별 중앙값으로 모아 판정한다.
      // 기본값 'optimistic'은 통과하기 쉬운 회차를 고르므로 반드시 중앙값을 명시한다.
      aggregationMethod: 'median',
      assertions: {
        'largest-contentful-paint': ['error', { maxNumericValue: 2500 }],
        'cumulative-layout-shift': ['error', { maxNumericValue: 0.1 }],
        'total-blocking-time': ['error', { maxNumericValue: 200 }],
        'resource-summary:image:size': ['error', { maxNumericValue: 200000 }],
      },
    },
    upload: {
      target: 'filesystem',
      outputDir: './lhci_out',
    },
  },
};
```

각 줄의 뜻입니다.

| 설정 | 값 | 이유 |
|---|---|---|
| `collect.url` | `TARGET_URL` 환경변수, 없으면 결함 판 | 로컬은 결함 판으로 실패를 확인, CI는 측정 대상 URL을 바꿔 끼운다 |
| `collect.numberOfRuns` | 3 | 회차 하나의 값으로 판정하면 흔들린다. 3회를 모아 중앙값으로 판정한다(CI 시간은 3배) |
| `settings.onlyCategories` | `['performance']` | 성능 카테고리만 계산해 빠르게 |
| `settings.chromeFlags` | headless·no-sandbox·disable-gpu·disable-dev-shm-usage | CI 컨테이너에서 크롬이 뜨게 |
| `assert.aggregationMethod` | **`median`** | 여러 회차를 하나로 집계하는 방식. **기본값은 `optimistic`**(통과하기 쉬운 회차를 고름)이라 중앙값을 명시해야 3회 중앙값으로 판정한다. 다른 값: `pessimistic`(가장 불리한 회차)·`median-run`(대표 회차 하나) |
| `assert.assertions.largest-contentful-paint` | `['error', { maxNumericValue: 2500 }]` | LCP 2,500ms 초과 시 실패 |
| `assert.assertions.cumulative-layout-shift` | `['error', { maxNumericValue: 0.1 }]` | CLS 0.1 초과 시 실패 |
| `assert.assertions.total-blocking-time` | `['error', { maxNumericValue: 200 }]` | 랩 대리지표(필드 INP 아님). 200ms 초과 시 실패 |
| `assert.assertions.resource-summary:image:size` | `['error', { maxNumericValue: 200000 }]` | 이미지 전송 200KB 초과 시 실패 |
| `upload.target` | **`filesystem`** | 보고서를 **로컬 파일로만** 남긴다. 공개 임시 저장소(`temporary-public-storage`)에 올리지 않는다 |
| `upload.outputDir` | `./lhci_out` | 보고서 경로. CI 아티팩트로 보관 |

**공개 업로드 차단이 왜 중요한가.** Lighthouse CI의 `upload.target`에는 세 가지 선택지가 있고, 그중 하나가 **공개 임시 저장소**입니다. 보고서에는 측정한 URL과 화면 캡처, 감사 항목이 그대로 들어갑니다.

| `upload.target` | 하는 일 | 주의 |
|---|---|---|
| **`filesystem`** (이 책) | 보고서를 로컬 파일로만 남긴다(`outputDir`). CI에서는 아티팩트로 보관 | 링크 공유 기능은 없다 |
| `temporary-public-storage` | GCP 임시 저장소에 올리고 **링크만 알면 누구나 열 수 있는** URL을 만든다. 며칠 뒤 자동 삭제 | 사내·비공개 사이트의 주소와 화면이 외부에 노출된다. **선택지**일 뿐이므로, 공개해도 되는 사이트가 아니면 쓰지 않는다. 마법사·예제가 자주 이 값을 쓰니 그대로 복사하지 않는다 |
| `lhci` (CLI 기본값) | 자체 LHCI 서버에 올린다(`serverBaseUrl`·`token` 필요) | 서버 운영과 접근 제어를 직접 해야 한다. 링크가 필요하면 이 방식이 안전하다 |

공개 링크가 정말 필요하면 **자체 LHCI 서버**(`target: 'lhci'`)나 **CI 아티팩트**(저장소 권한 안에서만 열림)를 쓰고, PR 댓글에도 내부 URL·토큰을 남기지 않습니다. 공개 임시 저장소는 "며칠만 쓰는 데모"에만 쓰고, 운영 사이트에는 쓰지 않습니다.

### 두 가지 모드 — 학습용 실패 확인과 실제 배포 검사

같은 `lighthouserc.js`를 쓰더라도 **무엇을 대상으로 돌리는지**에 따라 기대 결과가 정반대입니다. 이 구분을 흐리면, 결함 판에서 실패하는 것을 "서비스가 나쁘다"로 읽거나 반대로 학습용 실패를 운영 장애로 착각합니다.

| 모드 | 대상 URL | 기대 결과 | 쓰는 곳 |
|---|---|---|---|
| 학습용 — 실패 체험 | `slow.html`(결함 판) | **실패(종료 코드 1)가 정상** | 게이트를 처음 붙일 때, 단언이 실제로 도는지 확인 |
| 학습용 — 통과 확인 | `fast.html`(고친 판) | 통과(0) | 단언 문턱이 과하게 조이지 않았는지 확인 |
| 실제 배포 검사 | 빌드 산출물·스테이징·운영 URL | 실패 = **회귀 신호** | PR마다 상시 |

학습용 실패는 **고칠 대상이 아니라 확인 도구**입니다. 실제 저장소의 워크플로에 `slow.html`을 넣어 두면 "영원히 빨간 게이트"가 되어 무시당하므로, 학습용은 로컬에서만 돌리고 CI에는 실제 배포 대상만 넣습니다. 아래 7.3의 출력과 부록 A.5의 결과는 이 구분에 따라 **학습용 결함 판**에서 나온 값입니다.

## 7.3 실행과 종료 코드 — 실제 출력

로컬에서 두 번 돌립니다.

```bash
export TARGET_URL=http://127.0.0.1:8765/slow.html
npx lhci autorun --config=./lighthouserc.js ; echo "exit=$?"
# Running Lighthouse 3 time(s) on http://127.0.0.1:8765/slow.html
# Run #1...done.  Run #2...done.  Run #3...done.
# … ✘ cumulative-layout-shift failure …
# … ✘ largest-contentful-paint failure …
# … ✘ resource-summary.image.size failure …
# Assertion failed. Exiting with status code 1.
# exit=1

export TARGET_URL=http://127.0.0.1:8765/fast.html
npx lhci autorun --config=./lighthouserc.js ; echo "exit=$?"
# Running Lighthouse 3 time(s) on http://127.0.0.1:8765/fast.html
# All results processed!
# exit=0
```

실측 결과는 **회차 수와 집계 방식에 따라 달라집니다.** 그래서 두 번 재어 두었습니다(2026-12-18, Lighthouse CI 0.14.0 / Lighthouse 12.8.2).

**(가) `numberOfRuns: 1` — 회차 하나의 값으로 판정**

| 단언 | 기준 | 결함 판 `slow.html` | 결과 | 고친 판 `fast.html` | 결과 |
|---|---:|---:|---|---:|---|
| LCP | ≤ 2,500ms | **3,754.3ms** | ✘ 실패 | 1,201ms 안팎 | ✔ 통과 |
| CLS | ≤ 0.1 | **0.1385117** | ✘ 실패 | 0.0000 | ✔ 통과 |
| TBT | ≤ 200ms | 72ms 안팎 | ✔ 통과 | 28ms 안팎 | ✔ 통과 |
| 이미지 전송 | ≤ 200,000B | **605,727B** | ✘ 실패 | 101,562B | ✔ 통과 |
| **종료 코드** | 0 | **1** | | **0** | |

**(나) `numberOfRuns: 3` + `aggregationMethod: 'median'` — 3회 중앙값으로 판정(7.2 설정)**

| 단언 | 기준 | 결함 판 3회 값 | 결함 판 중앙값 | 결과 | 고친 판 3회 값 | 고친 판 중앙값 | 결과 |
|---|---:|---|---:|---|---|---:|---|
| LCP | ≤ 2,500ms | 3,754.1 · 3,752.2 · 3,750.9ms | **3,752.2ms** | ✘ 실패 | 1,203.6 · 1,202.1 · 1,201.0ms | **1,202.1ms** | ✔ 통과 |
| CLS | ≤ 0.1 | 0.1385117 × 3 | **0.1385117** | ✘ 실패 | 0 × 3 | **0.0000** | ✔ 통과 |
| TBT | ≤ 200ms | 10 · 35 · 45ms | **35ms** | ✔ 통과 | 79 · 46 · 34ms | **46ms** | ✔ 통과 |
| 이미지 전송 | ≤ 200,000B | 605,727B × 3 | **605,727B** | ✘ 실패 | 101,562B × 3 | **101,562B** | ✔ 통과 |
| **종료 코드** | 0 | | | **1** | | | **0** |

- 결함 판은 (가)·(나) 모두 **실패 3건, 종료 코드 1**입니다. TBT는 통과했는데도 나머지 셋이 실패해 게이트가 닫힙니다. "점수"가 아니라 "단언"이 판정한다는 점이 1장의 판정 규칙과 같습니다.
- 고친 판은 네 단언을 모두 통과해 **종료 코드 0**입니다.
- **집계 방식을 명시하지 않으면 기본값 `optimistic`이 적용됩니다.** `maxNumericValue` 단언에서 가장 작은(통과하기 쉬운) 회차를 골라 판정하므로, 문턱에 걸친 페이지는 세 번 중 한 번만 운 좋게 통과하면 게이트가 열립니다. 위 예는 세 회차 모두 문턱을 넘어 결과가 같지만, 경계 페이지에서는 `aggregationMethod: 'median'`을 넣었는지에 따라 판정이 갈립니다.
- **회차 편차가 큰 지표는 TBT입니다**(결함 판 10~45ms, 고친 판 34~79ms). 5.3의 2장 회차는 53~73ms였습니다. 중앙값을 쓰는 이유가 여기 있습니다. 한 회차 값만 보면 "좋아졌다/나빠졌다"를 잘못 말하게 됩니다.
- 3회 중앙값 3,752.2ms는 2장의 중앙값(3,753.4ms)과 1ms 남짓 다릅니다. 같은 조건이라도 **회차가 다르면 1ms 수준의 차이는 납니다.** 2,500ms 경계에 딱 붙은 페이지는 이런 차이로 통과·실패가 갈릴 수 있으므로, 문턱을 5~10% 여유 있게 두거나(7.6) 회차를 5회로 늘립니다.

## 7.4 GitHub Actions 워크플로 전문

워크플로는 **측정 대상 URL 하나**만 바꿔 끼우면 학습용과 실제 배포 검사에 같이 씁니다. 아래 예는 저장소의 `site/` 픽스처를 상대로 돌리는 학습용 설정입니다.

```yaml
name: perf-gate

on:
  pull_request:
    paths:
      - 'site/**'
      - 'lighthouserc.js'
      - 'package.json'
      - 'package-lock.json'

jobs:
  lighthouse:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'

      - name: 의존성 설치 (버전 고정)
        run: npm ci

      - name: 로컬 정적 서버 띄우기
        run: |
          python3 -m http.server 8765 --bind 127.0.0.1 --directory site >/dev/null 2>&1 &
          sleep 1
          curl -fsS http://127.0.0.1:8765/slow.html > /dev/null

      - name: Lighthouse CI 게이트 (단언 4개)
        env:
          TARGET_URL: http://127.0.0.1:8765/slow.html
        run: npx lhci autorun --config=./lighthouserc.js

      - name: 보고서 보관 (게이트 실패해도 남긴다)
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: lighthouse-report
          path: lhci_out/
          retention-days: 14
```

- `paths` 필터로 프런트엔드·설정·의존성이 바뀐 PR에만 돈다. 문서만 고친 PR에 성능 검사를 돌리지 않는다.
- `python3 -m http.server`로 정적 서버를 띄우고 `curl -fsS`로 **200 확인 후** 측정한다. 서버가 안 뜬 채 Lighthouse를 돌리면 2장 2.10에서 본 `FAILED_DOCUMENT_REQUEST`가 난다.
- 게이트 단계가 실패하면 다음 단계는 실행되지 않지만, `if: always()`를 붙인 보고서 보관 단계는 실행되어야 원인을 볼 수 있다.
- **실제 서비스에 붙일 때**는 `TARGET_URL`을 배포 URL(또는 PR 프리뷰 URL)로 바꾸고, `paths` 필터도 실제 사이트 소스 경로로 맞춥니다. 이때 실패는 학습용 실패와 달리 **회귀 신호**이므로, 바로 병합을 막습니다(7.5).

## 7.5 병합을 실제로 막는 법

워크플로가 빨간색이 되어도 저장소 설정에서 막지 않으면 병합할 수 있습니다. 저장소 관리자에게 다음을 요청합니다.

| 설정 | 값 |
|---|---|
| Branch protection rule (대상: `main`) | Require status checks to pass before merging → **`perf-gate / lighthouse`** 체크 선택 |
| Require branches to be up to date | 켜기(오래된 기준으로 통과한 PR 방지) |
| Allow force pushes | 끄기 |

커밋 상태만으로는 부족할 때는 로컬 훅으로 미리 막을 수도 있습니다(선택). 예: `pre-push`에서 `npm run gate`를 돌려 실패하면 푸시를 멈추는 훅을 `lefthook`·`husky` 같은 도구로 연결합니다. 다만 로컬 측정은 기계 부하에 따라 흔들리므로, **최종 판정은 CI**에 둡니다.

## 7.6 흔들리는 게이트를 다루는 법

| 증상 | 원인 | 대응 |
|---|---|---|
| 같은 PR인데 통과·실패가 오간다 | TBT·LCP가 경계 근처 | `numberOfRuns: 3` + `aggregationMethod: 'median'`. 또는 임계값을 5~10% 여유 있게 |
| CI가 로컬보다 점수가 낮다 | CI 러너 CPU가 느리다 | 절댓값보다 **같은 러너 기준 전후 비교**. benchmarkIndex를 기록 |
| 한 페이지가 3,000ms, 다른 페이지 1,000ms | URL마다 기준이 다르다 | `assert.assertions`에 경로별 단언을 나누거나, 우선순위 페이지부터 게이트에 넣는다 |
| 테스트가 오래 걸린다 | 카테고리를 다 계산한다 | `onlyCategories: ['performance']`, `paths` 필터 |
| 보고서가 외부에 열린다 | `upload.target: 'temporary-public-storage'` | `upload.target: 'filesystem'`(아티팩트) 또는 자체 `lhci` 서버로 바꾼다 |

## 7.7 게이트에 무엇을 넣고 빼는가

**넣는 것**: 첫 화면 성능(LCP·CLS·TBT), 이미지·스크립트·총 전송량, 측정 대상 URL(홈·목록·상세 등 대표 1~3개).

**빼는 것 또는 별도로 두는 것**:
- 점수(performance score)의 절대값 단언 — 1장에서 본 대로 지표와 어긋날 수 있어서 지표 단언을 주로 쓰고, 점수는 참고·보고용으로만 남깁니다.
- INP — 랩에서 못 재므로(5장) 필드(RUM)나 별도 Playwright 시나리오(비교적 무거운 별도 잡)로 둡니다.
- 모든 페이지 — 시간이 곱절이 됩니다. 9장의 5대 페이지 중 대표 1~3개부터 넣고 늘려 갑니다.

## 7.8 게이트 운영 FAQ

| 질문 | 답 |
|---|---|
| 로컬 결함 판에서 실패하는데 CI에서 통과한다 | 대상 URL·루너 성능 차이. `TARGET_URL`과 `benchmarkIndex`를 비교하고, 경계에 붙은 값은 `numberOfRuns: 3` + `aggregationMethod: 'median'`으로 판정한다 |
| CI가 로컬보다 항상 느리다 | 러너 CPU가 다르다. 절대값 문턱을 CI 기준으로 조정하거나, “이전 기본값 대비 10% 이상 악화” 규칙을 쓰지 않고 같은 러너의 전후 비교로 본다 |
| 스타일만 바꾼 PR을 매번 막힌다 | `paths` 필터를 잡고, 공통 수정·레이아웃 변경 PR에만 돌린다 |
| 게이트를 우회하고 병합했다 | 브랜치 보호의 “관리자도 규칙 적용”을 켜고, 우회 사유를 기록하게 한다 |
| 보고서가 사외로 나가나 | `upload.target: 'filesystem'`이면 아티팩트만. `temporary-public-storage`는 링크를 아는 누구나 열 수 있으니 쓰지 않는다 |
| INP를 게이트에 넣을 수 있나 | 랩 단언으로는 안 된다. 별도 잡에서 5장 `measure_inp.cjs`를 돌려 임계를 넘으면 실패하게 만들 수 있다(시간이 더 걸려 별도 워크플로 권장) |
| 이미지 예산만 잡는데 충분한가 | 6장 예산표에 따라 스크립트·총 전송·요청 수 단언을 추가한다. 초기에는 4개에서 시작한다 |
| 게이트가 너무 느리다 | `onlyCategories: ['performance']`, `paths` 필터, 대표 URL 1~3개, `timeout-minutes` 설정 |
| 테스트 서버가 가끔 안 뜬다 | `sleep 1` → `curl -fsS` 반복 재시도(예: 5회, 1초 간격)로 바꿀 수 있다 |

### 게이트 실패 메시지 읽는 법

```
✘  cumulative-layout-shift failure for maxNumericValue assertion
     expected: <=0.1
        found: 0.1385117129194232
```

- `✘` 항목 이름이 지표다. `found`가 이번 실행의 값이고, `expected`가 단언 문턱이다.
- TBT처럼 통과한 단언은 ✘ 목록에 안 나온다. **실패가 3건이라도 나머지 1건이 통과했다고 통과하는 것이 아니다.** 하나라도 실패면 종료 코드 1이다.
- `resource-summary.image.size`처럼 이름에 점이 찍히는 것은 설정 키 `resource-summary:image:size`가 바꿔 표시된 것이다.

## 7.9 게이트 체크리스트

| # | 확인 | 통과 기준 |
|---|---|---|
| 1 | `lighthouserc.js`에 단언 4개 | LCP·CLS·TBT·이미지 크기 |
| 2 | `numberOfRuns: 3` + `assert.aggregationMethod: 'median'` | 3회 중앙값으로 판정(기본 `optimistic` 아님) |
| 3 | `upload.target`이 `filesystem` | 공개 업로드 0건 |
| 4 | 결함 판에서 종료 코드 1 확인 | 실패 3건 이상 |
| 5 | 고친 판에서 종료 코드 0 확인 | 전부 통과 |
| 6 | 워크플로에 서버 헬스체크(`curl -fsS`) | 측정 전 200 확인 |
| 7 | 브랜치 보호 필수 상태 검사 등록 | 병합 차단 확인 |

---

# 8장 — 결과를 고칠 목록으로 바꾸기

## 8.1 측정표를 작업 목록으로 번역한다

측정 결과 표는 "무엇이 나쁜가"까지만 말해 줍니다. 일은 그다음에 시작됩니다. 고칠 목록을 만들 때는 **지표가 아니라 원인**을 단위로 잡습니다. "LCP 3,753ms"는 증상이고, 원인은 "2.5초 뒤 이미지 주소를 갈아 끼우는 스크립트"입니다.

고칠 항목 하나의 표준 서식은 다음과 같습니다.

| 칸 | 적는 것 | 예 |
|---|---|---|
| ID | `PERF-01` 형식 | `PERF-01` |
| 페이지 | 대상 | 랜딩(`/`) / 상세(`/item/:id`) |
| 지표 | LCP·CLS·INP·전송량 | LCP |
| 현재값 → 목표 | 합격선과 비교 | 3,753ms → ≤ 2,500ms |
| 원인 | 코드·요소·시각 | `setTimeout(…, 2500)` 뒤 `img.src` 교체 |
| 처방 | 구체적 변경 1~3줄 | 최종 `src`를 HTML에, 타이머 제거 + 이미지 리사이즈 |
| 예상 효과 | 근거 있는 숫자 | 이미지 −504,165B(−83.3%) (실측) |
| 난이도 | 상·중·하 | 하(마크업 1줄) |
| 검증 | 어떻게 다시 재나 | 같은 3회 중앙값 · lhci 게이트 |
| 상태 | 대기/진행/완료/보류 | 대기 |

## 8.2 우선순위 = 영향도 × 난이도

고칠 항목이 열 개를 넘으면 순서가 필요합니다. 이 책은 **영향도(합격선을 넘게 만드는 크기)** 와 **난이도(변경 범위·위험)** 두 축으로 3×3 칸을 만듭니다.

| | 난이도 하 | 난이도 중 | 난이도 상 |
|---|---|---|---|
| **영향도 상**(합격선 초과의 주원인) | **1순위 · 먼저** | 2순위 · 계획 | 3순위 · 설계 필요 |
| **영향도 중**(개선 폭 큼) | 2순위 · 먼저 | 3순위 | 4순위 |
| **영향도 하**(참고값) | 4순위 | 5순위 · 모음 | 5순위 · 보류 |

원칙 세 줄입니다.

1. **1순위(높은 영향 · 낮은 난이도)를 먼저 닫는다.** 대개 마크업·CSS·설정 몇 줄이다. 하루 안에 합격선 안으로 들어온다.
2. **3순위(높은 영향 · 높은 난이도)는 설계로 푼다.** "나중에"로 미루면 영원히 안 한다. 담당·마감·제약(번들 예산, 라이브러리 교체)을 정해 별도 작업으로 만든다.
3. **영향도 하를 먼저 건드리지 않는다.** 남은 것이 없을 때만. "코드 냄새" 정리에 먼저 시간을 쓰면 성능은 그대로다.

## 8.3 결함 판 `slow.html`의 고칠 목록 — 실측 근거로

2~5장에서 잰 값으로 만든 목록입니다. 예상 효과 칸은 실측으로 확인한 차이만 적고, 추정은 "추정"으로, 여러 변수를 함께 바꾼 비교에서 나온 단독 처방 효과는 "가설"로 표시했습니다.

| ID | 지표 | 현재값 | 원인 | 처방 | 예상 효과(근거) | 난이도 | 칸 |
|---|---|---|---|---|---|---|---|
| PERF-01 | LCP(첫 화면 교체) | 3,753ms | 2.5초 뒤 `img.src` 교체(첫 화면 교체 UX 결함 — LCP는 첫 이미지 페인트에서 이미 확정, 3.5 결함 1) | `src`를 HTML에 최종 주소로. 타이머 삭제 | LCP 수치 영향 없음(UX 결함 제거). LCP 개선은 PERF-03 이미지 리사이즈 몫 | 하 | 1순위 |
| PERF-02 | CLS | 0.1385 | 1.2초 뒤 자리 예약 없이 배너 120px 삽입 | 배너를 HTML에 두고 `.banner{height:120px}` | CLS **−0.1385 → 0** (실측) | 하 | 1순위 |
| PERF-03 | 전송량·LCP | 이미지 605,727B, Load Time 146ms | 1200×800 원본 PNG(605,537B) | 600×400 리사이즈·압축(101,372B) + `width`/`height`/`aspect-ratio` | 이미지 **−504,165B(−83.3%)**, Load Time **−125.6ms** (실측) | 하 | 1순위 |
| PERF-04 | 랩 클릭 응답 지연 | 360ms(유효 3/3 중앙값) | 클릭 핸들러 안 350ms 동기 루프 | 첫 피드백 먼저 그리고 계산은 양보·분리(5.7) | Processing −350ms 항목 제거(추정. `fast.html`은 핸들러 자체가 짧아 실측 대조군만 있음) | 중 | 1순위→2순위 |
| PERF-05 | LCP(Render Delay) | Render Delay 1,941ms | 첫 페인트 전 카드 60개 `innerHTML` 렌더, Style & Layout 163~230ms(3회) | 첫 화면분만 먼저 렌더, 나머지 지연·`content-visibility: auto`(이 책의 고친 판은 비교 기준 유지로 미적용) | Render Delay **−1,296ms**는 이미지 크기 고정·배너 자리 예약을 합산한 고친 판 실측(카드 렌더 처방 단독 효과는 미측정). 2.5초 뒤 교체 제거는 첫 LCP·첫 페인트에 영향이 없으므로(3.5 결함 1) 이 감소의 원인에 넣지 않는다 | 중 | 2순위 |
| PERF-06 | LCP | Load Delay 86~1,214ms | `fetchpriority` 없음 | `<img fetchpriority="high" decoding="async">` | 고친 판 Load Delay 중앙값 86ms(실측, 이미지 크기·배율 변화 포함) | 하 | 1순위 |
| PERF-07 | CLS·LCP(폰트) (해당 시) | 폰트 실험 관측값: CLS 0.0020, FCP 1,212ms, LCP 1,246ms | 1.2초 지연 폰트, `swap`만 | `preload` + `font-display` + 크기 보정 | FCP **−600ms**, CLS **관측 0.0020 → 0**, **LCP 악화 1,246→1,502ms** (모두 두 설정 묶음 비교의 실측 — CLS 변화가 글꼴 교체 때문이라는 설명은 가설·단독 처방 효과 미확인) | 중 | 2순위 |
| PERF-08 | 게이트 | — | CI 단언 없음 | 7장 `lighthouserc.js` + 워크플로 | 결함 판 종료 코드 1 확인(실측) | 중 | 2순위 |

**표 읽는 법**: PERF-01·02·03·06은 전부 마크업·CSS·이미지 파일 수준의 변경(난이도 하)인데, 합격선 초과의 거의 전부를 차지합니다. 실무에서는 이런 "1순위 네 개"를 먼저 닫는 것이 성능 개선의 대부분을 차지하는 경우가 많습니다 — 다만 이는 경험칙이며, 이 책에서 비율로 측정한 값은 아닙니다. PERF-05·08은 코드 구조와 CI가 바뀌므로 중간 난이도이고, 계획해서 진행합니다.

## 8.4 예상 효과를 숫자로 쓰는 법

"많이 빨라진다"가 아니라 어느 구간이 얼마 줄어드는지 적습니다. 3장의 구간 표에서 전후 차이를 빼면 됩니다.

| 구간 | 전 | 후 | 차 | 근거 |
|---|---:|---:|---:|---|
| Load Delay | 1,214.1ms | 86.1ms | −1,128.0ms | 3.4 표 |
| Load Time | 146.4ms | 20.8ms | −125.6ms | 3.4 표 |
| Render Delay | 1,940.7ms | 645.1ms | −1,295.6ms | 3.4 표 |
| TTFB | 451.7ms | 450.9ms | −0.8ms | 변화 없음(예상대로) |
| LCP | 3,753.4ms | 1,201.7ms | **−2,551.7ms** | 중앙값 |

주의: 이 차이는 여러 처방을 **함께** 적용한 결과입니다(고친 판). 처방 하나의 단독 효과는 그 처방만 바꾼 픽스처를 따로 재야 알 수 있습니다. 그래서 표의 "근거"에 "고친 판 실측(합산)"인지 "실험 픽스처 단독 실측"인지 구분해 적습니다. 예를 들어 CLS 배너 처방의 단독 효과는 `exp/cls-image` 실험(자리 예약만 다름)에서 0.1783 → 0.0000으로 깨끗하게 분리해 확인할 수 있습니다.

## 8.5 회귀 방지 루틴

고친 뒤가 더 중요합니다. **같은 결함이 다시 들어오지 않게** 세 겹으로 막습니다.

### 1겹 — 게이트(자동, PR마다)
7장의 CI 게이트가 지표 4개를 검사합니다. 지표가 넘으면 병합이 막힙니다. 게이트가 없으면 "성능을 다시 재는 사람"에 기대게 되고, 그 사람은 반드시 빨리 지칩니다.

### 2겹 — 기준선(baseline) 기록(수동, 라벨 붙일 때마다)
`results/baseline.json`에 현재 중앙값을 남깁니다. 게이트는 합격선만 보지만, 기준선은 **"나빠지는 추세"** 를 봅니다. 예: LCP 1,202ms → 다음 달 1,500ms → 그다음 2,100ms는 매번 합격이지만 분명한 회귀입니다.

```json
{
  "measuredAt": "2026-12-18",
  "tool": "lighthouse 12.8.2",
  "conditions": "mobile simulate, 3 runs median",
  "slow": { "lcp": 3753.4, "tbt": 72, "cls": 0.1385, "bytes": 607972 },
  "fast": { "lcp": 1201.7, "tbt": 28, "cls": 0.0, "bytes": 103174 }
}
```

### 3겹 — 정기 재측정(자동 또는 목록)
주 1회·월 1회 같은 주기로 게이트와 같은 스크립트를 돌려 기준선과 비교합니다. 방법과 주기는 결론의 30일 루틴에 넣었습니다.

## 8.6 고칠 때 지키는 규칙

| 규칙 | 이유 |
|---|---|
| 한 번에 한 처방만 바꿔 다시 잰다 | 합쳐서 바꾸면 무엇이 효과 있었는지 모른다 |
| 바꾸기 전 측정값을 저장한다 | 후 값만 있으면 비교가 안 된다 |
| 측정 조건을 바꾸지 않는다 | 도구·스로틀·회차 수가 바뀌면 비교가 무의미하다 |
| 지표가 하나 좋아지고 다른 게 나빠지면 되돌린다 | 4.5의 폰트 실험처럼 CLS는 좋아졌지만 LCP가 나빠진 경우(1,246→1,502ms)가 있었다 |
| 회귀를 만든 커밋에는 테스트(픽스처)를 남긴다 | 같은 실수를 구조적으로 막는다 |

## 8.7 고칠 목록 체크리스트

| # | 확인 | 기준 |
|---|---|---|
| 1 | 모든 항목이 "원인" 단위다 | 증상("LCP 나쁨")만 적힌 항목 0건 |
| 2 | 영향도·난이도 칸이 정해졌다 | 1~5순위 칸 |
| 3 | 예상 효과에 근거(실측/추정)가 붙었다 | 근거 없는 숫자 0건 |
| 4 | 1순위를 먼저 닫는다 | 1순위 완료 전에 영향도 하 작업 0건 |
| 5 | 수정 뒤 같은 조건 3회 재측정 | 전후 표 있음 |
| 6 | CI 게이트에 그 지표가 들어 있다 | 7장 설정 |
| 7 | 기준선 파일이 갱신됐다 | `results/baseline.json` |

## 8.8 다른 유형의 고칠 목록 예시 — 두 건

같은 형식을 대시보드와 결제/폼 페이지에 적으면 이렇게 됩니다. 값은 형식을 보여 주기 위한 **가상의 예시 수치**이며, 실측 원자료가 있는 것은 8.3뿐입니다.

### 예시 1 — 대시보드 페이지

| ID | 지표 | 현재값 | 원인 | 처방 | 예상 효과 | 난이도 | 칸 |
|---|---|---|---|---|---|---|---|
| DASH-01 | TBT | TBT 892ms | 차트 라이브러리 번들 210KB가 첫 화면에서 렌더 차단 | 첫 화면엔 요약 카드만, 차트는 `import()`로 지연 | 스크립트 평가 −700ms(추정) | 상 | 3순위 |
| DASH-02 | CLS | CLS 0.04 | 차트 컨테이너 높이 미지정 | `.chart{aspect-ratio}`·고정 높이 | CLS 0 | 하 | 1순위 |
| DASH-03 | 랩 클릭 응답 지연(필터) | 필터 클릭 420ms | 클릭마다 수천 행 재정렬 동기 | Web Worker·가상화 | Processing −300ms(추정) | 상 | 3순위 |
| DASH-04 | 전송량 | JS 260KB | 화면별 분할 없음 | 라우트별 코드 스플리팅 | JS −80KB(추정) | 중 | 2순위 |
| DASH-05 | LCP | 2,900ms | 차트가 제목보다 먼저 그려짐 | 제목·카드 먼저, 차트 뒤 | Render Delay −600ms(추정) | 중 | 2순위 |

우선순위: DASH-02(하·1순위)을 먼저 닫고, DASH-04·05를 한 계획으로 묶은 뒤, 상 난이도 DASH-01·03은 설계 작업으로 뺀다.

### 예시 2 — 결제/폼 페이지

| ID | 지표 | 현재값 | 원인 | 처방 | 예상 효과 | 난이도 | 칸 |
|---|---|---|---|---|---|---|---|
| FORM-01 | 랩 입력 응답 지연(입력) | 입력 지연 240ms | 키 입력마다 전체 폼 검증·레이아웃 읽기 | 검증 디바운스·국소 오류 표시 | Processing −150ms(추정) | 중 | 2순위 |
| FORM-02 | 랩 클릭 응답 지연(제출) | 제출 클릭 520ms | 핸들러에서 동기 검증+암호화 | "처리 중" 먼저 표시·암호화는 뒤 | Processing −300ms(추정) | 중 | 2순위 |
| FORM-03 | CLS | 0.03 | 오류 문구가 위 콘텐츠를 밀어냄 | 오류 자리 `min-height` 예약 | CLS 0 | 하 | 1순위 |
| FORM-04 | TBT | 380ms | 결제 SDK를 첫 화면에서 실행 | 결제 단계 진입 시 지연 로드 | TBT −250ms(추정) | 상 | 3순위 |
| FORM-05 | LCP | 2,300ms | 결제 SDK가 렌더 차단 | `defer`·동적 로드 | Render Delay 감소(추정) | 상 | 3순위 |

- **추정 표시를 지키는 이유**: 이 두 예시 표는 실측 원자료가 아니라 형식용 가상 예시입니다. 실제 작업 목록에서는 3장 4구간·5장 클릭 측정·4장 CLS 요소처럼 **근거가 있는 값만** 숫자로 적고, 나머지는 "추정"으로 표시합니다.
- **공통 패턴**: 대부분의 페이지에서 1순위는 "자리 예약"(CLS)과 "자원 줄이기/시점 옮기기"(LCP)이고, INP·TBT 개선은 코드 구조를 바꾸므로 2~3순위가 됩니다. 그래서 첫날은 1순위만 닫는 것이 정석입니다.


---

# 9장 — 5대 페이지 판정표와 체크리스트 14항목

## 9.1 왜 페이지를 나누는가

같은 사이트라도 페이지마다 성능 병목이 다릅니다. 랜딩은 큰 대표 이미지가 LCP, 목록은 카드가 많아 레이아웃과 리소스가, 상세는 이미지·폰트·리뷰 삽입이, 결제/폼은 입력 핸들러가, 대시보드는 차트·표 렌더와 스크립트가 주원인입니다. "사이트 전체 LCP"라는 하나의 숫자로는 어디를 고칠지 정할 수 없습니다. 그래서 **5대 페이지 유형별로 판정표**를 만들고, 각 페이지에 같은 체크리스트 14항목을 적용합니다.

## 9.2 5대 페이지 한눈에 보기

| 유형 | 예시 라우트 | 1순위 지표 | LCP 후보 | CLS 위험 | INP 위험 |
|---|---|---|---|---|---|
| **랜딩** | `/` | LCP | 대표 이미지·히어로 제목 | 배너·팝업 늦은 삽입, 폰트 | CTA 버튼 핸들러 |
| **목록** | `/items`, `/search` | 전송량·CLS | 첫 카드 이미지 | 지연 로딩 이미지, 무한 스크롤 앞 삽입 | 필터·탭 클릭, 대량 렌더 |
| **상세** | `/items/:id` | LCP·CLS | 상품 이미지·제목 | 이미지 크기 미지정, 리뷰·추천 늦은 삽입, 폰트 | 장바구니·옵션 버튼 |
| **결제/폼** | `/checkout`, `/login` | INP | 첫 입력 폼 제목 | 오류 메시지 삽입, 단계 표시 | 입력·검증·결제 버튼(네트워크 포함) |
| **대시보드** | `/admin`, `/stats` | TBT·INP | 제목·요약 카드 | 차트 크기 미지정, 표 늦은 렌더 | 필터·정렬·차트 조작 |

우선 게이트(7장)에는 **랜딩과 상세**부터 넣고, 목록·결제·대시보드는 순차로 늘립니다. 결제/폼과 대시보드는 상호작용 시나리오가 필요해 5장의 Playwright 클릭 측정을 함께 씁니다.

## 9.3 유형별 판정표

표의 `재는 법`에서 `Playwright 클릭 3회(유효 2회 이상)`라 적은 항목(랩 클릭 응답 지연)은 3회 측정 중 **유효 회차가 2회 이상**(그 회차에 Event Timing `click` 항목이 1건 이상 기록됨)일 때만 중앙값으로 판정합니다. 계측 미기록 회차는 값에 넣지 않으며, 유효 회차가 2회보다 적으면 통과·실패 대신 **`보류`**로 적습니다(5.4·9.4 6번).

### A. 랜딩 페이지 판정표

| # | 지표 | 합격선 | 재는 법 | 실패 신호 | 처방 |
|---|---|---|---|---|---|
| A1 | LCP | ≤ 2,500ms | Lighthouse 3회 중앙값, LCP 요소 선택자 | 대표 이미지가 HTML에 없음 / `loading="lazy"` | 최종 `src` HTML에, `fetchpriority="high"` |
| A2 | LCP 4구간 | 사양 가이드라인: TTFB 약 40%, Load Delay <10%, Load Time 약 40%, Render Delay <10% | `largest-contentful-paint-element` 4구간 표 | Render Delay > 10%(확인 대상), Load Delay > 10% | 첫 페인트 전 스크립트 줄이기·LCP 이미지 주소를 HTML에 한 번에(2.5초 뒤 교체는 첫 LCP에 영향 없음 — 3.5 결함 1) |
| A3 | CLS | ≤ 0.1 | 3회 중앙값, 원인 요소 | 배너·쿠키 안내·팝업 늦은 삽입 | 자리 예약 또는 `position: fixed` 오버레이 |
| A4 | 전송량 | 총 ≤ 500KB, 이미지 ≤ 200KB | `resource-summary` | 이미지 1장이 600KB | 리사이즈·압축 |
| A5 | 랩 클릭 응답 지연(CTA) | ≤ 200ms | Playwright 클릭 3회(유효 2회 이상) | CTA 핸들러에 동기 작업 | 낙관적 UI·양보 |
| A6 | 폰트 | FCP 지연 0 | 폰트 픽스처 비교 | FCP가 폰트 지연만큼 밀림 | preload, `font-display` |

**실측 대조(이 책의 픽스처 = 랜딩·상품 형태)**: 결함 판은 A1(3,753ms)·A3(0.1385)·A4(605,727B)·A5(360ms, 유효 3/3) 실패. 고친 판은 **A1(1,202ms)·A3(0.0000)·A4(101,562B) 통과**. **A5는 판정 보류**입니다 — 클릭 3회 중 **16ms로 기록된 1회**만 합격선(≤200ms) 안이고, **나머지 2회는 계측 미기록**(이벤트 타이밍 값이 잡히지 않음)이라 유효 1/3로 최소 기준(3회 중 2회)에 미달합니다. 그래서 "고친 판은 전부 통과"로 읽지 않고, A5는 재측정이 필요합니다. (참고로 TBT는 28ms로 합격선 안입니다.)

### B. 목록 페이지 판정표

| # | 지표 | 합격선 | 재는 법 | 실패 신호 | 처방 |
|---|---|---|---|---|---|
| B1 | 총 전송량 | ≤ 500KB(첫 화면) | `resource-summary` | 첫 화면에 카드 이미지 수십 장 | 첫 화면 4~8개만 eager, 나머지 `loading="lazy"` + `width`/`height` |
| B2 | CLS | ≤ 0.1 | 원인 요소 | 지연 로딩 이미지가 크기 없이 도착 | 모든 카드 이미지에 크기·`aspect-ratio` |
| B3 | DOM 크기 | 참고: < 1,500요소 | `dom-size` | 카드 수백 개 한 번에 | 페이지네이션·가상 스크롤·`content-visibility: auto` |
| B4 | TBT | ≤ 200ms | 3회 중앙값 | 필터·정렬을 서버 대신 전부 클라이언트 | 서버 검색·디바운스·청크 렌더 |
| B5 | 랩 클릭 응답 지연(필터·탭) | ≤ 200ms | Playwright 클릭 3회(유효 2회 이상) | 클릭마다 목록 전체 다시 그림 | 결과 먼저 표시·청크 분할 |
| B6 | LCP | ≤ 2,500ms | 첫 카드 이미지·제목 | 첫 카드가 스크롤 영역 밖 | 첫 카드가 뷰포트 안에 오게 |

이 책의 `slow.html`/`fast.html`도 상품 카드 60개를 렌더합니다(DOM 189/188요소). 두 판 모두 카드 렌더 스크립트는 그대로 두었으므로, 고친 판의 Render Delay 감소(−1,296ms)는 카드 렌더 시점을 옮긴 효과가 아니라 이미지 표시 크기 고정·배너 자리 예약(레이아웃 시프트 차단)으로 첫 페인트 경합이 줄어든 합산 효과입니다(3.4). **2.5초 뒤 이미지 교체를 없앤 것은 첫 페인트 뒤의 일이라 첫 LCP와 Render Delay에 영향이 없고**(3.5 결함 1), 그 효과는 UX(첫 화면이 2.5초 뒤 통째로 바뀌지 않음)와 대역폭(같은 이미지를 두 번 받지 않음)입니다. 메인 스레드의 Style & Layout 시간은 회차마다 흔들려(결함 판 163~230ms, 고친 판 49~166ms) 단독 원인으로 비교하지 않습니다. 카드 수를 200~500개로 늘린 실측은 이 책에서 하지 않았습니다(`미측정`).

### C. 상세 페이지 판정표

| # | 지표 | 합격선 | 재는 법 | 실패 신호 | 처방 |
|---|---|---|---|---|---|
| C1 | LCP | ≤ 2,500ms | 상품 이미지·제목 | 플레이스홀더→실제 이미지 교체, 600KB 원본 | 최종 `src`·리사이즈·`fetchpriority="high"` |
| C2 | CLS | ≤ 0.1 | 원인 요소 | 리뷰·추천·쿠폰 배너 늦은 삽입, 폰트 | 자리 예약·폰트 보정 |
| C3 | 이미지 전송 | ≤ 200KB | `resource-summary:image:size` | 썸네일과 원본을 같은 파일로 씀 | 반응형 `srcset`·썸네일 분리 |
| C4 | LCP 구간 | Load Delay <10% · Render Delay <10% (사양) | 4구간 표 | LCP 요소가 HTML에 최종 주소로 없음 / 늦게 삽입됨, Render Delay > 10% | 타이머·교체 제거 |
| C5 | 랩 클릭 응답 지연(장바구니) | ≤ 200ms | Playwright 클릭 3회(유효 2회 이상) | 옵션 계산·재고 조회 동기 | 먼저 표시, 계산은 뒤 |
| C6 | 전송량 | 총 ≤ 500KB | `resource-summary` | 폰트·아이콘·스크립트 합산 초과 | 예산 대조 |

### D. 결제/폼 페이지 판정표

| # | 지표 | 합격선 | 재는 법 | 실패 신호 | 처방 |
|---|---|---|---|---|---|
| D1 | 랩 입력 응답 지연(입력) | ≤ 200ms | 실제 입력 후 Event Timing | 입력마다 전체 폼 검증·레이아웃 재계산 | 검증 디바운스·국소 업데이트 |
| D2 | 랩 클릭 응답 지연(제출) | ≤ 200ms | Playwright 클릭 3회(유효 2회 이상) | 클릭 핸들러에서 동기 검증·암호화 | 로딩 표시 먼저·작업 분할 |
| D3 | CLS | ≤ 0.1 | 원인 요소 | 오류 문구·단계 표시가 위 콘텐츠 삽입 | 오류 자리 예약 |
| D4 | TBT | ≤ 200ms | 3회 중앙값 | 결제 SDK가 첫 화면에서 실행 | 결제 단계 진입 시 지연 로드 |
| D5 | LCP | ≤ 2,500ms | 폼 제목·로고 | 제3자 SDK가 렌더 차단 | `defer`·동적 로드 |
| D6 | 필드 INP p75 | p75 ≤ 200ms | RUM | 특정 결제 수단에서만 느림 | 로컬 진단 attribution으로 구간별 분리(전송 금지) |

**주의**: 결제/폼 페이지의 상호작용 응답(필드 INP·랩 클릭 응답 지연)은 네트워크 대기(서버 응답)가 아니라 **화면이 먼저 반응하는지**를 봅니다. 서버가 느리면 "처리 중" 같은 즉시 피드백을 먼저 그려 필드 INP를 지키고, 별도로 요청 시간을 줄입니다.

### E. 대시보드 페이지 판정표

| # | 지표 | 합격선 | 재는 법 | 실패 신호 | 처방 |
|---|---|---|---|---|---|
| E1 | TBT | ≤ 200ms | Lighthouse 3회 중앙값 | 차트 라이브러리 번들 렌더 차단 | 동적 import·번들 축소 |
| E2 | 랩 클릭 응답 지연(필터·정렬) | ≤ 200ms | Playwright 클릭 3회(유효 2회 이상) | 수천 행 재정렬 동기 | 가상화·Web Worker·청크 |
| E3 | LCP | ≤ 2,500ms | 제목·요약 카드 | 차트 캔버스가 먼저 그려지느라 제목 지연 | 제목·카드 먼저 페인트, 차트 뒤 |
| E4 | CLS | ≤ 0.1 | 원인 요소 | 차트·표 컨테이너 높이 미지정 | `aspect-ratio`·고정 높이 |
| E5 | 전송량·JS | JS ≤ 170KB | `resource-summary:script:size` | 사용 안 하는 차트 유형까지 번들 | 트리 셰이킹·화면별 분할 |
| E6 | 요청 수 | ≤ 50건 | `resource-summary` | 위젯마다 API 호출 폭주 | 묶음 요청·캐시 |

참고 사례(3.7의 합성 예시 — 같은 "렌더가 무거운 대시보드형")에서 TBT가 58ms · 386ms · 892ms로 갈렸고, 화면이 무거울수록 스크립트 평가·가비지 컬렉션이 지배했습니다. 대시보드는 **LCP보다 TBT·INP를 먼저 보는 유형**입니다.

## 9.4 체크리스트 14항목

페이지 하나를 배포하기 전에 순서대로 확인합니다. 각 항목은 예/아니오로 답하고, "아니오"면 8장의 고칠 목록에 넣습니다.

| # | 확인 항목 | 판정 방법 | 통과 기준 |
|---:|---|---|---|
| 1 | LCP 합격선 | Lighthouse 3회 중앙값 | ≤ 2,500ms |
| 2 | LCP 요소 식별 | `largest-contentful-paint-element` | 선택자 기록됨, HTML에 최종 주소 |
| 3 | LCP 4구간 | 같은 감사 항목 | 가장 큰 구간과 원인 기록 |
| 4 | CLS 합격선 | 3회 중앙값 | ≤ 0.1 |
| 5 | CLS 원인 요소 | `layout-shifts` 또는 실험 | 원인 0건 또는 처방 완료 |
| 6 | 랩 클릭 응답 지연(대표 클릭) | Playwright 클릭 3회 | 유효 회차(3회 중 최소 2회)의 중앙값 ≤ 200ms — 계측 미기록 회차는 값에 넣지 않고 유효/미기록 횟수를 함께 적으며, 유효 회차가 2회 미만이면 통과·실패 대신 `보류` |
| 7 | TBT | Lighthouse 3회 중앙값 | ≤ 200ms |
| 8 | 롱태스크 | PerformanceObserver 또는 감사 | 50ms 초과 원인 스크립트 0건(또는 목록화) |
| 9 | 총 전송량 | `resource-summary` total | ≤ 500KB |
| 10 | 이미지·JS 예산 | resource-summary | 이미지 ≤ 200KB, JS ≤ 170KB |
| 11 | 중복 요청 | `dup-report.mjs` | 같은 URL 2회 이상 0건 |
| 12 | 웹폰트 | 폰트 실험·preload 확인 | FCP 지연·CLS 원인 없음 |
| 13 | 회귀 게이트 | `lhci autorun` 로컬 실행 | 종료 코드 0 |
| 14 | 기록 | 부록 C 양식 | 도구·조건·회차·중앙값·판정 모두 기입 |

### 체크리스트 운영 팁

- **1~5번은 랩(Lighthouse)만으로**, 6번은 Playwright(랩 클릭 응답 지연 — 필드 INP 아님), 9~11번은 같은 JSON의 리소스 감사로 확인합니다. 추가 도구는 5장의 Playwright 하나뿐입니다. 필드 CWV 판정은 10장 필드 p75 세 값이 있을 때만 내립니다.
- 14항목 중 하나라도 통과하지 못하면 "배포 불가"가 아니라 **"고칠 목록에 넣고 1순위부터"** 입니다. 다만 1·4·6번(랩 LCP·CLS와 랩 클릭 응답 지연)과 13번(게이트)은 배포 전에 확인해야 합니다.
- 체크리스트는 페이지가 아니라 **PR마다** 적습니다. 양식은 부록 C에 있습니다.

## 9.5 판정표와 체크리스트를 연결하는 예

상세 페이지(유형 C)를 예로 들면 이렇게 채워집니다. 아래 표는 **랩(Lighthouse·Playwright) 점검 결과만** 채운 예이며, 필드 LCP·INP·CLS p75는 아직 측정하지 않았습니다.

| 체크리스트 | 항목 | 랩 결과 | 랩 판정 |
|---:|---|---|---|
| 1 | LCP 중앙값 | 3,753ms | ✘ (C1) |
| 2 | LCP 요소 | `body > img#hero` — HTML에 있으나 2.5초 뒤 교체 | ✘ |
| 3 | 4구간 | Load Delay 1,214ms · Render Delay 1,941ms | 원인 기록 |
| 4 | CLS 중앙값 | 0.1385 | ✘ (C2) |
| 5 | CLS 원인 | `body > div#cards` ← 1.2초 뒤 배너 삽입 | ✘ |
| 6 | 랩 클릭 응답 지연 | 360ms (유효 3/3 중앙값) | ✘ (C5) |
| 7 | TBT | 72ms | ✔ |
| 8 | 롱태스크 | 클릭 시 355~384ms | 목록화 |
| 9 | 총 전송 | 607,972B | ✘ |
| 10 | 이미지/JS | 605,727B / 0B | ✘ 이미지 |
| 11 | 중복 | 0건 | ✔ |
| 12 | 폰트 | 미사용 | 해당 없음 |
| 13 | 게이트 | 종료 코드 1 | ✘ |
| 14 | 기록 | 부록 C 양식 기입 | ✔ |

**판정: 랩 점검 미달 · 필드 CWV 미측정/보류** — 랩 점검에서 1·2·4·5·6·9·10·13번이 미달이라 실패 항목을 PERF-01·02·03·04·06으로 올리고(9·10번 전송량은 PERF-03, 13번 게이트는 PERF-08), 1순위(01·02·03·06)를 먼저 닫습니다. PERF-04(클릭 핸들러)는 8.3의 칸 표기대로 2순위로 넘깁니다. 필드 LCP·INP·CLS p75 데이터가 없으므로 **필드 CWV 판정은 `미측정/보류`**로 둡니다(부록 C.1·C.3 — 랩 수치만으로 CWV 통과/미달을 적지 않습니다).

---

# 10장 — CrUX p75 필드 데이터 읽기와 랩-필드 괴리

## 10.1 필드 데이터가 답하는 질문

3~7장의 모든 수치는 **랩(Lighthouse)** 값입니다. 랩은 같은 조건에서 비교하기 좋지만, 실제 사용자를 대표하지는 않습니다. 필드 데이터(real-user monitoring)는 실제 사용자가 겪은 값을 모읍니다. 공식 필드 데이터의 원천은 **Chrome UX Report(CrUX)** 입니다(사양: Chrome UX Report 개요 — https://developer.chrome.com/docs/crux, 2026-12-18 확인).

| 항목 | 내용 |
|---|---|
| 원천 | 사용 통계 전송에 동의한 Chrome 사용자의 실제 방문 |
| 기간 | 최근 **28일** 이동 창. 월별 데이터셋으로 공개 |
| 집계 단위 | **출처(origin)** 와 **페이지(URL)**. URL 단위는 트래픽이 충분할 때 제공 |
| 제공 지표 | LCP, INP, CLS(핵심) + FCP, TTFB(보조). 기기(모바일/데스크톱/태블릿)별 분리 |
| 값 | 구간별 분포(good/needs improvement/poor 백분율)와 **p75** |
| 보는 곳 | PageSpeed Insights, CrUX Dashboard, CrUX API, CrUX BigQuery 데이터셋 |

"CrUX에서 좋음" 판정은 **모바일과 데스크톱 각각의 p75가 세 지표 모두 좋음 경계 안**일 때입니다(사양: web.dev Core Web Vitals 평가 — https://web.dev/articles/vitals, 2026-12-18 확인). 출처는 통과인데 특정 페이지가 미달일 수 있고, 그 반대일 수도 있습니다. 그래서 판정은 **URL 단위**로 적습니다.

## 10.2 p75를 읽는 세 가지 방법

### 방법 1 — PageSpeed Insights (브라우저)

`pagespeed.web.dev`에 URL을 넣으면 **상단은 필드 데이터(실제 사용자)**, **하단은 랩 데이터(Lighthouse)** 가 나옵니다. 상단에서 확인할 것은 세 가지입니다.

1. **모바일 / 데스크톱 탭**을 각각 본다.
2. **출처와 페이지 구분** — "출처 데이터만 있음"이라고 뜨면 그 URL의 필드 데이터는 부족하다는 뜻이다.
3. 지표 카드를 눌러 **분포(좋음/개선 필요/나쁨)** 와 **p75** 를 적는다.

### 방법 2 — CrUX API (자동 수집)

한 URL의 최신 필드 데이터를 JSON으로 받습니다. API 키는 환경변수로만 다룹니다(코드·저장소에 넣지 않습니다).

```bash
curl -sS "https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=${CRUX_API_KEY}" \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://www.example.com/","formFactor":"PHONE"}'
```

- `formFactor` 값은 `PHONE`, `TABLET`, `DESKTOP`입니다. 빼면 전체 기기 합산입니다.
- 응답 `record.metrics.largest_contentful_paint` 안에 `percentiles.p75`와 `histogram`(구간별 밀도)이 있습니다.
- **CLS 백분위는 문자열로 반환**됩니다(부동소수 정밀도 보존). 숫자로 보고 싶으면 변환하되, 원문을 함께 보관합니다.
- 기간별 추이를 보려면 `queryHistoryRecord`를 씁니다. 기본 25주를 반환하고, `collectionPeriodCount`로 최대 40주(약 10개월)까지 늘릴 수 있습니다(사양: CrUX History API — https://developer.chrome.com/docs/crux/history-api, 2026-12-18 확인).
- 주의: 구간 경계는 응답의 `histogram[].start`로 확인합니다(CLS 히스토그램은 문자열).

### 방법 3 — CrUX BigQuery (대량·추이)

BigQuery에는 두 종류의 테이블이 있습니다. **월별 원본 테이블**(`chrome-ux-report.all.YYYYMM`, 구간별 히스토그램)과 **미리 집계된 요약 테이블**(`chrome-ux-report.materialized.*`, 등급 비율과 p75)(사양: CrUX BigQuery 스키마 — https://developer.chrome.com/docs/crux/bigquery, 2026-12-18 확인).

요약 테이블이 가장 빠릅니다. 한 출처의 월별 p75와 등급 비율을 한 번에 읽습니다. 컬럼 이름은 공식 문서의 `[fast|avg|slow]_<metric>`·`[small|medium|large]_cls`·`p75_<metric>` 규칙을 그대로 씁니다(공식 예제: https://github.com/GoogleChrome/CrUX/blob/master/sql/core-web-vitals.sql).

> **문법 예시·실행 미검증(미실행)** — 아래 두 SQL 블록은 공식 문서의 테이블·컬럼 규칙을 옮겨 쓴 문법 예시입니다. 이 책에서 BigQuery로 실행해 결과를 검증하지 않았습니다(스키마·컬럼 존재 여부 미확인).

```sql
-- [문법 예시·실행 미검증] 한 출처의 월별 CWV p75와 등급 비율 (CrUX 요약 테이블)
SELECT
  yyyymm,
  p75_lcp, fast_lcp AS good_lcp, avg_lcp AS ni_lcp, slow_lcp AS poor_lcp,
  p75_inp, fast_inp AS good_inp, avg_inp AS ni_inp, slow_inp AS poor_inp,
  p75_cls, small_cls AS good_cls, medium_cls AS ni_cls, large_cls AS poor_cls
FROM `chrome-ux-report.materialized.metrics_summary`
WHERE date >= '2026-01-01'            -- 요약 테이블은 date(YYYY-MM-01)로 파티션된다
  AND origin = 'https://www.example.com'
ORDER BY yyyymm DESC;
```

분포를 직접 계산해야 하면 원본 월별 테이블의 히스토그램을 펼칩니다. `form_factor.name`으로 기기를 나누고, 구간 경계는 1장 합격선(LCP 2,500·4,000ms)을 그대로 씁니다.

```sql
-- [문법 예시·실행 미검증] 한 출처·휴대폰의 LCP 등급 비율 (원본 월별 테이블, 히스토그램)
SELECT
  SUM(IF(bin.start < 2500, bin.density, 0)) AS good_lcp,
  SUM(IF(bin.start >= 2500 AND bin.start < 4000, bin.density, 0)) AS ni_lcp,
  SUM(IF(bin.start >= 4000, bin.density, 0)) AS poor_lcp
FROM `chrome-ux-report.all.202611`,
  UNNEST(largest_contentful_paint.histogram.bin) AS bin
WHERE origin = 'https://www.example.com'
  AND form_factor.name = 'phone';
```

- **BigQuery는 출처(origin) 단위만 제공합니다.** 10.1에서 말한 URL(페이지) 단위 값은 CrUX API·PSI에서만 나오고, BigQuery에는 경로별 행이 없습니다. 페이지 단위가 필요하면 자체 RUM(10.5)으로 모읍니다.
- 요약 테이블의 p75는 **구간 히스토그램에서 해석한 근사값**입니다(히스토그램 구간 폭에 맞춰 값이 떨어짐). 정밀한 값이 아니라 판정용 근사치로 읽습니다.
- 비용이 붙으므로 `WHERE origin = …`처럼 스캔을 줄여 쓰고, 먼저 dry run으로 읽는 양을 확인합니다. 이 책은 BigQuery 쿼리를 실행하지 않았고 문법 예시로만 적습니다(`미측정` — 문법 예시·실행 미검증).

## 10.3 응답을 판정으로 바꾸는 예 — 가상 예시

아래는 설명을 위한 **가상의 응답 값**입니다(실제 사이트 아님).

| 지표(모바일) | 좋음 | 개선 필요 | 나쁨 | p75 | 판정 |
|---|---:|---:|---:|---:|---|
| LCP | 62% | 21% | 17% | **3.4s** | ✘ (2.5s 초과) |
| INP | 61% | 26% | 13% | **240ms** | ✘ (200ms 초과) |
| CLS | 93% | 5% | 2% | **0.07** | ✔ |

- p75 LCP 3.4s는 "방문의 75%가 3.4초 이하"라는 뜻입니다. 이 값이 좋음 62%·개선 필요 21%·나쁨 17% 분포와 맞는지 검산해 봅니다. 좋음 62% + 개선 필요 21% = 83%이므로, 75번째 백분위는 **개선 필요 구간(2.5~4.0s) 안**에 있어야 합니다. 3.4s는 맞습니다. 그래서 **분포와 p75를 교차 확인**합니다.
- **분포와 p75가 맞는지 확인하는 규칙 세 가지.** p75는 "방문의 75%가 이 값 이하"라는 뜻이므로, 등급 비율과 반드시 같이 움직입니다.
  1. **좋음 비율이 75% 이상이면, p75는 반드시 좋음 경계 이하**입니다(아니면 모순). CLS가 그 예입니다 — 좋음 93%이므로 p75는 0.1 이하여야 하고, 0.07은 맞습니다.
  2. **나쁨 비율이 25%를 넘으면, p75는 반드시 나쁨 구간**입니다. 나쁨이 4분의 1을 넘으면 75번째 백분위 자체가 나쁨 구간에 들어갑니다.
  3. **좋음이 75% 미만이고 나쁨이 25% 이하이면, p75는 개선 필요 구간**(좋음 상한 초과~나쁨 하한 이하)입니다. LCP와 INP가 여기에 해당합니다.
- **INP 검산**: 좋음 61% < 75%, 나쁨 13% ≤ 25%이므로 p75는 200~500ms여야 합니다. 240ms는 맞습니다. 참고로 **좋음이 88%인 분포에 p75 240ms를 붙이면 모순입니다** — 좋음이 88%면 p75는 200ms 이하여야 합니다. 분포와 p75는 같은 분포에서 나온 값이어야 합니다.
- 판정: **CWV 미달** — LCP·INP가 "개선 필요" 구간이고, p75라서 합격선 초과. 이럴 때 랩에서 LCP 4구간과 TBT를 보고, 5장의 랩 클릭 측정으로 INP 원인 후보를 좁힙니다(필드 INP의 원인은 로컬 진단 attribution으로 확인 — 외부 전송 금지).
- 개선 우선순위: LCP 3.4s(가장 큰 격차) → INP 240ms. CLS는 통과지만 0.07은 0.1에 가깝지 않으므로 참고.

## 10.4 랩-필드 괴리: 같은 사이트인데 숫자가 다르다

랩과 필드는 재는 세계가 다릅니다. 그래서 "랩 100점인데 CrUX가 나쁘다"는 모순이 자주 일어납니다.

| 항목 | 랩(Lighthouse) | 필드(CrUX) |
|---|---|---|
| 표본 | 방문 1회(시뮬레이션), 차가운 캐시 | 28일간 실제 방문 다수 |
| 기기·회선 | 고정(모바일 412px, CPU 4배, RTT 150ms) | 사용자마다 제각각(저가폰, 4G, Wi-Fi) |
| 상호작용 | 없음(INP 없음, TBT만) | 있음(INP 직접 측정) |
| 위치·시간대 | 측정 서버 위치 한 곳 | 지리·시간대 분포 |
| 지표 | LCP·CLS·TBT·FCP·SI | LCP·INP·CLS·FCP·TTFB(p75) |
| 지연 | 즉시 | 28일 이동 창(수일 지연) |
| 집계 | 3회 중앙값 | p75 |

### 괴리 원인별 해석 표

| 관찰 | 가능한 원인 | 다음 확인 |
|---|---|---|
| 랩 LCP 좋음(1.2s) · 필드 LCP 나쁨(3.4s) | 실제 사용자 회선·기기가 느림, 캐시 없는 첫 방문, 지연이 큰 서드파티, 특정 지역 | CrUX 기기별 분리, TTFB p75, 지역/서드파티 로그, 실제 4G 기기 테스트 |
| 랩 CLS 0.0000 · 필드 CLS 0.12 | 랩은 한 번의 로드만 본다. 실제로는 늦은 배너·쿠키 배너·세션 중 shift가 흔함 | 로컬에서 `onCLS` attribution으로 shift 대상·시각 확인(전송 금지, 4.7·10.5) |
| 랩 TBT 72ms(좋음) · 랩 클릭 응답 360ms(개선 필요) · 필드 INP p75 240ms(개선 필요) | **랩은 로딩 구간만 재고, 클릭도 한 번뿐**(5.2·5.3) — 필드 INP는 방문 전체 상호작용의 p75 | 로컬에서 `onINP` attribution으로 대상·구간 확인(전송 금지, 10.5), 5장 Playwright로 재현 |
| 랩 LCP 나쁨(3.7s) · 필드 LCP 좋음(2.0s) | 랩 스로틀이 실제보다 가혹, 또는 필드가 캐시 적중·고속 기기 비중이 큼 | 분포 좋음 비율·네트워크 유형, 랩을 데스크톱 프리셋으로도 비교 |
| 필드 데이터가 아예 없음 | 트래픽이 CrUX 최소 표본 미만, 또는 URL 단위 미제공(출처만) | 출처 데이터라도 읽고, 자체 RUM으로 URL 단위 수집 |

### 괴리 대응 순서

1. **지표가 같은지 확인**: 랩 TBT와 필드 INP를 같은 줄에 놓고 비교하지 않습니다. 랩은 LCP·CLS·TBT(대리)를, 필드는 LCP·INP·CLS의 p75를 봅니다. 이름도 "랩 TBT", "랩 클릭 응답 지연", "필드 INP p75"로 구분해 적습니다.
2. **기기·기간을 맞춘다**: PSI의 모바일 필드와 모바일 랩을 비교합니다. 데스크톱 랩과 모바일 필드를 섞으면 결론이 반대로 나옵니다.
3. **상호작용 지표는 필드·클릭 실측으로만**: INP가 나쁘면 5장 스크립트로 대표 버튼을 눌러 재현합니다. 여기까지만 해도 "어느 버튼이 느린지"는 알 수 있지만, 방문 전체의 판정값은 필드 p75입니다.
4. **랩이 좋고 필드가 나쁘면 필드를 믿는다**: 판정은 p75가 기준입니다. 그 반대(랩 나쁨·필드 좋음)면 랩 조건을 다시 확인합니다.

## 10.5 자체 RUM으로 필드 데이터를 모은다

CrUX에 들어갈 만큼 트래픽이 없거나 더 빠른 피드백이 필요하면, 자체 RUM을 붙입니다. `web-vitals` 라이브러리(4.2.4 기준)의 `onLCP`·`onINP`·`onCLS`로 세 지표를 모아 집계 엔드포인트로 보냅니다. 표준 빌드와 attribution 빌드는 함수 사용법이 같고, attribution 빌드에서만 `metric.attribution`이 붙습니다(사양: web-vitals README — https://github.com/GoogleChrome/web-vitals, 2026-12-18 확인). 다만 **서버로 보내는 것은 §5.8 허용목록의 지표 값과 비식별 분류, 중복 제거용 가명성 지표 키 `metric.id`뿐**이며, `metric.attribution` 전체와 원시 `location.pathname`은 보내지 않습니다. `metric.id`와 클라이언트 IP·서버/프록시 접근 로그의 서버 측 최소화는 §5.8과 같습니다.

```js
// rum-vitals.mjs — web-vitals 4.2.4 attribution 빌드로 LCP·INP·CLS 지표 값을 모아 집계 엔드포인트로 보낸다.
// npm i web-vitals@4.2.4
import { onLCP, onINP, onCLS } from 'web-vitals/attribution';

// 페이지 분류는 사전에 정한 비식별 라우트 이름만 쓴다(원시 경로·쿼리·ID는 보내지 않는다).
const ROUTES = [
  [/^\/$/, 'home'],
  [/^\/items\/[^/]+\/?$/, 'item_detail'],
  [/^\/cart\/?$/, 'cart'],
  [/^\/checkout\/?$/, 'checkout'],
];
const routeGroup = (pathname) => (ROUTES.find(([re]) => re.test(pathname)) || [null, 'other'])[1];
const deviceClass = () => (matchMedia('(pointer: coarse)').matches ? 'touch' : 'desktop');
const loadState = () => document.readyState;   // 'loading' | 'interactive' | 'complete'

// 같은 출처로만 보낸다. 쿠키(Cookie 헤더)와 리퍼러(Referer 헤더)를 싣지 않는다(5.8).
// 단, 이 설정은 본문의 metric.id와 클라이언트 IP·서버 접근 로그까지 지우지 않는다(서버 측 최소화 필요).
function post(body) {
  return fetch('/rum/vitals', {
    method: 'POST',
    body,
    keepalive: true,
    credentials: 'omit',              // Cookie 헤더를 붙이지 않는다(세션 값 차단)
    referrerPolicy: 'no-referrer',    // Referer 헤더를 붙이지 않는다(원시 경로·쿼리 차단)
    mode: 'same-origin',
    cache: 'no-store',
    headers: { 'Content-Type': 'application/json' },
  }).catch(() => {});
}

// 같은 방문·같은 지표(name+id)의 같은 값은 다시 보내지 않는다(중복 보고 방지).
const lastSent = new Map();

function send(metric) {
  const key = `${metric.name}:${metric.id}`;
  if (lastSent.get(key) === metric.value) return;
  lastSent.set(key, metric.value);

  // 허용목록(§5.8 필드 표와 같은 9개 필드)만 보낸다.
  // metric.attribution 전체, location.pathname 원문, 요소 선택자·자원 주소는 넣지 않는다.
  const body = JSON.stringify({
    name: metric.name,                 // 'LCP' | 'INP' | 'CLS'
    value: metric.value,               // LCP·INP는 ms, CLS는 무단위
    delta: metric.delta,               // 같은 id의 이전 보고 대비 증가분
    rating: metric.rating,             // 'good' | 'needs-improvement' | 'poor'
    id: metric.id,                     // 중복 제거용 가명성 지표 키(방문 단위 고유 값)
    navigationType: metric.navigationType,
    routeGroup: routeGroup(location.pathname),  // 사전에 정한 비식별 라우트 이름
    deviceClass: deviceClass(),        // 'touch' | 'desktop'
    loadState: loadState(),            // 'loading' | 'interactive' | 'complete'
  });
  post(body);
}

onLCP(send);
onINP(send);
onCLS(send);
```

**전송 본문 필드(§5.8 허용목록 표와 동일)** — `send()`가 보내는 필드는 `name`·`value`·`delta`·`rating`·`id`·`navigationType`·`routeGroup`·`deviceClass`·`loadState` 9개뿐입니다. 원시 경로·쿼리·선택자·요소·자원 주소는 이 목록에 없습니다. 여기서 `id`(`metric.id`)는 중복 제거용 **가명성 지표 키**이며, 클라이언트 IP·서버/프록시 접근 로그는 요청에 수반되므로 서버 측에서 따로 최소화합니다(5.8).

**상세 진단 — 외부 전송 없는 로컬 확인 예제**(아래는 콘솔에서만 보고 서버로 보내지 않습니다):

```js
// 로컬 진단 예제 — console.debug 로만 확인한다. 어떤 값도 외부로 보내지 않는다.
import { onLCP, onINP, onCLS } from 'web-vitals/attribution';

onLCP((m) => console.debug('[로컬 LCP]', {
  value: m.value,
  element: m.attribution?.element?.tagName,   // 로컬 확인 전용
  url: m.attribution?.url,                    // 로컬 확인 전용 — 서버 전송 금지
  timeToFirstByte: m.attribution?.timeToFirstByte,
  resourceLoadDelay: m.attribution?.resourceLoadDelay,
  resourceLoadDuration: m.attribution?.resourceLoadDuration,
  elementRenderDelay: m.attribution?.elementRenderDelay,
}));
onINP((m) => console.debug('[로컬 INP]', {
  value: m.value,
  target: m.attribution?.interactionTarget,   // 선택자 — 로컬 확인 전용, 서버 전송 금지
  interactionType: m.attribution?.interactionType,
  inputDelay: m.attribution?.inputDelay,
  processingDuration: m.attribution?.processingDuration,
  presentationDelay: m.attribution?.presentationDelay,
}));
onCLS((m) => console.debug('[로컬 CLS]', {
  value: m.value,
  largestShiftTarget: m.attribution?.largestShiftTarget,  // 선택자 — 로컬 확인 전용
  largestShiftTime: m.attribution?.largestShiftTime,
  largestShiftValue: m.attribution?.largestShiftValue,
}));
```

**`attribution`에 실제로 들어오는 상세 진단 필드**(web-vitals 4.2.4 문서 기준) — **로컬 확인 전용, 서버 전송 금지**: 

| 지표 | 필드 |
|---|---|
| LCP | `element`, `url`, `timeToFirstByte`, `resourceLoadDelay`, `resourceLoadDuration`, `elementRenderDelay`, `navigationEntry`, `lcpResourceEntry`, `lcpEntry` |
| INP | `interactionTarget`, `interactionType`, `interactionTime`, `nextPaintTime`, `inputDelay`, `processingDuration`, `presentationDelay`, `processedEventEntries`, `longAnimationFrameEntries`, `loadState` |
| CLS | `largestShiftTarget`, `largestShiftTime`, `largestShiftValue`, `largestShiftEntry`, `largestShiftSource`, `loadState` |

**언제 보고되나 — 시점을 알아야 집계가 맞습니다.**

| 상황 | 동작 |
|---|---|
| CLS·INP | 페이지 `visibilityState`가 `hidden`으로 바뀔 때마다 라이브러리가 보고합니다. 탭을 닫거나 다른 앱으로 가는 시점이 마지막 보고 지점입니다. |
| LCP | 상호작용·스크롤 등으로 LCP 후보가 확정되거나 페이지가 숨겨질 때 보고됩니다. |
| INP | **상호작용이 한 번도 없으면 보고되지 않습니다.** 수집 0건을 "INP 좋음"으로 읽지 않습니다. |
| CLS·FCP·LCP | 페이지가 백그라운드에서 로드되면 보고되지 않습니다. |
| bfcache 복원 | 새 `id`로 다시 보고됩니다. 한 방문으로 합치지 않습니다. |

- **같은 `id`의 반복 보고 처리** — 같은 방문·같은 `name`+`id`로 보고가 여러 번 올 수 있습니다(예: hidden → 다시 보임, bfcache 복원). 클라이언트는 같은 `name`+`id`의 같은 `value`를 다시 보내지 않고(위 `lastSent`), 서버는 **`name`+`id`별 마지막 `value` 1건**만 그 방문의 값으로 집계합니다. `delta`는 흐름 확인용이며 `value`에 다시 더하지 않습니다.
- `reportAllChanges`는 디버깅용입니다. 값이 바뀔 때마다 콜백이 불리므로, 운영 수집에는 쓰지 않는 것이 문서의 권고입니다. 5.8의 짧은 스니펫도 같은 이유로 쓰지 않습니다.

| 원칙 | 내용 |
|---|---|
| 개인정보 | 허용목록의 지표명·값·등급·비식별 분류(`routeGroup`·`deviceClass`·`loadState`·`navigationType`)와 중복 제거용 **가명성 지표 키** `metric.id`만 보낸다. 원시 경로·쿼리·선택자·요소·자원 주소·이름·이메일·전화번호·쿠키·세션 값은 보내지 않는다. 요청 **헤더**에서는 `credentials: 'omit'`으로 `Cookie`, `referrerPolicy: 'no-referrer'`로 `Referer`(원시 경로·쿼리)를 싣지 않는다(5.8 실측). 다만 이 설정은 페이로드의 `metric.id`나 HTTP 요청에 수반되는 클라이언트 IP·서버/프록시 접근 로그까지 제거하지 않는다 — 서버/프록시 측에서 IP·접근 로그의 익명화/마스킹, 보관 기간 제한, 접근 권한 통제, 재식별 위험 검토·최소화를 수행한다(5.8) |
| 라우트 분류 | 페이지 구분이 필요하면 `/items/:id` 같은 원시 경로 대신 사전에 정한 비식별 라우트 이름(`routeGroup`)만 쓴다. 목록에 없는 경로는 `other` |
| 중복 집계 | 같은 `name`+`id`의 반복 보고는 마지막 `value` 1건만 집계한다. `delta`는 다시 더하지 않는다 |
| 표본 | 페이지별로 충분한 표본(예: 주 100건 이상)이 쌓인 뒤 판정 |
| 집계 | 페이지×기기별 **p75** 를 계산해 1장 합격선과 비교 |
| 보관 | 원시 이벤트·클라이언트 IP·접근 로그의 보관 기간을 정하고(예: 30일) 그 뒤 집계만 남긴다 |
| 인증 | 엔드포인트는 남용 방지를 위한 최소한의 보호(요청 수 제한)를 두고, 허용목록 밖 개인 식별자는 수집하지 않는다. 접근 권한은 필요한 인원으로 최소 통제한다 |

이 책에서 자체 RUM 서버를 세워 지표를 집계·판정하지는 않았습니다(`미측정`). 다만 두 스니펫의 **전송부는 로컬 HTTP 서버와 Chromium으로 실제 실행해** 본문 9개 필드와 요청 헤더(`Referer`·`Cookie` 없음)를 확인했습니다(5.8 표). 그중 `metric.id`와 클라이언트 IP·서버/프록시 접근 로그의 수집·보관·마스킹은 이 확인 범위 밖이며, 서버 측에서 별도로 최소화해야 합니다.

## 10.6 PageSpeed Insights 화면을 읽는 순서

10.2의 방법 1을 실제 화면에서 볼 때의 순서입니다. 위에서부터 읽되, **랩 점수를 먼저 보지 않습니다.**

1. **기기 탭을 고른다** — 모바일부터. 모바일이 사용자의 다수라면 모바일 판정이 우선입니다.
2. **상단 필드 데이터 카드** — "Core Web Vitals 통과/실패" 배지와 세 지표의 p75·등급을 적는다.
3. **출처/페이지 구분 안내문** — "출처 데이터만 사용 가능"이라면 이 URL의 필드 표본이 부족하다는 뜻이다. 분모를 적어 넣는다.
4. **핵심 지표 진단(접이식)** — 어떤 지표가 실패했는지, 영향받는 사용자 비율은 얼마인지.
5. **하단 랩 데이터(Lighthouse)** — 3회 중앙값이 아니므로 **참고값**으로만 적는다. "진단" 섹션의 감사 항목으로 원인을 본다.
6. **변동성** — 이 영역이 있으면 페이지가 얼마나 불안정한지 본다. 불안정하면 필드 p75를 우선 신뢰한다.

| PSI에서 자주 있는 오해 | 사실 |
|---|---|
| "랩 점수 95인데 필드가 안 좋으니 PSI가 틀렸다" | 랩과 필드는 다른 세계(10.4). 판정은 필드 p75 |
| "모바일 점수 60 = 불합격" | 점수는 참고값(1.3). 지표별 p75로 판정 |
| "필드 데이터가 없다 = 성능이 좋다" | 표본 부족·출처만 제공 등 데이터 없음의 뜻 |
| "데스크톱만 통과하면 된다" | 모바일과 데스크톱 **각각** 세 지표 p75가 좋음 안에 들어야 통과 |
| "어제 90이었는데 오늘 70이다" | 필드는 28일 이동 창이라 하루 변동으로 보지 않는다. 랩 변동 가능성도 확인 |

## 10.7 필드 데이터 판정 체크리스트

| # | 확인 | 통과 기준 |
|---|---|---|
| 1 | 세 지표 p75를 적었다 | LCP ≤ 2,500ms · INP ≤ 200ms · CLS ≤ 0.1 |
| 2 | 모바일·데스크톱을 분리했다 | 각각 판정 |
| 3 | 출처와 페이지를 구분했다 | 판정은 페이지(URL) 단위 |
| 4 | 분포와 p75가 모순되지 않는다 | 좋음 비율 ≥ 75% ↔ p75 좋음 경계 |
| 5 | 랩-필드 괴리 원인을 적었다 | 10.4 표에서 |
| 6 | INP가 나쁘면 클릭 실측으로 원인을 찾았다 | 5장 스크립트 |
| 7 | RUM 전송이 허용목록 9개 필드로 제한되고, `metric.id`·IP·접근 로그의 서버 측 최소화(마스킹·보관 기간·접근 통제)를 확인했다 | 코드·서버 설정 검토 |

---

# 결론 — 30일 성능 유지 루틴

## C1. 30일 캘린더 한눈에

성능은 "한 번 점검"이 아니라 "짧게 자주"가 이깁니다. 30일을 네 주로 나눠 무엇을 언제 하는지 정해 둡니다.

| 시기 | 할 일 | 산출물 | 확인 지표 |
|---|---|---|---|
| **1~3일** | 합격선 표·판정 규칙 고정(1장), 랩 환경 구축(2장), 대표 픽스처 3회 측정 | `PERF_THRESHOLDS.md`, `results/` 6개 JSON, 중앙값 표 | LCP·CLS·TBT 중앙값 |
| **4~7일** | 5대 페이지 중 대표 2개 측정, 고칠 목록 작성(8장), 1순위(영향도 상·난이도 하) 처리 | 고칠 목록 표, 전후 표 | 1순위 항목 0건 |
| **2주차** | CI 게이트 설치(7장), `baseline.json` 기록, 대표 클릭 3개 랩 클릭 응답 지연 실측(5장) | `lighthouserc.js`, 워크플로, 종료 코드 1→0 확인 | 게이트 필수 상태 검사 등록 |
| **3주차** | 2~3순위 항목 처리(카드 렌더 지연·폰트·번들), 리소스 예산 대조(6장), 중복 요청 점검 | 예산 대조표, `dup-report` 결과 | 총 ≤ 500KB, 이미지 ≤ 200KB |
| **4주차** | 나머지 5대 페이지 판정표 적용(9장), 필드 데이터 읽기(10장) 또는 RUM 준비, 30일 회고 | 5페이지 판정표, 필드 p75 표, 다음 달 목록 | p75 세 지표 좋음 |

## C2. 주간 리듬 — 매주 15분

| 요일 | 무엇을 | 얼마나 |
|---|---|---|
| 월 | 지난주 CI 게이트 실패 이력 확인, 실패한 PR 처리 | 5분 |
| 주 중(수) | `run_lh.sh` + `lh-report.mjs`로 기준선 재측정, `baseline.json`과 비교 | 5분 |
| 금 | 필드 데이터(CrUX 또는 RUM) p75 확인, 나빠진 페이지를 고칠 목록에 추가 | 5분 |

주간 체크리스트:

- [ ] 게이트 실패 PR 0건 또는 모두 처리됨
- [ ] 기준선 대비 LCP·CLS·TBT 중앙값이 악화되지 않음(허용: 5% 이내)
- [ ] 예산 초과 자원 0건(이미지 ≤ 200KB, JS ≤ 170KB, 총 ≤ 500KB)
- [ ] 새로 추가된 서드파티 스크립트 0개(또는 승인 기록)
- [ ] 필드 p75 세 지표가 좋음 경계 안

## C3. 월간 리듬 — 매달 1시간

1. **게이트의 기준값 재검토**: 사이트가 발전하면 예산·합격선(공식 경계는 고정)에 맞춘 내부 목표를 조정합니다. 조정은 커밋 메시지에 근거를 남깁니다.
2. **고칠 목록 재정렬**: 8장의 칸(영향도 × 난이도)을 다시 채웁니다. 3순위로 밀린 항목이 두 달 넘게 남아 있으면 설계 작업으로 올립니다.
3. **5대 페이지 판정표 갱신**: 페이지가 새로 생기거나 디자인이 바뀌면 같은 날 다시 잽니다.
4. **랩-필드 괴리 점검**: 랩은 좋은데 필드가 나쁜 페이지가 있으면 10.4 표로 원인을 찾습니다.
5. **기록**: 이번 달 p75와 랩 중앙값을 한 줄씩 남깁니다.

## C4. 누가 무엇을 하나

| 역할 | 하는 일 | 도구 |
|---|---|---|
| 개발(또는 바이브코딩 담당 AI) | 처방 적용, 전후 3회 측정, 기준선 갱신 | `run_lh.sh`, `lh-report.mjs`, `measure_inp.cjs` |
| 검토자 | 고칠 목록 우선순위 확인, 게이트 설정·업로드 차단 확인 | `lighthouserc.js`, 워크플로 |
| 운영·책임자 | 필드 데이터 확인, 예산 초과 시 결정 | PSI/CrUX, RUM |

작은 팀이라면 한 사람이 셋을 겸해도 됩니다. 다만 **처방한 사람과 판정하는 사람을 같은 날 같은 실행으로 묶지 않습니다** — 전후 표를 나란히 남기는 것으로 충분합니다.

## C5. 이 책의 핵심을 다섯 줄로

1. **합격선은 숫자다** — LCP ≤ 2.5초, INP ≤ 200ms, CLS ≤ 0.1. 종합 점수는 참고값이다.
2. **3회 중앙값으로 잰다** — 흔들리는 TBT를 한 번의 실행으로 판정하지 않는다.
3. **원인은 구간·요소·롱태스크로 찾는다** — LCP 4구간, CLS 원인 요소, 50ms 초과 롱태스크와 실제 클릭.
4. **Lighthouse는 INP를 못 잰다** — TBT 72ms인 페이지의 클릭이 360ms였다. 클릭은 실제로 눌러서 잰다.
5. **게이트로 막는다** — 단언 4개, 종료 코드 1, 공개 업로드 차단, 병합 차단.

## C6. 이 책에서 재지 않은 것(미측정 목록)

정직하게 남겨 둡니다. 다음 판에서 채울 항목입니다.

| 항목 | 왜 재지 않았나 | 어떻게 잴 것인가 |
|---|---|---|
| 운영 사이트의 실측 LCP·CLS·INP | 내부·비공개 대상, 공개 가능한 원자료만 실음 | 2장 스크립트를 내 사이트 스테이징에 적용 |
| CrUX API 실호출 응답 | API 키가 필요한 개인 작업 | 10.2의 curl을 키 환경변수로 1회 |
| BigQuery 쿼리 실행 | 비용·권한 | 콘솔에서 예시 쿼리 1회 |
| AVIF·WebP 등 포맷별 절감률 | PNG 2종만 측정 | 같은 그림을 포맷별로 변환해 전송량 비교 |
| 카드 200~500개 목록의 DOM·레이아웃 비용 | 픽스처는 60개 | 카드 수 파라미터화 후 3회 |
| RUM 서버 수집·집계 | 서버 미구축 | 10.5 스니펫으로 1주 수집 후 p75 계산 |
| 데스크톱 프리셋 실측 | 모바일 기본값만 측정 | `--preset=desktop`으로 같은 3회 |

## C7. 30일 점검표와 기준선 파일

30일 동안 무엇을 했는지 한 장으로 남깁니다. 빈칸은 매주 금요일 5분 동안 채우면 됩니다.

| 주차 | 대표 URL 2개의 LCP 중앙값 | CLS 중앙값 | TBT 중앙값 | 랩 클릭 응답 지연(유효 2회 이상 중앙값; 부족 시 보류) | 총 전송 | 게이트 상태 | 필드 p75(LCP/INP/CLS) | 이번 주 완료 항목 |
|---|---:|---:|---:|---:|---:|---|---|---|
| 1주 | | | | | | ☐ 등록 ☐ 미등록 | 미측정/—/— | |
| 2주 | | | | | | ☐ 통과 ☐ 실패 | 미측정/—/— | |
| 3주 | | | | | | ☐ 통과 ☐ 실패 | 미측정/—/— | |
| 4주 | | | | | | ☐ 통과 ☐ 실패 | __/__/__ | |

기준선 파일은 측정한 날의 중앙값을 그대로 옴기는 것으로 갱신합니다.

```json
{
  "measuredAt": "2026-12-18",
  "tool": "lighthouse 12.8.2 / @lhci/cli 0.14.0",
  "conditions": "mobile default, simulate throttling, 3 runs median",
  "thresholds": { "lcp": 2500, "inp": 200, "tbt": 200, "cls": 0.1 },
  "slow": { "lcp": 3753.4, "tbt": 72, "cls": 0.1385, "bytes": 607972, "imageBytes": 605727 },
  "fast": { "lcp": 1201.7, "tbt": 28, "cls": 0.0, "bytes": 103174, "imageBytes": 101562 }
}
```

- `thresholds`와 현재 중앙값을 같은 파일에 두면, 게시·리뷰 때 “무엇을 기준으로 통과였나”를 한 줄로 답할 수 있다.
- 날짜·도구 버전·조건을 빠트리면 나중에 비교할 수 없다. 측정 기록 양식(부록 C)과 같은 값을 쓰면 된다.

## C8. 마지막 한마디

바이브코딩은 "만드는 속도"를 사람 손에서 기계로 옮겼습니다. 이제 남은 병목은 "빠른가"를 **재는 습관**입니다. 이 책의 스크립트 네 개(`run_lh.sh`, `lh-report.mjs`, `measure_inp.cjs`, `lighthouserc.js`)면 합격선 판정과 회귀 차단이 됩니다. 첫날 3회 측정으로 시작해, 30일 뒤 p75 세 지표가 모두 좋음 경계 안에 들어오기를 바랍니다.

---

# 부록 A — `lighthouserc.js` + GitHub Actions YAML 전문

7장의 설정을 그대로 복사해 쓸 수 있게 모았습니다. 세 파일을 저장소 루트와 `.github/workflows/` 아래에 그대로 둡니다.

## A.1 `package.json` — 버전 고정

```json
{
  "name": "perf-lab",
  "private": true,
  "devDependencies": {
    "@lhci/cli": "0.14.0",
    "lighthouse": "12.8.2"
  },
  "scripts": {
    "gate": "lhci autorun --config=./lighthouserc.js"
  }
}
```

## A.2 `lighthouserc.js` 전문

```js
// lighthouserc.js — 성능 회귀 게이트 (Lighthouse CI 0.14.0 / Lighthouse 12.8.2)
// 사용법: TARGET_URL=http://127.0.0.1:8765/slow.html npx lhci autorun
module.exports = {
  ci: {
    collect: {
      url: [process.env.TARGET_URL || 'http://127.0.0.1:8765/slow.html'],
      numberOfRuns: 3,
      settings: {
        onlyCategories: ['performance'],
        chromeFlags: '--headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage',
      },
    },
    assert: {
      // 3회 수집값을 지표별 중앙값으로 모아 판정한다.
      // 기본값 'optimistic'은 통과하기 쉬운 회차를 고르므로 반드시 중앙값을 명시한다.
      aggregationMethod: 'median',
      assertions: {
        'largest-contentful-paint': ['error', { maxNumericValue: 2500 }],
        'cumulative-layout-shift': ['error', { maxNumericValue: 0.1 }],
        'total-blocking-time': ['error', { maxNumericValue: 200 }],
        'resource-summary:image:size': ['error', { maxNumericValue: 200000 }],
      },
    },
    upload: {
      target: 'filesystem',
      outputDir: './lhci_out',
    },
  },
};
```

**단언을 더 넣고 싶을 때** (선택):
- `'resource-summary:script:size': ['warn', { maxNumericValue: 170000 }]`
- `'resource-summary:total:size': ['warn', { maxNumericValue: 500000 }]`
- `'first-contentful-paint': ['warn', { maxNumericValue: 1800 }]`

`warn`은 로그에만 남기고 종료 코드를 1로 만들지 않습니다. 게이트를 닫으려면 `error`를 씁니다. `aggregationMethod`는 **단언마다 다르게 줄 수도 있습니다**(예: LCP만 `median`, 이미지 크기는 `pessimistic`).

## A.3 `.github/workflows/perf-gate.yml` 전문

아래 예는 **학습용(저장소 안의 `site/` 픽스처)** 입니다. 실제 서비스에 붙일 때는 `TARGET_URL`을 배포·프리뷰 URL로, `paths`를 실제 사이트 소스 경로로 바꿉니다(7.2의 두 가지 모드).

```yaml
name: perf-gate

on:
  pull_request:
    paths:
      - 'site/**'
      - 'lighthouserc.js'
      - 'package.json'
      - 'package-lock.json'

jobs:
  lighthouse:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'

      - name: 의존성 설치 (버전 고정)
        run: npm ci

      - name: 로컬 정적 서버 띄우기
        run: |
          python3 -m http.server 8765 --bind 127.0.0.1 --directory site >/dev/null 2>&1 &
          sleep 1
          curl -fsS http://127.0.0.1:8765/slow.html > /dev/null

      - name: Lighthouse CI 게이트 (단언 4개)
        env:
          TARGET_URL: http://127.0.0.1:8765/slow.html
        run: npx lhci autorun --config=./lighthouserc.js

      - name: 보고서 보관 (게이트 실패해도 남긴다)
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: lighthouse-report
          path: lhci_out/
          retention-days: 14
```

## A.4 로컬에서 게이트를 먼저 확인하는 순서

```bash
# 1) 서버를 띄운 터미널 A
python3 -m http.server 8765 --bind 127.0.0.1 --directory site

# 2) 터미널 B — 결함 판(학습용): 실패해야 정상
TARGET_URL=http://127.0.0.1:8765/slow.html npx lhci autorun --config=./lighthouserc.js ; echo "exit=$?"
# exit=1

# 3) 고친 판(학습용): 통과해야 정상
TARGET_URL=http://127.0.0.1:8765/fast.html npx lhci autorun --config=./lighthouserc.js ; echo "exit=$?"
# exit=0
```

2·3번은 **학습용**입니다. 같은 명령에서 `TARGET_URL`만 실제 배포 주소로 바꾸면 그때부터는 실패가 **회귀 신호**입니다.

## A.5 이 설정으로 확인한 실제 결과

A.2의 설정(3회 수집 + `aggregationMethod: 'median'`)으로 돌린 결과입니다(2026-12-18, Lighthouse CI 0.14.0 / Lighthouse 12.8.2). 중앙값은 3회 값을 뜻합니다.

| 대상 | 3회 값 | 중앙값 | 단언 결과 | 종료 코드 |
|---|---|---:|---|---:|
| `slow.html` (학습용) | LCP 3,754.1 · 3,752.2 · 3,750.9ms | 3,752.2ms | **✘** | |
| | CLS 0.1385117 × 3 | 0.1385117 | **✘** | |
| | TBT 10 · 35 · 45ms | 35ms | ✔ | |
| | 이미지 605,727B × 3 | 605,727B | **✘** | **1** |
| `fast.html` (학습용) | LCP 1,203.6 · 1,202.1 · 1,201.0ms | 1,202.1ms | ✔ | |
| | CLS 0 × 3 | 0.0000 | ✔ | |
| | TBT 79 · 46 · 34ms | 46ms | ✔ | |
| | 이미지 101,562B × 3 | 101,562B | ✔ | **0** |

- `upload.target: 'filesystem'`이므로 보고서는 `lhci_out/`에만 저장됩니다. **공개 임시 저장소 업로드 0건**입니다.
- 1회만 돌릴 때의 값(결함 판 LCP 3,754.3ms·TBT 72ms)과는 회차가 달라 숫자가 조금 다릅니다. 이 차이 때문에도 회차 하나가 아니라 **중앙값**으로 판정합니다(7.3).

---

# 부록 B — 결함/개선 픽스처 2벌 + 4장 실험 4벌 전문

이 책의 모든 주 실측 수치는 아래 두 HTML 파일(`site/slow.html`, `site/fast.html`)과 이미지 두 장(`site/hero.png` 605,537B, `site/hero-fast.png` 101,372B), 글꼴 한 개(`site/fonts/display.woff2` 148,444B)에서 나왔습니다. HTML 픽스처는 외부 라이브러리 없이 단독으로 열립니다. 이 책이 쓴 원본 에셋의 참고 정보는 다음과 같습니다(바이너리 파일 자체는 이 원고 저장소에 싣지 않았습니다).

| 에셋 | 용도 | 크기(바이트) | SHA-256(원본) |
|---|---|---|---:|
| `site/hero.png` | 1200×800 RGB PNG, 압축 안 한 대표 이미지 | 605,537B | `69325f0673210a3df52dafc301e057431cdd0f262d736c965e398787dbd63bd4` |
| `site/hero-fast.png` | 600×400 RGB PNG, 줄인 대표 이미지 | 101,372B | `fb34915d9c94d5e173f607bd597bca35845c48ef2d373fc4bc588de25287ac80` |
| `site/fonts/display.woff2` | 원본 픽스처의 글꼴 — Liberation Sans Bold 2.1.5의 WOFF2 변환(라틴 전용, B.3 제목 한글 31자 중 지원 0자). 내부 글리프는 확인하지 못함 | 148,444B | `715374a1dae4f7512d840ef78d024f529a6afa03af2a6cc01cc82a49b0a50d1a` |

> **대체 에셋 경고** — B.0의 생성 명령으로 만든 합성 대체 에셋은 원본과 바이트 크기·글꼴 데이터가 다릅니다. **대체 에셋을 쓰면 바이트 수·LCP·FCP·CLS 수치가 본문의 측정값과 달라집니다.** 대체 실행 결과를 이 책의 기존 측정값처럼 인용하지 말고, 독자 환경의 새 기준값으로만 쓰십시오.

### B.0.1 실습 에셋의 출처와 이용 조건, 원본 미확보 범위 (표지·삽화와 별건)

이 절은 **실습·측정에 쓴 바이너리 에셋**만 다룹니다. 책 표지·삽화의 이미지와는 별건입니다. 실습에는 원본(이 책 실측에 쓴 파일)과 대체(독자가 B.0 명령으로 만드는 파일)가 있습니다.

**① 출처와 이용 조건**

| 에셋 | 출처(어디서 구했나) | 이용 조건(라이선스) | 이 원고 저장소 수록 |
|---|---|---|---|
| 원본 `site/hero.png` (605,537B, SHA-256 `69325f06…bd63bd4`) | 이 책 실측을 위해 **자체 제작**한 합성 그라데이션 PNG(1200×800 RGB, IHDR·IDAT·IEND만 있는 단순 생성 파일). 외부 사진·스톡 이미지·제3자 저작물을 쓰지 않았고, 픽셀 값이 좌표 기반 결정적 그라데이션임을 확인했습니다. 생성 스크립트 원문은 이 원고에 싣지 않았습니다 | 자체 생성 합성물 — 제3자 저작물의 이용 조건 없음(실험·실습 목적 자유 사용) | ✘ (크기·SHA-256만 기재) |
| 원본 `site/hero-fast.png` (101,372B, SHA-256 `fb34915d…5287ac80`) | 위와 같은 **자체 제작** 합성 그라데이션 PNG(600×400 RGB). 외부 이미지 미사용, 생성 스크립트 원문 미수록 | 위와 같음(자체 생성) | ✘ |
| 원본 `site/fonts/display.woff2` (148,444B, SHA-256 `715374a1…b0a50d1a`) | **Liberation Sans Bold 2.1.5**의 WOFF2 변환본(라틴 전용, B.3 제목 한글 31자 지원 0자 — 내부 글리프는 확인하지 못함). 글꼴 `name` 테이블에서 Family `Liberation Sans`, Version `2.1.5`, 라이선스 ID 13 `Licensed under the SIL Open Font License, Version 1.1`, ID 14 `http://scripts.sil.org/OFL`을 확인했습니다. 내려받은 경로와 변환 도구·절차는 기록이 없어 확인하지 못했습니다 | **SIL Open Font License 1.1 (OFL-1.1)** — 자유 사용·수정·재배포 가능, 수정본 배포 시 저작권 고지·라이선스 동봉, 글꼴 단독 판매 금지 | ✘ |
| 대체 `site/hero.png`·`site/hero-fast.png` (463,027B·243,800B) | B.0의 **Python 표준 라이브러리(`zlib`·`struct`) 스크립트로 자체 생성**하는 결정적 그라데이션 PNG. 외부 이미지 미사용 | 자체 생성 합성물 — 제3자 이용 조건 없음 | 명령만 수록 |
| 대체 `NotoSansCJKkr-Regular.otf` (16,433,112B, SHA-256 `6bcb2a07…af7e992a`) | 공식 `notofonts/noto-cjk` 저장소 **Sans 2.004** 배포본의 단일 OTF — `https://github.com/notofonts/noto-cjk/releases/tag/Sans2.004` · 내려받기 `https://raw.githubusercontent.com/notofonts/noto-cjk/Sans2.004/Sans/OTF/Korean/NotoSansCJKkr-Regular.otf` (2026-12-18 HTTP 200·16,433,112B 확인) | **SIL Open Font License 1.1 (OFL-1.1)** — 글꼴 `name` 테이블 ID 13(표준 OFL 1.1 전문)·ID 14(`http://scripts.sil.org/OFL`)와 배포본 `LICENSE`에서 확인 | ✘ (내려받기 주소만 수록) |
| 대체 `site/fonts/display.woff2` (1,008,080B, SHA-256 `3bad4cbb…514d4efdf`) | 공식 Noto OTF를 B.0 스크립트로 서브셋 변환한 WOFF2(`fonttools`·`brotli`; 도구 버전·입력 해시는 B.0.2) | OFL-1.1(원 글꼴과 같은 라이선스) — 수정본 배포 시 저작권 고지·라이선스 동봉, 글꼴 단독 판매 금지 | ✘ (변환 명령만 수록) |

**② 원본 미확보 시 범위 구분 — 대체 파일로 시험·재현한 범위와 원본 재현이 되지 않은 범위**

원본 바이너리(원본 `hero.png`·`hero-fast.png`·`display.woff2`)는 이 원고 저장소에 싣지 않았고, 접근할 수 있는 원본 아카이브·첨부 위치도 제공하지 않아 독자·검수자는 **원본 파일을 확보할 수 없습니다**. 따라서 독자는 B.0의 **합성 대체 PNG**와 **공식 Noto 서브셋 WOFF2**로만 재현하게 되며, 두 범위는 다음과 같이 갈립니다.

| 구분 | 대체 파일(합성 PNG·공식 Noto 서브셋 WOFF2)로 시험·재현한 범위 | 원본 파일 미확보로 원본 재현이 되지 않은 범위 |
|---|---|---|
| 이미지(PNG) | · HTML·CSS 구조와 이미지 크기(1200×800·600×400)에 따른 레이아웃·CLS 반응(B.3.5: `cls-image.html` CLS 0.1783 / `cls-image-fixed.html` 0.0000)<br>· B.0 명령으로 합성 PNG 재생성(같은 환경에서 463,027B·243,800B)<br>· 이미지 파일 크기·압축률에 따라 LCP·전송량·Render Delay가 달라진다는 구조적 동작 | · 원본 파일 크기(605,537B·101,372B)와 바이트 단위 전송량(605,727B·101,562B)<br>· 본문 주 실측 수치(LCP 3,753ms·1,202ms, FCP, CLS 0.1385, Render Delay, 4구간 분해, 성능 점수 83/100, 2·3장 표)의 숫자 재현<br>· 원본 PNG 해시(`69325f06…`·`fb34915d…`) 일치 확인 |
| 글꼴(WOFF2) | · 공식 Noto OTF의 한글 글리프 지원(31/31)과 웹폰트 글리프 교체(캔버스 폭 −35px, 픽셀 차이 39.9%)<br>· `font-swap.html?delay=1200`(CLS 0.0069)·`font-opt.html`(CLS 0.0000) 구동(B.3.5)<br>· B.0 변환 스크립트의 allowlist·SHA-256·라이선스(OFL-1.1) 확인 절차와 변환 결과(1,008,080B, SHA-256 `3bad4cbb…`) | · 원본 `display.woff2`(148,444B)의 내부 글리프·글꼴 모양 — 라틴 전용 Liberation Sans Bold 2.1.5 변환본이라 한글 31자 지원 0자, 제목 글자가 실제로 웹폰트 글리프로 바뀌었는지 확인 불가<br>· 4.5 실험 수치(CLS 0.0020 → 0.0000, FCP 1,212 → 611ms)와 148,444B 바이트 크기<br>· 원본 WOFF2 해시(`715374a1…`) 일치 확인 |
| 공통 | · 부록 B.0·B.3 명령·코드의 실행 가능성, 파일 형식, 라이선스 확인·유효 회차 판정 규칙 | · 원본 PNG·WOFF2 원본 바이트를 쓴 회차의 독립 재현과 원본 해시 대조 |

> **요약** — 대체 파일로는 **절차·구조·규칙이 재현**되고, 원본 파일의 바이트 크기·해시에 의존하는 **본문 주 실측 숫자는 원본 파일 없이 독립 재현되지 않습니다**.

## B.0 재현 자료 — 합성 대체 에셋 만들기

원본 바이너리 에셋은 공개 저장소에 싣지 않았으므로, 독자는 프로젝트 루트(`package.json`이 있는 곳)에서 아래 명령으로 같은 크기·용도의 합성 에셋을 만듭니다. 그림은 Python 표준 라이브러리만으로 만든 결정적 그라데이션 PNG입니다.

글꼴은 **한글 글리프를 가진 SIL OFL 글꼴**을 씁니다. 4.5의 FOUT 실험은 제목의 한글 글자가 웹폰트 글리프로 **실제로 바뀌어야** 성립하기 때문입니다. 원본 픽스처에 쓴 Liberation Sans Bold는 라틴 전용이라 B.3 제목의 한글 31자를 하나도 그리지 못합니다(1.07.4·2.1.5 두 판본 모두 0자 — 2026-12-18 직접 확인). 아래 스크립트는 라이선스 문자열 부분일치로 임의의 시스템 글꼴을 고르지 않습니다. 대신 공식 배포본으로 확인해 **고정 allowlist**에 올린 글꼴·face만 자동 선택합니다 — 파일 이름·face 번호·Family(name ID 1)·PostScriptName(name ID 6)·파일 SHA-256·라이선스 ID 13/14 전문(표준 OFL 1.1 문구, `http(s)://scripts.sil.org/OFL` URL, 부정문 없음)이 **모두 정확히 일치**해야 통과하고, 그 밖의 시스템 글꼴(`.ttf` 등)·임의의 파일·컬렉션(`.ttc`)은 face마다 자동 선택에서 제외합니다.

**기본값은 공식 Noto Sans CJK KR 2.004 배포의 단일 OTF 한 건**입니다. `NotoSansCJKkr-Regular.otf`(16,433,112B, face 0, SHA-256 `6bcb2a0703aa137e874fc2dffa85f6c21ba9a67fa329e81b8c801663af7e992a`)를 `https://raw.githubusercontent.com/notofonts/noto-cjk/Sans2.004/Sans/OTF/Korean/NotoSansCJKkr-Regular.otf`(배포 페이지 `https://github.com/notofonts/noto-cjk/releases/tag/Sans2.004`)에서 내려받아 `~/.fonts/`에 넣으면 자동 선택됩니다. 이 파일의 `name` 테이블을 직접 읽어 확인한 값은 Family(ID 1) `Noto Sans CJK KR`, PostScriptName(ID 6) `NotoSansCJKkr-Regular`, 라이선스(ID 13) 표준 SIL OFL 1.1 전문, 라이선스 URL(ID 14) `http://scripts.sil.org/OFL`이며, typographic family(ID 16) 레코드는 이 파일에 들어 있지 않습니다. 단일 OTF이므로 컬렉션이 아니고 face는 0 하나뿐입니다. allowlist에는 이 한 건만 올라 있습니다.

통과한 글꼴은 B.3 제목의 한글 31자를 모두 그릴 수 있는지(`getBestCmap`)를 확인합니다. 공식 OTF를 쓰는 경우에도 이 검사를 그대로 거칩니다. 컬렉션(`.ttc`·`.otc`)은 face마다 allowlist와 대조해 통과한 face 번호를 고르고, 그 번호를 후보 확인(`TTFont(path, fontNumber=face)`)과 변환(`subset.Options.font_number`) 양쪽에 똑같이 넘깁니다(컬렉션을 face 번호 없이 열면 `TTLibFileIsCollectionError`가 납니다).

allowlist에 없는 글꼴 — 시스템에 이미 설치된 `.ttf`(배포 묶음이나 변환본일 수 있어 출처를 특정할 수 없습니다), Google Fonts의 Noto Sans KR 같은 다른 배포본, 컬렉션(`.ttc`·`.otc`) — 을 쓰려면 이용 조건을 사용자가 직접 확인한 뒤 `FONT_PATH=<경로>`와 `FONT_LICENSE_VERIFIED=1`을 함께 지정합니다(컬렉션이면 `FONT_FACE=<번호>`도). `FONT_PATH`를 지정했는데 `FONT_LICENSE_VERIFIED=1`이 없으면 안내와 함께 즉시 중단하고, 컬렉션에 `FONT_FACE`가 없어도 즉시 중단합니다.

```bash
# 부록 B.0 — 합성 대체 에셋 준비 (프로젝트 루트에서 실행)
mkdir -p site/fonts
python3 - <<'PY'
import struct, zlib
def png(path, w, h):
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            r = x * 255 // (w - 1)
            g = y * 255 // (h - 1)
            b = (x + y) * 255 // (w + h - 2)
            row += bytes((r, g, b))
        rows.append(bytes(row))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    data = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 6))
            + chunk(b"IEND", b""))
    open(path, "wb").write(data)
    print(path, len(data), "bytes")
png("site/hero.png", 1200, 800)
png("site/hero-fast.png", 600, 400)
PY

# display.woff2 — 공식 SIL OFL 배포본으로 확인된 글꼴만 자동 선택해 WOFF2로 변환 (fonttools·brotli 필요)
python3 -m pip install -q fonttools brotli
python3 - <<'PY'
import glob, hashlib, os, sys
from fontTools import subset
from fontTools.ttLib import TTFont, TTCollection

HEAD = "겨울 시즌 한정 판매 오늘 시작됩니다 새로운 상품을 만나 보세요 지금 바로 확인하세요"
OUT = "site/fonts/display.woff2"

# ① 자동 선택 고정 allowlist — 공식 배포본에서 내려받아 확인한 글꼴·face 만 등록한다.
#    파일 이름·face·Family·PostScriptName·SHA-256·라이선스 ID 13/14 전문이 모두 일치해야 통과한다.
#    여기 없는 시스템 글꼴(.ttf 등)과 임의의 파일·컬렉션(.ttc)은 자동 선택하지 않는다.
OFL13 = ("This Font Software is licensed under the SIL Open Font License, Version 1.1. "
         "This Font Software is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR "
         "CONDITIONS OF ANY KIND, either express or implied. See the SIL Open Font License "
         "for the specific language, permissions and limitations governing your use of this Font Software.")
OFL14 = {"http://scripts.sil.org/OFL", "https://scripts.sil.org/OFL"}
NEGATIONS = ("not licensed", "not under", "not covered", "unlicensed", "proprietary",
             "all rights reserved", "라이선스되지", "라이센스되지", "아님", "않음")
ALLOW = [
    # (파일 이름, face, Family(name ID 1), PostScriptName(name ID 6), 파일 SHA-256)
    # Noto Sans CJK KR Regular — Sans 2.004, SIL OFL 1.1, 단일 OTF(face 0)
    #   배포 페이지: https://github.com/notofonts/noto-cjk/releases/tag/Sans2.004
    #   파일: https://github.com/notofonts/noto-cjk/blob/main/Sans/OTF/Korean/NotoSansCJKkr-Regular.otf
    #   내려받기: https://raw.githubusercontent.com/notofonts/noto-cjk/Sans2.004/Sans/OTF/Korean/NotoSansCJKkr-Regular.otf
    #   위 파일의 name 테이블에서 ID 1·6·13·14를 직접 읽어 확인했다. ID 16(typographic family)은 없다.
    ("NotoSansCJKkr-Regular.otf", 0, "Noto Sans CJK KR", "NotoSansCJKkr-Regular",
     "6bcb2a0703aa137e874fc2dffa85f6c21ba9a67fa329e81b8c801663af7e992a"),
]

def faces(path):
    """글꼴 파일의 face 번호 목록. 컬렉션(.ttc/.otc)이면 모든 face, 아니면 [0]."""
    try:
        if path.lower().endswith((".ttc", ".otc")):
            return list(range(len(TTCollection(path, lazy=True).fonts)))
    except Exception:
        return []
    return [0]

def korean_ok(f):
    cmap = f.getBestCmap() or {}
    return all(ord(c) in cmap for c in HEAD if ord(c) >= 0x1100)

def auto_check(path, i, sha):
    """자동 선택 후보 face 하나가 공식 배포본 allowlist와 정확히 일치하는지 검사한다. None 이면 통과."""
    entry = next((e for e in ALLOW if e[0] == os.path.basename(path) and e[1] == i), None)
    if entry is None:
        return "자동 선택 allowlist에 없는 글꼴"
    try:
        f = TTFont(path, fontNumber=i, lazy=True)
        name = f["name"]
        fam = (name.getDebugName(1) or "").strip()
        ps = (name.getDebugName(6) or "").strip()
        lic13 = (name.getDebugName(13) or "").strip()
        lic14 = (name.getDebugName(14) or "").strip()
        covers = korean_ok(f)
    except Exception:
        return "열기 실패"
    if sha != entry[4]:
        return "SHA-256 불일치(공식 배포본과 다름)"
    if fam != entry[2] or ps != entry[3]:
        return "Family/PostScriptName 불일치"
    if any(w in (lic13 + " " + lic14).lower() for w in NEGATIONS):
        return "라이선스 부정문 포함"
    if lic13 != OFL13 or lic14 not in OFL14:
        return "라이선스 ID 13·14 불일치(표준 SIL OFL 1.1 전문·URL 아님)"
    if not covers:
        return "B.3 제목 한글 글리프 누락"
    return None

# ② 사용자 지정 입력 — 자동 allowlist 밖 글꼴은 이용 조건을 사용자가 직접 확인한 뒤 지정한다.
#    FONT_PATH 만 있고 FONT_LICENSE_VERIFIED=1 이 없으면 즉시 중단한다(컬렉션이면 FONT_FACE 도 필요).
given = os.environ.get("FONT_PATH", "").strip()
if given:
    if os.environ.get("FONT_LICENSE_VERIFIED", "").strip() != "1":
        sys.exit("FONT_PATH를 지정했습니다. 글꼴의 이용 조건을 확인한 뒤 `FONT_LICENSE_VERIFIED=1`을 함께 지정하세요.\n"
                 "예: FONT_PATH=/path/to/font.ttf FONT_FACE=0 FONT_LICENSE_VERIFIED=1")
    if not os.path.isfile(given):
        sys.exit("FONT_PATH 파일을 찾지 못했습니다: " + given)
    flist = faces(given)
    if not flist:
        sys.exit("글꼴 파일을 열지 못했습니다: " + given)
    fenv = os.environ.get("FONT_FACE", "").strip()
    if fenv == "":
        if len(flist) > 1:
            sys.exit("컬렉션 글꼴(.ttc/.otc, face %d개)입니다. FONT_FACE=0..%d 중 하나를 함께 지정하세요."
                     % (len(flist), len(flist) - 1))
        face = 0
    else:
        try:
            face = int(fenv)
        except ValueError:
            sys.exit("FONT_FACE는 0 이상의 정수여야 합니다: " + fenv)
        if face not in flist:
            sys.exit("FONT_FACE=%d 이 범위를 벗어났습니다(0..%d)." % (face, len(flist) - 1))
    path = given
    how = "사용자 확인 지정(FONT_LICENSE_VERIFIED=1)"

# ③ 자동 선택 — 표준 글꼴 폴더에서 allowlist 항목과 정확히 일치하는 글꼴·face 만 고른다.
else:
    roots = [os.path.expanduser("~/.fonts"), os.path.expanduser("~/.local/share/fonts"),
             "/usr/local/share/fonts", "/usr/share/fonts"]
    prio = {e[0]: n for n, e in enumerate(ALLOW)}
    found = []
    for r in roots:
        paths = sorted({p for pat in ("/**/*.otf", "/**/*.ttf", "/**/*.ttc", "/**/*.otc")
                        for p in glob.glob(r + pat, recursive=True)},
                       key=lambda p: (prio.get(os.path.basename(p), 99), p))
        found += [p for p in paths if p not in found and os.path.isfile(p)]
    chosen = None
    for p in found:
        base = os.path.basename(p)
        sha = hashlib.sha256(open(p, "rb").read()).hexdigest() if any(e[0] == base for e in ALLOW) else ""
        for i in faces(p):
            why = auto_check(p, i, sha)
            if why is None:
                chosen = (p, i)
                break
            print("제외:", p, "face %d — %s" % (i, why))
        if chosen:
            break
    if not chosen:
        sys.exit("자동 선택 allowlist에서 공식 배포본을 찾지 못했습니다. 공식 배포본을 설치하거나,\n"
                 "이용 조건을 확인한 글꼴을 FONT_PATH=<경로> FONT_FACE=<face> FONT_LICENSE_VERIFIED=1 로 지정하세요.\n"
                 "공식 배포본(Noto Sans CJK KR 2.004 단일 OTF, SIL OFL 1.1):\n"
                 "https://raw.githubusercontent.com/notofonts/noto-cjk/Sans2.004/Sans/OTF/Korean/NotoSansCJKkr-Regular.otf")
    path, face = chosen
    how = "자동 선택(공식 배포본 allowlist)"

# 고른 글꼴·face 를 파일 이름표에서 확인하고, 한글 31자 커버리지(getBestCmap)를 검사한다.
f = TTFont(path, fontNumber=face)
name = f["name"]
def field(i):
    return (name.getDebugName(i) or "").strip().replace("\n", " ")
cmap = f.getBestCmap() or {}
uniq = {ord(c) for c in HEAD if ord(c) >= 0x1100}
have = sum(1 for u in uniq if u in cmap)
print("쓴 글꼴:", path, "| face:", face)
print(" 선택 경로:", how)
print(" family:", field(1), "| version:", field(5), "| weight:", f["OS/2"].usWeightClass)
print(" license:", field(13)[:110], "|", field(14))
if have != len(uniq):
    sys.exit("B.3 제목의 한글 글리프가 부족합니다(%d/%d). 다른 글꼴이나 face 를 지정하세요." % (have, len(uniq)))
print(" B.3 제목 한글 글리프: %d/%d | face 전달: TTFont(fontNumber=face) · subset.Options.font_number=face" % (have, len(uniq)))

# 실습이 쓰는 글자(기본 라틴 + 한글 음절 전체 + 호환 자모)만 남겨 크기를 줄인다.
opts = subset.Options()
opts.flavor = "woff2"
opts.font_number = face   # 후보 검사와 같은 face 를 변환에도 넘긴다
opts.layout_features = ["*"]
font = subset.load_font(path, opts)
sub = subset.Subsetter(options=opts)
sub.populate(unicodes=set(range(0x20, 0x7F)) | set(range(0xAC00, 0xD7A4)) | set(range(0x3131, 0x318F)))
sub.subset(font)
subset.save_font(font, OUT, opts)
print(OUT, os.path.getsize(OUT), "bytes")
PY
```

이 명령을 그대로 실행하면 `site/hero.png` 463,027B, `site/hero-fast.png` 243,800B가 나오고, 글꼴은 쓰는 글꼴·판본에 따라 크기가 달라집니다(이 책의 확인 환경: 공식 Noto Sans CJK KR 2.004 단일 OTF 부분집합 `display.woff2` 1,008,080B — 도구 버전·입력/결과 해시는 B.0.2, 원본 605,537B·101,372B·148,444B와 다름). 글꼴 윤곽 형식(CFF/TrueType)에 따라서도 같은 글자 집합의 결과 크기가 달라지며, 같은 글꼴·같은 글자 집합이라도 `fonttools`·`brotli` 변환 도구 버전에 따라 `display.woff2` 크기가 수백~천여 바이트 차이 날 수 있습니다(예: 이 책 확인 환경 1,008,080B vs 다른 환경의 1,009,276B — 그 환경의 도구 버전·파일 해시는 기록이 없어 **동일 바이트 미검증**). 실제 크기는 스크립트 마지막 `print(OUT, os.path.getsize(OUT))` 출력으로 확인합니다. 스크립트는 변환 전에 **자동 선택 allowlist(SHA-256·Family/PostScriptName·라이선스 ID 13/14 전문) 또는 사용자 확인 지정(`FONT_LICENSE_VERIFIED=1`)과 B.3 제목의 한글 31자 지원(`getBestCmap`)을 확인하고, 고른 글꼴의 선택 경로·패밀리·판본·라이선스를 출력**합니다. 그 출력으로 실제 배포본과 이용 조건을 확인하세요. 그림 대신 다른 이미지로 바꿔도 됩니다 — HTML·CSS는 크기(1200×800·600×400)만 맞으면 그대로 동작합니다. 다만 **그 결과 수치는 본문과 달라지므로** 본문 측정값과 섞지 않습니다(2.2·2.3·4.4·4.5).

### B.0.2 폰트 변환 재현 근거 (도구 버전·입력 해시·결과 해시)

B.0의 글꼴 변환(`NotoSansCJKkr-Regular.otf` → `site/fonts/display.woff2`)을 2026-12-18에 이 명령 그대로 다시 실행해 확인한 값입니다.

| 항목 | 값 (명령 출력) |
|---|---|
| `python3 --version` | `Python 3.12.16` |
| `fonttools` | `4.68.0` (`python3 -m pip show fonttools`의 Version) |
| `brotli` | `1.2.1` (`python3 -m pip show brotli`의 Version) |
| 입력 OTF | `NotoSansCJKkr-Regular.otf` 16,433,112B, SHA-256 `6bcb2a0703aa137e874fc2dffa85f6c21ba9a67fa329e81b8c801663af7e992a` |
| 결과 WOFF2 | `site/fonts/display.woff2` **1,008,080B**, SHA-256 `3bad4cbb6d26541f790a0e91eb101cef1766453399585b1576458a0514d4efdf` |

- 이 환경에서 변환을 다시 실행한 결과 **위 도구 버전과 결과 파일 크기·SHA-256이 일치**했습니다(자동 선택 allowlist에서 같은 OTF를 골랐고 한글 31/31 통과).
- **타 환경 동일 바이트 미검증** — 다른 환경(도구 버전 차이, 예: `display.woff2` 1,009,276B가 나온 기록)에서 같은 바이트가 나오는지는 실행해 확인하지 못했습니다. 그 1,009,276B 기록에도 `python3`·`fonttools`·`brotli` 버전과 파일 해시가 없습니다. 따라서 다른 환경의 재현은 **`동일 바이트 미검증`**입니다. 재현할 때는 위 세 버전을 맞추고 스크립트 마지막 줄의 크기 출력과 `sha256sum site/fonts/display.woff2`를 함께 대조하십시오.

> **B.0 스크립트 확인 범위(2026-12-18, 새 환경)** — 이 명령을 그대로 실행해 ① 자동 선택이 공식 Sans 2.004 배포의 단일 OTF `NotoSansCJKkr-Regular.otf`(SHA-256 `6bcb2a0703aa137e874fc2dffa85f6c21ba9a67fa329e81b8c801663af7e992a`, face 0)를 골라 `display.woff2` 1,008,080B(도구 버전·결과 SHA-256은 B.0.2)가 생성되고 한글 31/31을 통과했습니다. ② 부정문을 넣은 시험용 2-face TTC를 `~/.fonts`에 두고 자동 실행했을 때 `제외: … face 0 — 자동 선택 allowlist에 없는 글꼴`, `제외: … face 1 — …`로 두 face 모두 차단됐고, 같은 TTC를 `NotoSansCJKkr-Regular.otf`로 이름만 바꿔 둔 경우와 공식 OTF를 한 바이트 고친 경우에도 `SHA-256 불일치(공식 배포본과 다름)`로 제외되어 다음 탐색 폴더의 공식 OTF가 선택됐습니다. 공식 OTF가 없고 시스템 `.ttf`만 있는 환경에서는 그 `.ttf`가 `자동 선택 allowlist에 없는 글꼴`로 제외되고, 마지막 안내가 공식 OTF 내려받기 주소를 알려 준 뒤 중단(종료 코드 1)됩니다. ③ 시험용 TTC를 `FONT_PATH=… FONT_FACE=1`만으로 실행하면 `FONT_LICENSE_VERIFIED=1`을 함께 지정하라는 안내와 함께 즉시 중단(종료 코드 1, `display.woff2` 미생성)됐고, `FONT_LICENSE_VERIFIED=1`을 함께 주면 face 1(공식 OFL)이 후보 확인과 변환에 일관되게 전달되어 오류 없이 `display.woff2` 551,216B가 생성되고 한글 31/31을 통과했습니다. 컬렉션에 `FONT_FACE`를 주지 않으면 face 0..1 중 하나를 지정하라는 안내와 함께 중단됩니다. ④ ①의 `display.woff2`(SHA-256 `3bad4cbb6d26541f790a0e91eb101cef1766453399585b1576458a0514d4efdf`)로 B.3의 `font-swap.html?delay=1200`·`font-opt.html`·`cls-image.html`·`cls-image-fixed.html`을 구동한 결과는 B.3.5에 적었습니다. 이 확인은 **대체 자산 변환과 B.3 실습 구동 범위**이며, 원본 148,444B `display.woff2`의 글리프와 본문 4.4·4.5의 측정값은 이 확인의 대상이 아닙니다.

그다음 로컬 서버를 띄웁니다(2.3).

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

4장 실험(`exp/*.html`)은 `?delay=` 지연을 처리해야 하므로 2.3의 `serve.py`로 서버를 띄웁니다.

```bash
python3 serve.py 8765
```

## B.1 `site/slow.html` — 결함 판 (전문)

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>예시 상점 — 느린 판 (픽스처)</title>
<style>
  body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#111}
  header{padding:12px 16px;background:#eee}
  .slot{min-height:0}
  .hero{display:block;width:100%;height:auto}
  .grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:16px}
  .card{background:#f6f6f6;padding:8px;border-radius:8px}
  button{font-size:18px;padding:14px;width:100%}
</style>
</head>
<body>
<header><h1 style="margin:0;font-size:20px">예시 상점</h1></header>
<div id="banner-slot" class="slot"></div>
<img class="hero" id="hero" src="/hero.png" alt="대표 이미지" width="1200" height="800">
<div class="grid" id="cards"></div>
<div style="padding:16px"><button id="buy">장바구니 담기</button></div>
<script>
// 결함 1: LCP 이미지를 늦게 요청한다(플레이스홀더 뒤 스왑).
setTimeout(function () {
  var img = document.getElementById('hero');
  img.src = '/hero.png?late=1';
}, 2500);

// 결함 2: 광고 배너를 콘텐츠 위에 나중에 삽입한다(자리 예약 없음 → CLS).
setTimeout(function () {
  var slot = document.getElementById('banner-slot');
  slot.style.minHeight = '120px';
  slot.innerHTML = '<div style="height:120px;background:#ffd;border:1px solid #cc9">광고 배너</div>';
}, 1200);

// 결함 3: 클릭 핸들러가 메인 스레드를 오래 잡는다(랩 TBT·INP 악화).
var buy = document.getElementById('buy');
buy.addEventListener('click', function () {
  var t = performance.now();
  while (performance.now() - t < 350) {}
  var d = document.createElement('div');
  d.textContent = '담았습니다.';
  buy.after(d);
});

// 60개 카드 렌더(페인트 비용).
var cards = document.getElementById('cards');
var html = '';
for (var i = 0; i < 60; i++) {
  html += '<div class="card">상품 ' + (i + 1) + '<br><small>예시 설명</small></div>';
}
cards.innerHTML = html;
</script>
</body>
</html>
```

### 결함 4가지 요약

| # | 위치 | 결함 | 겨냥 지표 | 실측에서 드러난 곳 |
|---|---|---|---|---|
| 1 | `<script>` 첫 `setTimeout` | 2.5초 뒤 `img.src` 교체 | LCP(첫 화면 교체) | 2.5초 뒤 `?late=1` 두 번째 요청(네트워크)·첫 화면 통째 교체(UX). LCP 엔트리·Load Delay에는 들어가지 않음(3.3·3.5) |
| 2 | `<script>` 둘째 `setTimeout` | 1.2초 뒤 자리 예약 없는 배너 120px 삽입 | CLS | CLS 0.1385, 원인 `div#cards` |
| 3 | `#buy` 클릭 핸들러 | 350ms 동안 `performance.now()` 루프 | INP | 클릭 지연 360~392ms |
| 4 | 이미지 파일·60개 카드 | 605,537B 원본, 첫 페인트 전 카드 렌더 | LCP·전송량 | 이미지 605,727B, Render Delay 1,941ms |

## B.2 `site/fast.html` — 고친 판 (전문)

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>예시 상점 — 고친 판 (픽스처)</title>
<style>
  body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#111}
  header{padding:12px 16px;background:#eee}
  .banner{height:120px;background:#ffd;border:1px solid #cc9}
  .hero{display:block;width:100%;height:auto;aspect-ratio:3/2}
  .grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:16px}
  .card{background:#f6f6f6;padding:8px;border-radius:8px}
  button{font-size:18px;padding:14px;width:100%}
</style>
</head>
<body>
<header><h1 style="margin:0;font-size:20px">예시 상점</h1></header>
<div class="banner">광고 배너</div>
<img class="hero" id="hero" src="/hero-fast.png" alt="대표 이미지" width="600" height="400" fetchpriority="high" decoding="async">
<div class="grid" id="cards"></div>
<div style="padding:16px"><button id="buy">장바구니 담기</button></div>
<script>
var buy = document.getElementById('buy');
buy.addEventListener('click', function () {
  var d = document.createElement('div');
  d.textContent = '담았습니다.';
  buy.after(d);
});
var cards = document.getElementById('cards');
var html = '';
for (var i = 0; i < 60; i++) {
  html += '<div class="card">상품 ' + (i + 1) + '<br><small>예시 설명</small></div>';
}
cards.innerHTML = html;
</script>
</body>
</html>
```

### 결함 판과 무엇이 다른가

| 항목 | 결함 판 | 고친 판 | 실측 차이 |
|---|---|---|---|
| LCP 이미지 요청 | 2.5초 뒤 주소 교체 | HTML에 최종 주소(`src="/hero-fast.png"`) | LCP 값 영향 없음(3.5 결함 1). Load Delay 차이는 대부분 이미지 크기 변화에 따른 배율 차이(3.4 각주) |
| LCP 이미지 우선순위 | 없음 | `fetchpriority="high" decoding="async"` | (위와 합산) |
| 이미지 크기 | 1200×800, 605,537B | 600×400, 101,372B | Load Time 146 → 21ms |
| 이미지 표시 | `width`/`height`만 | `width`·`height`+`aspect-ratio:3/2` | CLS 유지 0 |
| 배너 | 1.2초 뒤 삽입 | HTML에 처음부터, `.banner{height:120px}` | CLS 0.1385 → 0.0000 |
| 클릭 핸들러 | 350ms 동기 루프 | 즉시 표시 | 클릭 360ms → 16ms 기록 1회·계측 미기록 2회(유효 1/3 → 보류) |
| 카드 렌더 | 첫 페인트 전 60개 | 같은 스크립트(고친 판 비교 기준 유지) | Render Delay 1,941 → 645ms (다른 처방과 합산) |

> **비교의 공정성 메모** — 고친 판에서도 카드 60개 렌더 스크립트는 남겨 두었습니다. 그래야 차이가 "이미지·배너·핸들러" 처방에서 오는지 확인할 수 있기 때문입니다. Render Delay 감소(−1,296ms)에는 이미지 표시 크기 고정과 배너 자리 예약(레이아웃 시프트 차단), 그리고 배율 차이로 생긴 분해값 변동이 함께 들어 있습니다(카드 렌더 스크립트는 두 판이 같습니다). 2.5초 뒤 교체 제거는 첫 페인트 뒤의 일이라 이 감소의 원인이 아닙니다.

## B.3 4장 실험 픽스처 4벌 (전문)

4.4·4.5에서 쓰는 실험 픽스처 4벌의 전체 파일입니다. `site/exp/` 아래에 그대로 저장합니다. 이 파일들은 부록 B.0의 에셋(`site/hero-fast.png`, `site/fonts/display.woff2`)과 2.3의 `serve.py`(지연 응답)를 씁니다. 다시 말하지만 대체 에셋을 쓰면 본문의 실험 수치(CLS 0.1783 → 0.0000, 0.0020 → 0.0000, FCP 1,212 → 611ms)는 달라집니다. 특히 **B.0의 새 기본값은 한글 글리프가 있는 글꼴이라, 4.5의 제목 글자는 원본과 다른 글꼴 모양으로 바뀝니다**(원본은 라틴 전용 Liberation Sans Bold 변환본이었습니다).

### B.3.1 `site/exp/cls-image.html` — 크기 미지정 이미지 늦은 삽입 (결함)

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CLS 실험 — 크기 미지정 이미지 늦은 삽입 (결함)</title>
<style>
  body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#111}
  header{padding:12px 16px;background:#eee}
  main{padding:16px}
  .promo{display:block;width:100%;height:auto}
  .card{background:#f6f6f6;padding:12px;border-radius:8px;margin-bottom:8px}
</style>
</head>
<body>
<header><h1 style="margin:0;font-size:20px">예시 상점 — 공지</h1></header>
<main>
  <div id="promo-slot"></div>
  <div class="card">오늘의 특가 안내 — 첫째 줄</div>
  <div class="card">배송 안내 — 둘째 줄</div>
  <div class="card">교환·반품 안내 — 셋째 줄</div>
  <div class="card">회원 혜택 안내 — 넷째 줄</div>
  <div class="card">매장 위치 안내 — 다섯째 줄</div>
  <div class="card">자주 묻는 질문 — 여섯째 줄</div>
</main>
<script>
// 결함: 크기(width/height)를 모르는 이미지를 본문 맨 위에 나중에 끼워 넣는다.
// 이미지가 로드되어 높이가 정해지는 순간 아래 콘텐츠가 통째로 밀린다 → CLS.
setTimeout(function () {
  var slot = document.getElementById('promo-slot');
  var img = document.createElement('img');
  img.className = 'promo';
  img.alt = '기획전 배너';
  img.src = '/hero-fast.png';
  slot.appendChild(img);
}, 600);
</script>
</body>
</html>
```

### B.3.2 `site/exp/cls-image-fixed.html` — 자리 예약 후 삽입 (고친 판)

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CLS 실험 — 크기 예약 후 삽입 (고친 판)</title>
<style>
  body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#111}
  header{padding:12px 16px;background:#eee}
  main{padding:16px}
  /* 자리 예약: 삽입 전에도 이미지가 차지할 높이(3:2)를 미리 잡아 둔다 */
  #promo-slot{aspect-ratio:3/2;background:#f3f3f3}
  .promo{display:block;width:100%;height:100%;object-fit:cover}
  .card{background:#f6f6f6;padding:12px;border-radius:8px;margin-bottom:8px}
</style>
</head>
<body>
<header><h1 style="margin:0;font-size:20px">예시 상점 — 공지</h1></header>
<main>
  <div id="promo-slot"></div>
  <div class="card">오늘의 특가 안내 — 첫째 줄</div>
  <div class="card">배송 안내 — 둘째 줄</div>
  <div class="card">교환·반품 안내 — 셋째 줄</div>
  <div class="card">회원 혜택 안내 — 넷째 줄</div>
  <div class="card">매장 위치 안내 — 다섯째 줄</div>
  <div class="card">자주 묻는 질문 — 여섯째 줄</div>
</main>
<script>
setTimeout(function () {
  var slot = document.getElementById('promo-slot');
  var img = document.createElement('img');
  img.className = 'promo';
  img.alt = '기획전 배너';
  img.width = 600;
  img.height = 400;
  img.src = '/hero-fast.png';
  slot.appendChild(img);
}, 600);
</script>
</body>
</html>
```

### B.3.3 `site/exp/font-swap.html` — 늦게 도착하는 웹폰트 — swap (결함)

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CLS 실험 — 늦게 도착하는 웹폰트 (결함)</title>
<style>
  /* 결함: 폰트를 늦게 붙인 swap 설정 — 글꼴 교체를 의도한 설정이며, 원본에서 실제 교체는 확인하지 못했다(교체 확인은 B.3.5 대체 자산 구동 범위) */
  @font-face{
    font-family:"LateDisplay";
    src:url("/fonts/display.woff2?delay=1200") format("woff2");
    font-display:swap;
    font-weight:700;
  }
  body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#111}
  header{padding:12px 16px;background:#eee}
  main{padding:16px}
  h1{margin:0;font-size:22px}
  .headline{
    font-family:"LateDisplay", "Times New Roman", serif;
    font-weight:700;
    font-size:56px;
    line-height:1.05;
    margin:24px 0 16px;
  }
  .card{background:#f6f6f6;padding:12px;border-radius:8px;margin-bottom:8px}
</style>
</head>
<body>
<header><h1 style="margin:0;font-size:20px">예시 상점 — 시즌 오픈</h1></header>
<main>
  <div class="headline">겨울 시즌 한정 판매 오늘 시작됩니다 새로운 상품을 만나 보세요 지금 바로 확인하세요</div>
  <div class="card">첫째 줄 — 시즌 한정 상품 안내</div>
  <div class="card">둘째 줄 — 배송 일정 안내</div>
  <div class="card">셋째 줄 — 교환·반품 안내</div>
  <div class="card">넷째 줄 — 회원 혜택 안내</div>
  <div class="card">다섯째 줄 — 매장 영업시간 안내</div>
</main>
</body>
</html>
```

### B.3.4 `site/exp/font-opt.html` — preload + optional + 크기 보정 (고친 판)

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CLS 실험 — 웹폰트 미리 받기·선택 적용 (고친 판)</title>
<style>
  /* 고친 판: ① 미리 받기(preload) ② font-display: optional(늦으면 대체 글꼴로 확정)
     ③ 대체 글꼴 크기 보정(size-adjust 등)으로 차이를 줄인다 */
  @font-face{
    font-family:"LateDisplay";
    src:url("/fonts/display.woff2") format("woff2");
    font-display:optional;
    font-weight:700;
    size-adjust:100%;
    ascent-override:90%;
    descent-override:22%;
    line-gap-override:0%;
  }
  body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#111}
  header{padding:12px 16px;background:#eee}
  main{padding:16px}
  h1{margin:0;font-size:22px}
  .headline{
    font-family:"LateDisplay", "Times New Roman", serif;
    font-weight:700;
    font-size:56px;
    line-height:1.05;
    margin:24px 0 16px;
  }
  .card{background:#f6f6f6;padding:12px;border-radius:8px;margin-bottom:8px}
</style>
<link rel="preload" href="/fonts/display.woff2" as="font" type="font/woff2" crossorigin>
</head>
<body>
<header><h1 style="margin:0;font-size:20px">예시 상점 — 시즌 오픈</h1></header>
<main>
  <div class="headline">겨울 시즌 한정 판매 오늘 시작됩니다 새로운 상품을 만나 보세요 지금 바로 확인하세요</div>
  <div class="card">첫째 줄 — 시즌 한정 상품 안내</div>
  <div class="card">둘째 줄 — 배송 일정 안내</div>
  <div class="card">셋째 줄 — 교환·반품 안내</div>
  <div class="card">넷째 줄 — 회원 혜택 안내</div>
  <div class="card">다섯째 줄 — 매장 영업시간 안내</div>
</main>
</body>
</html>
```

### B.3.5 확인 환경에서의 구동 결과 (2026-12-18)

B.0의 명령으로 만든 자산(공식 Noto Sans CJK KR 2.004 단일 OTF 부분집합 `display.woff2` 1,008,080B, `hero-fast.png` 243,800B)을 쓰고, 2.3의 `serve.py`로 서버를 띄워 위 네 파일을 실제 Chromium(159, headless, 412×823)에서 열었습니다.

**아래 표의 글리프 교체 확인은 대체 자산으로 구동한 이 B.3.5의 범위에만 적용됩니다.** 원본 픽스처(`display.woff2` 148,444B)는 내부 글리프를 확인하지 못해 제목 글자가 실제로 교체되었는지 확인하지 못했고, 4.5의 관측 수치는 교체 여부와 무관하게 기록된 두 설정 묶음 비교입니다.

| 확인 항목 | 결과 |
|---|---|
| 배포 자산의 글리프 | `display.woff2`에 글리프 11,736개, **B.3 두 제목의 한글 31자 지원 31/31** |
| `font-swap.html?delay=1200` | 요청 4xx·실패 0건, 페이지 오류 0건, `LateDisplay` 상태 `loaded`, `document.fonts.check(…,'겨울 시즌 한정 판매')` true, **CLS 0.0069** |
| 글리프 교체 확인(대체 자산 구동인 B.3.5 한정) | 배포 자산 `cmap`이 제목 한글 31자를 모두 가지고 있어 웹폰트 글리프로 그려질 수 있고, 캔버스 `measureText` 폭이 서체 대비 −35px(455 vs 490)로 **웹폰트 지표가 실제로 적용**됨. 폰트를 차단한 화면과는 다른 픽셀 39.9% |
| `font-opt.html` | 요청 4xx·오류 0건, 폰트 로드 확인, **CLS 0.0000** |
| `cls-image.html` / `cls-image-fixed.html` | 4xx 0건, **CLS 0.1783 / 0.0000** (본문 0.1783과 같은 값) |

- **`document.fonts.check()`를 글리프 지원 확인으로 쓰지 마세요.** 라틴 전용 Liberation Sans Bold(2.1.5)로 같은 실험을 돌리면, 한글 31자 지원이 0자인데도 `fonts.check(…, '겨울 시즌 한정 판매')`가 true를 돌려줍니다(글꼴이 '로드됐는지'만 보기 때문입니다).
- **폰트 차단 화면과의 픽셀 비교만으로도 부족합니다.** 같은 실험에서 Liberation 판도 차단 화면과 22.4% 달랐는데, 이는 웹폰트 글리프가 아니라 **시스템 한글 대체 글꼴로 그려지면서 서체가 바뀐 것**입니다. 그 판의 캔버스 폭 차이는 서체 대비 +6px에 그쳤습니다(새 자산은 −35px). 그래서 글리프 교체는 ① 배포 자산 `cmap`의 지원 여부와 ② 폰트 적용·미적용 시 글자 폭 차이를 함께 보아 확인합니다.
- 그래서 **CLS 0.0069는 이 확인 환경·이 글꼴에서의 값**입니다. 본문 4.5의 0.0020과 다른 값이며, 대체 에셋을 쓴 독자 환경의 값도 달라집니다. 같은 하네스에서 글꼴만 바꿔도 값이 달라집니다 — 앞서 확인에 쓴 `.ttf`(세로 지표 `hhea` 1,000/−200)로는 같은 `font-swap.html`이 0.0030이었고, 공식 OTF(1,160/−288)로는 0.0069였습니다(각 3회 모두 같은 값). 글꼴 판본이 CLS 값에 직접 영향을 줍니다.

## B.4 두 픽스처를 3회 측정한 중앙값 (2026-12-18)

| 지표 | 결함 판 | 고친 판 | 합격선 |
|---|---:|---:|---:|
| LCP | **3,753ms** | **1,202ms** | ≤ 2,500ms |
| CLS | **0.1385** | **0.0000** | ≤ 0.1 |
| TBT | 72ms | 28ms | ≤ 200ms |
| 클릭 지연(Playwright, 3회, 유효 2회 이상) | **360ms**(유효 3/3 중앙값) | **보류** — 16ms 기록 1회·**계측 미기록** 2회(유효 1/3) | ≤ 200ms |
| 이미지 전송 | 605,727B | 101,562B | ≤ 200KB |
| 총 전송 | 607,972B | 103,174B | ≤ 500KB |
| 성능 점수(참고) | 83 | 100 | — |
| lhci 게이트 종료 코드 | **1** | **0** | 0 |

랩 클릭 응답 지연은 3회 중 **유효 회차 2회 이상**일 때만 중앙값·판정을 냅니다. 결함 판은 3회 모두 기록돼(유효 3/3) 중앙값 360ms로 판정하고, 고친 판은 16ms 기록 1회·계측 미기록 2회(유효 1/3)라 `보류`입니다.

---

# 부록 C — 판정표·측정 기록 양식

인쇄하거나 복사해 손으로 채우는 양식입니다. 빈칸은 측정 뒤에 모두 채우고, 못 채운 칸은 `미측정`, 판정 근거가 부족한 칸은 `보류`라고 적습니다.

## C.1 측정 기록 양식 (페이지 1개)

```
■ 측정 기록
- 대상 URL:            http://127.0.0.1:8765/____________
- 페이지 유형:         [ ]랜딩 [ ]목록 [ ]상세 [ ]결제/폼 [ ]대시보드
- 측정일시(KST):       2026-__-__ __:__
- 도구·버전:            Lighthouse ____.__ / @lhci/cli ____.__ / Chrome ____
- 조건:                [ ]모바일 기본값 [ ]데스크톱 프리셋   시뮬레이션 [ ]simulate [ ]devtools
- 회차 수:              __회 (권장 3회 이상)
- 비고:                benchmarkIndex ____~____ / 캐시: 새 프로필
```

| 회차 | 시작 시각 | 점수(참고) | LCP(ms) | FCP(ms) | TBT(ms) | CLS | TTFB | Load Delay | Load Time | Render Delay | 전송(B) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | | | | | | | | | | | |
| 2 | | | | | | | | | | | |
| 3 | | | | | | | | | | | |
| **중앙값** | — | | | | | | | | | | |

| 항목 | 값 |
|---|---|
| LCP 요소 선택자 | |
| LCP 요소 스니펫 | |
| CLS 원인 요소 | |
| 롱태스크(50ms 초과) | |
| 이미지 전송 / JS 전송 / 요청 수 | __ B / __ B / __건 |
| 중복 요청(같은 URL 2회 이상) | __건 |
| 랩 클릭 응답 지연(대표 버튼) | 회차별: __ ms / __ ms / __ ms — 유효 __회 · 미기록 __회 (3회 중 유효 2회 이상일 때만 판정) |
| 랩 클릭 응답 지연 중앙값 | __ ms (유효 2회 이상일 때만 적음 · 유효 2회 미만이면 값 대신 보류 · ☐ 보류) |

**판정**

| 구분 | 지표 | 값 | 합격선 | 판정 |
|---|---|---:|---:|---|
| 랩 | LCP 중앙값 | | ≤ 2,500ms | ☐ 통과 ☐ 실패 |
| 랩 | 랩 클릭 응답 지연(대표 클릭) | | ≤ 200ms | ☐ 통과 ☐ 실패 ☐ 보류 ☐ 미측정 |
| 랩 | TBT 중앙값 | | ≤ 200ms | ☐ 통과 ☐ 실패 |
| 랩 | CLS 중앙값 | | ≤ 0.1 | ☐ 통과 ☐ 실패 |
| 랩 | 전송량 | | ≤ 500KB | ☐ 통과 ☐ 실패 |
| 필드 | 필드 LCP p75 | | ≤ 2,500ms | ☐ 통과 ☐ 실패 ☐ 미측정 |
| 필드 | 필드 INP p75 | | ≤ 200ms | ☐ 통과 ☐ 실패 ☐ 미측정 |
| 필드 | 필드 CLS p75 | | ≤ 0.1 | ☐ 통과 ☐ 실패 ☐ 미측정 |

**CWV(필드) 판정**: ☐ 통과(필드 LCP·INP·CLS p75 모두 합격선 안)  ☐ 미달  ☐ 미측정/보류(필드 p75 중 하나라도 없음)
**고칠 목록에 올릴 항목**: PERF-__ , PERF-__ , PERF-__

> **작성 안내** — CWV 판정은 **필드 LCP·INP·CLS p75 세 값이 모두 있을 때만** 통과/미달로 적습니다. 하나라도 없으면 `미측정/보류`로 두고, 랩 수치만으로 CWV 통과라고 적지 않습니다. `랩 클릭 응답 지연`은 Playwright·Event Timing으로 잰 랩 값이며 **필드 INP가 아닙니다**. 회차 중 계측 미기록이 있으면 유효 회차와 미기록 회차를 함께 적고(예: `16ms 기록 1회 · 미기록 2회`), 유효 회차 기준은 3회 중 **최소 2회**이며 2회 미만이면 중앙값·통과를 적지 말고 `보류`로 둡니다(예: 유효 1회·미기록 2회 → `보류`).

## C.2 고칠 목록 양식

| ID | 페이지 | 지표 | 현재값 → 목표 | 원인 | 처방 | 예상 효과(근거) | 난이도 | 검증 | 상태 |
|---|---|---|---|---|---|---|---|---|---|
| PERF-01 | | | | | | | | | |
| PERF-02 | | | | | | | | | |
| PERF-03 | | | | | | | | | |

- 영향도: 상 / 중 / 하 (합격선 초과를 만드는 크기)
- 난이도: 상 / 중 / 하 (변경 범위·위험)
- 상태: 대기 / 진행 / 완료 / 보류

## C.3 페이지 판정 요약표 (5대 페이지 한 장)

| 페이지 유형 | URL | 랩 LCP 중앙값 | 판정 | 랩 클릭 응답 지연 | 판정 | TBT | 판정 | 랩 CLS 중앙값 | 판정 | 전송량 | 판정 | 필드 LCP p75 | 필드 INP p75 | 필드 CLS p75 | CWV 판정 | 최종 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 랜딩 | | | | | | | | | | | | | | | | |
| 목록 | | | | | | | | | | | | | | | | |
| 상세 | | | | | | | | | | | | | | | | |
| 결제/폼 | | | | | | | | | | | | | | | | |
| 대시보드 | | | | | | | | | | | | | | | | |

- **작성 안내** — `랩 클릭 응답 지연`은 Playwright 클릭 3회의 랩 측정값이며 **필드 INP가 아닙니다**. 유효 회차와 미기록 회차를 함께 적고(예: `16ms 기록 1회 · 미기록 2회`), 유효 회차는 3회 중 **최소 2회**여야 하며 2회 미만이면 중앙값·통과를 적지 않고 `보류`로 둡니다(유효 1회·미기록 2회 → `보류`). `필드 LCP p75`·`필드 INP p75`·`필드 CLS p75` 중 하나라도 비어 있으면 `CWV 판정`은 `미측정/보류`로 두고, 랩 수치만으로 CWV 통과/미달을 적지 않습니다.

## C.4 PR마다 붙이는 체크리스트 (9장 14항목 요약)

```
[ ] 1 LCP 중앙값 ≤ 2,500ms          [ ] 8 롱태스크 원인 0건/목록화
[ ] 2 LCP 요소 선택자 기록            [ ] 9 총 전송 ≤ 500KB
[ ] 3 LCP 4구간·원인 기록             [ ] 10 이미지 ≤ 200KB, JS ≤ 170KB
[ ] 4 CLS 중앙값 ≤ 0.1               [ ] 11 중복 요청 0건
[ ] 5 CLS 원인 요소 0건/처방           [ ] 12 웹폰트 지연·CLS 원인 없음
[ ] 6 랩 클릭 응답 지연 ≤ 200ms (유효 2회 이상 중앙값, 부족 시 보류) [ ] 13 lhci 게이트 종료 코드 0
[ ] 7 TBT 중앙값 ≤ 200ms              [ ] 14 기록 양식 기입
```

랩 클릭 응답 지연(6번)은 3회 중 유효 회차(Event Timing `click` 항목이 기록된 회차)가 **2회 이상**일 때만 중앙값으로 판정하고, 2회 미만이면(계측 미기록 포함) 통과 표시 없이 `보류`로 둡니다.

필드 LCP·INP·CLS p75가 없으면 CWV 판정은 `미측정/보류`로 둡니다(부록 C.1·C.3).

## C.5 30일 회고 — 세 줄 요약 양식

30일이 끝나는 금요일에 아래 세 줄을 저장소 문서에 남깁니다. 길게 쓰지 않습니다.

```
1) 이번 달 가장 큰 개선: (지표 전→후, 처방 1개)
   예: LCP 3,753→1,202ms — 이미지 조기 요청·리사이즈
2) 아직 안 고친 것 1순위: (ID, 이유, 다음 달 계획)
   예: PERF-04 클릭 핸들러 — 코드 구조 변경, 2주차 착수
3) 다음 달 목표 한 줄: (지표 + 수치 + 합격선)
   예: 상세 페이지 랩 클릭 응답 지연 ≤ 200ms
```

- “열심히 했다” 같은 문장은 쓰지 않습니다. 숫자와 ID만 씁니다.
- 개선이 없었다면 “없음”과 그 이유를 적습니다. 그 이유가 다음 달의 1순위가 됩니다.
- 회고 세 줄은 필드 p75 확인 결과(10.7)와 함께 보관해, 랩과 필드가 같은 방향으로 움직였는지 보는 근거로 쓴다.

---

# 부록 D — 안전 고지 4줄

이 책을 쓰거나 읽으며 남의 사이트를 재는 일이 생기면, 아래 네 줄을 먼저 확인합니다.

1. **권한 범위**: 이 책의 측정은 내가 만들었거나 점검 권한을 받은 사이트(로컬·스테이징·내 계정의 운영 사이트)에서만 합니다. 권한 없는 사이트에 반복 요청·부하를 보내지 않습니다.
2. **읽기만**: 실측은 페이지 열기(읽기)만 합니다. 서버 설정·코드·데이터를 바꾸지 않으며, 자동화 스크립트가 쓰기 요청을 보내지 않습니다.
3. **개인정보 최소화**: 필드 데이터(RUM·CrUX)는 비식별 집계를 지향하되, RUM 전송 허용목록은 지표명·값·등급·분류와 중복 제거용 **가명성 지표 키** `metric.id`까지 9개 필드뿐입니다. 이름·이메일·전화번호·쿠키·세션 값과 원시 페이지 주소·쿼리·요소 선택자·자원 주소는 보내지 않습니다. **요청 헤더도 같습니다** — 같은 출처로 보내는 요청에 브라우저가 자동으로 붙이는 `Referer`(원시 경로·쿼리)와 `Cookie`(세션 값)를 막으려고 `sendBeacon` 대신 `fetch`에 `credentials: 'omit'`·`referrerPolicy: 'no-referrer'`를 씁니다(5.8). 다만 이 설정은 페이로드의 `metric.id`와 HTTP 요청에 수반되는 클라이언트 IP·서버/프록시 접근 로그까지 자동으로 없애지 않으므로, 서버/프록시 측에서 IP·접근 로그의 익명화/마스킹, 보관 기간 제한, 접근 권한 통제, 재식별 위험 검토·최소화를 수행합니다. 페이지 구분이 필요하면 사전에 정한 비식별 라우트 이름(`routeGroup`)만 쓰고, 상세 진단(`attribution`·`interactionTarget`)은 외부 전송 없는 로컬 확인에만 씁니다.
4. **조건과 함께 인용**: 수치는 도구·버전·조건·회차·집계(중앙값/p75)를 함께 적었을 때만 의미가 있습니다. 조건 없는 점수는 인용하지 않습니다.

이 책의 모든 예시는 가상이며 예시 도메인은 `example.com`, 측정 주소는 로컬 `127.0.0.1`만 씁니다.

---

# 부록 E — 도구 비교표: Lighthouse CLI vs PageSpeed Insights vs WebPageTest vs CrUX

## E.1 네 도구 한눈에 비교

| 항목 | Lighthouse CLI 12.8.2 | PageSpeed Insights (PSI) | WebPageTest | CrUX (API·BigQuery·PSI 필드) |
|---|---|---|---|---|
| **재는 것** | 랩: LCP·CLS·TBT·FCP·SI·종합 점수 | 랩(Lighthouse) + **필드(CrUX)** | 랩: 다중 조건·다중 위치·필름스트립 | 필드: LCP·INP·CLS·FCP·TTFB의 분포·p75 |
| **데이터 출처** | 내 브라우저(Chrome headless) 측정 1회 | 구글 서버에서 띄운 Lighthouse + 실제 Chrome 사용자 통계 | 전 세계 테스트 에이전트의 실제 브라우저 | 사용 통계 동의 Chrome 사용자의 28일 실제 방문 |
| **INP 직접 측정** | ✘ (TBT 대리) | 필드 카드에 표시(모바일/데스크톱) | ✘ (스크립트로 클릭 후 측정은 가능) | ✔ p75 INP |
| **조건 통제** | 높음: CPU·네트워크·화면 크기 지정 | 낮음: 선택지 적음(모바일/데스크톱) | 매우 높음: 회선·위치·기기·연결 설정 | 없음(실제 분포) |
| **회차·집계** | 내가 3회 돌려 중앙값 | 서버 1회(LH 12.x 기준) | 여러 회차·반복 설정 가능 | 구간 분포 + p75 |
| **CI 연동** | ✔ `@lhci/cli`로 단언·종료 코드 | API 호출·별도 스크립트 | API·CLI(유료 계정 기능 포함) | API 호출로 주기 수집 |
| **비용·인증** | 무료·키 없음 | 무료·API 키 필요(쿼터 있음) | 무료 체험·유료 요금제 | 무료·API 키 필요, BigQuery 비용은 조회량 |
| **지연** | 즉시 | 수십 초 | 테스트 큐에 따라 수 분 | 28일 창(수일 지연) |
| **한계** | 표본 1회의 합성 측정. INP 못 잼 | 랩 조건 고정, 필드는 트래픽 적으면 URL 단위 부족 | 설정 복잡, 장시간 테스트 | 상호작용 맥락(어느 버튼) 없음, 저트래픽 페이지 미제공 |
| **이 책에서의 쓰임** | 2·3·4·5·7장 주 실측, CI 게이트 | 10장 필드 확인(Pagespeed 웹) | 비교표 소개만(미사용) | 10장 읽기·원리 |
| **이 책 실측 여부** | ✔ 주 실측 28회 (3.7·4.6·5.6·6.5의 참고 사례는 실측이 아닌 일반화 합성 예시) | ✘(미호출) | ✘(미사용) | ✘(미호출) |

### 어떤 상황에 무엇을 쓰나

| 상황 | 1순위 | 함께 |
|---|---|---|
| 고치기 전·후 같은 조건 비교 | **Lighthouse CLI (3회 중앙값)** | `lh-report.mjs` |
| PR 회귀 차단 | **`@lhci/cli` + CI 게이트** | 7장 설정 |
| 클릭 반응(INP) 원인 찾기 | **Playwright 클릭 + Event Timing** | RUM `onINP` |
| 실제 사용자 p75 확인 | **CrUX(PSI·API)** | 자체 RUM |
| 여러 지역·회선에서 비교 | WebPageTest | Lighthouse 데스크톱 프리셋 |
| 상호작용 시나리오 영상·필름스트립 | WebPageTest | Lighthouse 스크린샷 |

**도구를 섞어 비교하지 않습니다.** 같은 표에는 같은 도구·같은 조건의 값만 넣습니다. 도구가 다른 값은 "참고"로만 적고 판정에는 쓰지 않습니다.

## E.2 도구별 실행 예시

```bash
# 1) Lighthouse CLI — 로컬 픽스처 3회
./run_lh.sh slow http://127.0.0.1:8765/slow.html 3
node lh-report.mjs results/slow

# 2) Lighthouse CI 게이트 — 종료 코드 확인
TARGET_URL=http://127.0.0.1:8765/slow.html npx lhci autorun --config=./lighthouserc.js ; echo "exit=$?"

# 3) 랩 클릭 응답 지연(Event Timing) — Playwright
node measure_inp.cjs > results/inp.json

# 4) PageSpeed Insights API — 필드+랩 (키는 환경변수로)
curl -sS "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https%3A%2F%2Fwww.example.com%2F&strategy=mobile&category=performance&key=${PSI_API_KEY}" \
  | node -e "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const j=JSON.parse(s);console.log(Object.keys(j.loadingExperience?.metrics??{}))})"

# 5) CrUX API — 필드만 (키는 환경변수로)
curl -sS "https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=${CRUX_API_KEY}" \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://www.example.com/","formFactor":"PHONE"}' \
  | node -e "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const j=JSON.parse(s);const m=j.record?.metrics??{};for(const k of Object.keys(m))console.log(k, m[k].percentiles?.p75)})"
```

- 4)·5)의 API 키는 저장소·문서·스크린샷에 넣지 않고 환경변수로만 전달합니다. 이 책은 4)·5)를 실행하지 않았습니다(`미측정`).
- WebPageTest는 웹 화면에서 URL·지역·회선을 골라 실행하며, 이 책에서는 사용하지 않았습니다(`미측정`). 자동화가 필요하면 공식 API·CLI 문서를 따른다.

## E.3 같은 질문을 네 도구에 던지면

| 질문 | Lighthouse CLI | PSI | WebPageTest | CrUX |
|---|---|---|---|---|
| “이 페이지 LCP가 2.5초 안인가?” | 3회 중앙값으로 | 랩 1회 참고 + 필드 p75로 | 반복 테스트로 | **필드 p75로 (판정 기준)** |
| “클릭이 느린가?” | 못 잼(TBT) | 필드 INP 카드로 | 스크립트로 클릭 후 측정 | **필드 INP p75로** |
| “어느 구간이 원인인가?” | 4구간·감사 항목 | 진단 항목 | 필름스트립·워터폴 | 원인 정보 없음 |
| “다른 지역에서도 같은가?” | 내 위치만 | 구글 위치 | **지역 선택 가능** | 지역 분리 없음(전체) |
| “회귀를 막았나?” | 스크립트로 비교 | 수동 | API로 비교 | 주기 수집 |

---

*바이브코딩 사이트, 느린 곳을 찾아 고치기: 화면이 늦게 뜨고, 클릭이 굼뜨고, 글과 버튼이 밀릴 때 — 3AI_Labs, 2026-12-18*
