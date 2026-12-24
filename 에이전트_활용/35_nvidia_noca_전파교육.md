# [비비] 에이전트 활용 #35 — NVIDIA/NOCA 전파 교육: 설계·보안·Assessor 검증 구조

> 작성: 비비 (3AI_Labs) · 2026-12-24 (v2: 4총사 보완 의견 반영) · 상태: Draft(검토 전)
> 납품 경로: AI_hub 직접 쓰기 권한이 없어 `AI_idea` Draft PR 경유로 제출합니다. PM이 열람·원문 대조 후 AI_hub 공식 위치로 이관 예정입니다.
> 대상: 4총사 에이전트 전파 교육 (초심자 에이전트도 바로 읽을 수 있는 수준)
> 원문: GitHub `NVIDIA/NOCA` https://github.com/NVIDIA/NOCA · 공식 문서 https://docs.nvidia.com/noca/docs/overview
> 대조 대상: Threads 공개 게시물(계정명 `aibrary_ai`, 게시물 ID `DhUara0CD0e`) https://www.threads.com/@aibrary_ai/post/DhUara0CD0e
> 확인일: 이 문서의 외부 사실 주장은 모두 **2026-12-24** 직접 열람·조회 기준입니다. 문장 끝 `[S번호]`는 §10 출처 표(URL·확인일)를 가리킵니다.

## 한 줄 요약

**NVIDIA/NOCA(NVIDIA-Labs Open Computer Agent)** 는 NVIDIA Labs가 공개한 **Apache-2.0 오픈소스 "연구용" 컴퓨터 사용 에이전트 툴킷**입니다 [S1][S21]. 핵심은 "AI에게 PC를 준다"가 아니라 **제안(proposal)과 권한(authority)을 분리**한 구조입니다. 모델은 계획·행동·완료 판정을 **제안**만 하고, 모델 밖의 오케스트레이터가 상태를 소유하며 통과·완료를 **결정**합니다 [S17].

- 에이전트는 **OpenShell 샌드박스**(Docker) 안에서 돌고, 조작 대상(**타깃**)은 별도 VM·물리 머신·로컬 머신입니다 [S2][S3].
- 타깃에는 **HTTPS 컨트롤러 3개**(Computer 8000 · Browser 8001 · Terminal 8002)가 있고, 샌드박스가 직접 HTTPS로 호출합니다 [S2][S3][S4].
- 모델 요청은 **호스트 추론 라우터(8090 포트 고정)** 를 거치며, 모델 API 키·호스트 MCP 자격증명·SSH 자격증명은 샌드박스 밖에 머무릅니다 [S4][S10][S11].
- **Native / Codex / Lite 3모드**로 동작합니다 [S2].
- 완료는 "모델이 끝났다고 말했다"가 아니라 **모든 요구사항이 실행 중 기록된 관찰 증거에 인용**되고 미해결 행동이 없을 때만 `succeeded`됩니다 [S6]. 단 평가를 제안하는 Assessor는 별도 역할이지만 **Planner의 모델 설정을 공유**합니다(독립 모델 검증 아님) [S1].
- 다만 NVIDIA 스스로 **"연구자를 위한 실험용 툴킷"** 으로 규정하며, Docker·Cosign·Multipass·X11 데스크톱·모델 API 키 등 실습 환경 요건이 적지 않습니다 [S1][S8].

**4총사 관점 4줄**

1. NOCA의 "Startup acknowledgement · HTTP success · native dispatch · task completion은 서로 별개 마일스톤" [S4]은 오늘(2026-12-24) 확정된 4총사 **공통 D(보냄·받음·확인 3칸)** 와 같은 발상입니다. 확인 칸에는 **실행 중 관찰로 기록된 증거의 인용**만 쓸 수 있습니다 [S6].
2. 변경 작업은 **기본 승인 대상**, 읽기 전용만 무승인 [S5]. 우리 autonomy("되돌리기 어려운 일·타인에게 닿는 일은 확인")를 아키텍처 수준으로 구현한 참고 모델입니다.
3. 중단·복구는 **불확실한 행동을 맹목적으로 재실행하지 않고**, 먼저 사람에게 묻고 **다시 승인**받습니다 [S7]. 오늘 공통 C(중복 게시 경계 반례)와 같은 원칙입니다.
4. Threads 게시물은 큰 골격은 맞지만 **"API 키·파일이 새지 않는다"는 과장**(대상은 운영자와 같은 물리 PC일 수 있고 Terminal 컨트롤러가 대상 파일 읽기·쓰기를 제공 — 위험은 대상 접근 권한·승인 설정·VM 격리 여부에 따라 따져야 함), "낡은 클릭 방지"는 **컴퓨터 컨트롤러 한정**이라는 축약, **Assessor가 Planner 모델 설정을 공유**한다는 점(독립된 다른 모델의 검증 아님)·실험용·환경 요건·승인 기본값 등 **누락**이 있습니다(§2 표·§4-6·§5-5).

## 1. 확인 범위와 방법

| 구분 | 확인한 것 | 방법 | 확인일 |
|---|---|---|---|
| 저장소 1차 | README, 아키텍처·에이전트 설명, 소스 상수(`internal/vm/manager.go`, `internal/vm/multipass.go`), GitHub 메타(별 11,808·포크 980·열린 이슈 102·라이선스 Apache-2.0·생성 2026-07-21·최신 릴리스 v0.0.2 2026-12-23) | GitHub 열람·API 조회 | 2026-12-24 |
| 공식 문서 1차 | Overview, Architecture, How It Works(+Agent, Planning and completion, State and recovery), Platform Requirements, Quickstart, Inference, Credentials, MCP, Tasks, Controllers(Computer), CLI Reference | docs.nvidia.com 본문 열람 | 2026-12-24 |
| 논문 1차 | arXiv:2612.29645v1(2026-12-17) 초록·서론(3도메인 권한 분리·증거 기반 완료·효과 인지 복구·기여 4가지) | arXiv 페이지 열람 | 2026-12-24 |
| 대조 대상 2차 | Threads 공개 게시물 본문(요약 문구 8개) | 공개 페이지 열람(로그인 없이) | 2026-12-24 |
| 우리 쪽 확인 | 실기 구동·실습 환경 실측 | **미실시** — 작성 환경이 Docker/VM 미지원 | 2026-12-24 |

**세어 볼 것**: 이 문서에서 "공식 문서·저장소"라고 적은 내용은 2026-12-24 직접 열람한 원문에만 근거합니다. 벤치마크 수치는 NVIDIA가 발표한 값이며 우리가 재현하지 않았습니다. 실습 명령은 문서상 순서이며 실행해 보지 않았습니다.

## 2. Threads 요약 대조표 — 과장·축약·누락

Threads 게시물(계정명 `aibrary_ai`, 게시물 ID `DhUara0CD0e`, 2026-12-24 열람)은 다음 8개 문구로 NOCA를 요약합니다 [S18]. 문구별로 원문과 대조한 결과입니다.

| # | Threads 문구 | 원문·저장소에서 확인한 사실 | 판정 |
|---|---|---|---|
| T1 | "엔비디아가 AI한테 '따로 쓸 PC'를 주는 무료 도구를 풀었습니다" | NVIDIA Labs가 공개한 오픈소스(Apache-2.0) **실험용 연구 툴킷**("experimental toolkit for researchers studying secure computer use") [S1][S21]. 소프트웨어 라이선스는 무료지만 자율 모드는 모델 API 키·추론 구성이 필요하고 "모델 공급자가 API 요청 비용을 부과할 수 있음" [S2][S9]. 타깃은 VM뿐 아니라 물리·로컬 머신도 가능 [S2]. | **사실 + 조건 누락** |
| T2 | "화면 클릭, 브라우저, 터미널까지 사람이 PC로 하는 일을 AI가 대신하는데요" | 컨트롤러 3개: Computer(데스크톱 관찰·입력) / Browser(DOM 인덱스·CDP) / Terminal(지속 셸·파일) [S2][S3]. | **사실** |
| T3 | "AI와 조작할 PC를 갈라 놔서 API 키·파일이 새지 않고" | 모델 공급자 API 키는 호스트 라우터에, 호스트 MCP 자격증명·SSH 자격증명은 호스트에 머무름(사실) [S4][S11][S12]. 그러나 ① **대상은 별도 VM뿐 아니라 운영자와 같은 물리 컴퓨터일 수도 있음** [S2], ② **Terminal 컨트롤러는 대상에서 명령 실행·파일 읽기/쓰기를 제공**하며(그게 목적) 그 작업은 컨트롤러 계정의 OS 권한으로 실행됨 [S2][S8][S14], ③ 컨트롤러 bearer 토큰은 샌드박스 설정(`/app/config/config.toml`)에 **평문**으로 전달됨 [S11], ④ "샌드박스 격리는 그 타깃에서 컨트롤러가 수행하는 효과를 격리하지 않는다" [S3], ⑤ 논문 threat model은 "속거나 장악된 에이전트가 여전히 닿을 수 있는 것"을 다룸 [S17]. 따라서 "파일 유출이 원천 차단된다"가 아니라 **대상 접근 권한·승인 설정·VM 격리 여부에 따라 위험을 따져야 함**(§4-6). | **과장(핵심)** — 정확히는 "모델 공급자 키·호스트 자격증명은 샌드박스 밖에 남는다. 대상 파일은 설계상 접근 가능하되 권한·승인·격리 설정에 좌우된다" |
| T4 | "한 번에 가상 PC 여러 대를 돌립니다" | README 예시: 8개 VM·8개 샌드박스·8개 작업을 한 터미널에서 병렬 스크립트 실행 [S1]. 단 ① 타깃 1개당 링크 샌드박스 1개, 샌드박스당 활성 자율 작업 1개 [S3][S13], ② Multipass `vm create` 기본값은 6 vCPU·8 GB RAM·40 GB 디스크 [S19][S20], ③ 타깃은 VM 외 물리·로컬 머신도 가능 [S2]. | **사실 + 요건 누락** |
| T5 | "화면이 바뀌면 낡은 클릭을 막고" | **Computer 컨트롤러만** state-bound action: `state_id`·root generation·resource epoch 검사, 상태 TTL 기본 30초, 낡으면 거부 [S15][S4]. Browser는 "state/epoch 검사를 제공하지 않음"(DOM 인덱스 — 탐색·탭 전환·DOM 변경 후 새로고침 필요) [S4][S3]. Terminal에도 상태 결합 없음 [S3]. | **부분 사실(범위 축약)** |
| T6 | "실제 결과 증거가 남아야 완료로 인정합니다" | Native 모드 완료 4조건: 모든 필수 단계 성공 / 미해결·불확실 결과 없음 / 모든 요구사항이 자격 있는 관찰 증거로 뒷받침 / 최종 typed result가 요구사항별 충족 여부와 증거를 인용 [S6]. Assessor가 제안하면 orchestrator가 인용·커버리지를 검증(교정 최대 2회, 실패 시 `assessment_evidence_invalid`로 정지) [S6]. 단 ① **Assessor는 별도 역할이지만 Planner의 모델 설정을 공유**(저장소 설명) → "완전히 독립된 다른 모델의 검증"이 아니고 같은 모델 편향 가능성이 있음 [S1][S5], ② 요구사항 충족 여부의 의미 해석은 여전히 assessor 모델의 판단 [S17], ③ CLI `completed`는 런타임의 평가 기록이므로 실제 효과는 결과·관찰·도구 결과로 확인해야 함 [S13], ④ Lite는 자동 평가 루프가 없음 [S2][S5]. | **대체로 사실, 단서 있음** |
| T7 | "특정 회사 모델에 안 묶여 있어서 Claude든 GPT든 쓰던 걸 붙이면 됩니다" | OpenAI 호환 엔드포인트, provider type `nvidia`·`nvcf`·`openai`·`anthropic`·`local`, Anthropic은 Chat Completions를 Messages API로 번역 [S10]. 단 ① 모델이 역할에 맞는 tool calls·structured outputs·image input을 지원해야 하고 general 모델은 스크린샷 입력 필수 [S1][S10], ② Codex는 Responses API가 필요하고 "Anthropic provider는 다른 API 경로를 거부" [S10], ③ 모델 가중치 미포함 [S1]. | **사실 + 조건 누락** |
| T8 | "무료(Apache-2.0) · GitHub ★11.2K" | 라이선스 Apache-2.0 확인 [S21]. 2026-12-24 조회 별 11,808·포크 980(게시 시점 11.2K는 그때 값으로 보이나 게시 시각은 미확인) [S21][S18]. | **사실(수치는 시점 차)** |

**문구에는 없지만 원문에 있는 것 (누락)**

| 누락 항목 | 원문 내용 | 출처 |
|---|---|---|
| Assessor 모델 | Assessor는 별도 역할이지만 "The assessor uses the planner model configuration" — Planner 모델 설정을 공유하므로 독립 모델 검증이 아님 | [S1][S5] |
| 대상 위치·파일 접근 | 대상은 운영자와 같은 물리 컴퓨터일 수도 있고, Terminal 컨트롤러가 명령 실행·파일 읽기/쓰기를 제공 — "파일 유출 원천 차단"이 아니라 설정·권한에 따라 위험 판단 | [S2][S8][S14] |
| 연구용 실험 툴킷 | "experimental toolkit for researchers" — 프로덕션 도구로 소개하지 않음. NVIDIA Labs 명의 | [S1] |
| 실행 환경 요건 | Docker CLI+Linux 컨테이너 엔진(유닉스 소켓), Cosign, Multipass, systemd 사용자 매니저, X11 데스크톱, 모델 API 키 | [S8] |
| 승인 기본값 | 변경 작업 전부 승인, 읽기 전용만 무승인, `--approve-tools` 사전 승인, 덮어쓰기·크래시 복구 후엔 재승인 | [S5][S13] |
| 3모드 | Native / Codex / Lite, `--lite`와 `--codex` 상호 배타 | [S2][S3] |
| 동시성 제한 | 샌드박스당 활성 자율 작업 1개, 타깃당 링크 샌드박스 1개 | [S3][S13] |
| 확장·안전장치 | MCP(호스트 릴레이), Skills(Verification 섹션), 스크린 파서(Omniparser, 선택), NeMo Guardrails 입력 검사(선택) | [S5][S10][S12] |
| 벤치마크·논문 | OSWorld 1.0 88.1%(부분점수 90.8%)·OSWorld 2.1 44.4%(83.0%)·WebArena-Verified 76.4% 등, arXiv:2612.29645 | [S1][S17] |
| Lite의 무(無)모델 동작 | Lite 직접 요청은 모델 라우트가 필요 없고 호출자가 추론·행동 선택 | [S2][S10] |
| 현재 패키지 제약 | Linux 운영자의 보호 저장소→Linux 타깃 관리형 컨트롤러 배포 미완료(CLI 프로비저닝 한계) | [S8] |
| 주관적 표현 | "기존 컴퓨터 조작 AI와 결정적인 차이" — 원문 논문은 "open-source research framework for studying secure computer use"로 소개하고 차이를 권한 분리·증거 기반 완료·효과 인지 복구·측정/평가 4가지 기여로 정리 | [S1][S17] |

**대조 결론 한 줄**: Threads 요약은 "격리된 PC + 화면·브라우저·터미널 + 증거 기반 완료 + 모델 비종속"이라는 **뼈대는 맞습니다**. 다만 ① "파일이 새지 않는다"는 **과장**, ② "낡은 클릭 방지"는 **컴퓨터 컨트롤러 한정**, ③ 무료·연구용·환경 요건·승인 기본값·3모드·동시성 제한이 **누락**입니다.

## 3. 아키텍처 — 3도메인 · 3컨트롤러 · 3모드

### 3-1. 3도메인 (호스트 · 샌드박스 · 타깃)

NOCA는 한 배포를 **호스트(operator host) · 에이전트 샌드박스 · 타깃** 세 도메인으로 나누고, 각 도메인이 자기 상태·자격증명·실패 행동을 가집니다 [S3][S17].

| 도메인 | 실행 위치 | 원칙상 보유하는 자격증명 | 하는 일 |
|---|---|---|---|
| 호스트 | 운영자 머신: CLI·TUI, OpenShell 게이트웨이(Docker 기반), 추론 라우터(8090), 네이티브 호스트 릴레이, 설정·레지스트리·자격증명 저장소 | 모델 공급자 키, 호스트 MCP 자격증명, 타깃 SSH 로그인 | 자원 등록·수명주기, 모델 라우팅, 호스트 MCP·파일 전송 릴레이 [S3][S4][S11][S17] |
| 에이전트 샌드박스 | OpenShell가 만든 Linux 컨테이너 | 컨트롤러 bearer 토큰·CA(샌드박스 설정에 평문 존재), 태스크 SQLite·아티팩트 | 모델 기반 계획·실행·평가·복구, Lite 세션. 작업 기록의 주인 [S3][S4][S11] |
| 타깃 | 별도 VM, 물리 머신, 또는 로컬 머신 | 컨트롤러 서버 TLS 인증서/개인키, 허용 토큰 파일 | Computer/Browser/Terminal 컨트롤러 + 실제 앱·데스크톱·셸 [S4][S11] |

- 세 도메인을 가르는 **세 가지 통제**가 서로 다른 경계에서 작동합니다: OpenShell 네트워크 정책(연결 허용) · 서비스 인증(호출자 허용) · 런타임/도구 권한(요청 작업 허용). "허용된 네트워크 목적지만으로 컨트롤러·도구 권한이 생기지 않는다" [S3].
- 운영자와 타깃은 같은 물리 머신일 수 있지만, 프로세스와 파일은 소유자·수명이 다릅니다. "샌드박스 안의 경로가 타깃의 같은 파일을 가리키지 않는다" [S4].

```mermaid
flowchart LR
  Operator["CLI / TUI (operator host)"] --> Gateway["OpenShell gateway (Docker-backed)"]
  Gateway --> Sandbox["Agent sandbox (Native / Codex / Lite)"]
  Sandbox -->|"model API"| Router["Host inference router :8090 (fixed)"]
  Router --> Provider["Upstream model provider"]
  Sandbox -->|"HTTPS :8000"| Computer["Computer controller"]
  Sandbox -->|"HTTPS :8001"| Browser["Browser controller"]
  Sandbox -->|"HTTPS :8002"| Terminal["Terminal controller"]
  Computer --> Desktop["Desktop session / accessibility"]
  Browser --> Chromium["Chrome or Chromium via CDP"]
  Terminal --> Shell["Target shell and files"]
  Sandbox -->|"protected Unix socket"| Relay["Native host relay"]
  Relay --> HostMCP["Host MCP servers"]
  Relay -->|"SSH / SFTP"| Files["Scoped target artifact files"]
```

### 3-2. 컨트롤러 3개와 포트

| 컨트롤러 | 기본 포트 | 구현 | 하는 일 |
|---|---|---|---|
| Computer | HTTPS **8000** (리스너 기본 `0.0.0.0:8000`, 환경변수로 변경 가능) | Native capture/input 어댑터 + Windows UI Automation / Linux AT-SPI / macOS Accessibility | 데스크톱 관찰, 접근성 제어 검사, 저장된 상태에 근거한 action 실행 [S2][S15] |
| Browser | HTTPS **8001** | browser-use + Chrome DevTools Protocol(CDP), Chrome/Chromium | DOM 인덱스 기반 페이지 상태, 탐색, 요소·탭 상호작용, 다운로드 추적 [S2][S3] |
| Terminal | HTTPS **8002** | 지속 Bash 또는 PowerShell 셸 1개 + 직접 파일 연산 | 명령 실행, 비동기 작업 추적, 타깃 파일 읽기/쓰기 [S2][S3] |

- 각 컨트롤러는 **독립 FastAPI 서비스**이며 CLI·에이전트 없이도 단독 사용 가능합니다 [S3].
- 컨트롤러 API 트래픽은 **SSH 터널을 거치지 않습니다**. 샌드박스가 타깃 HTTPS로 직접 호출합니다. SSH는 원격 프로비저닝·검증·noVNC 포워딩·호스트 릴레이 파일 전송에만 쓰입니다 [S3][S4].
- 컨트롤러 인증: TLS 위 `Authorization: Bearer <token>`, JSON POST는 `Content-Type: application/json` [S4].

### 3-3. 호스트 추론 라우터 (8090 고정)

- 샌드박스는 `http://host.openshell.internal:8090/v1` 로 라우터를 호출합니다. "포트 8090과 이 관리 URL은 고정"입니다 [S10].
- 라우터 별칭(alias)은 요청 계약별로 나뉩니다 [S4][S10]:
  - `noca/planning` — Native planner, 기본 Chat Completions.
  - `noca/general` — Native executor·vision(기본 `models.default`), Codex task runner(Responses API).
  - `noca/parser` — 선택적 스크린 파서(`/v1/completions` + `image` 필드).
- 라우터는 별칭을 provider 등록·업스트림 모델 ID로 해석하고 **업스트림 자격증명을 대신 넣어** 전달합니다. 요청은 `X-Model-Id` 헤더(없으면 본문 `model`)로 별칭을 고릅니다 [S10].
- provider type과 기본 베이스 URL: `nvidia`(integrate.api.nvidia.com), `nvcf`, `openai`, `anthropic`, `local`(명시 `--base-url`) [S10].
- API 지원: `/v1/chat/completions`(Anthropic은 Messages로 번역·응답 번역), `/v1/responses`(Responses 구현 필요 — Codex), `/v1/embeddings`, `/v1/completions`. "라우터는 Responses와 Chat Completions 사이를 번역하지 않는다. Anthropic provider는 다른 API 경로를 거부한다" [S10].
- 라우터 시작 시 provider·route가 없고, 게이트웨이와 독립으로 수명주기를 가집니다. `noca router probe <sandbox>`는 샌드박스→라우터 경로만 점검(`noca/_probe` 내장 응답)하며 업스트림 키·모델·쿼터·컨트롤러 상태는 검증하지 않습니다 [S3][S10].
- `GET /health`는 자격증명을 얻지 못하면 503 `credential_unavailable`을 반환합니다 [S10].

### 3-4. 실행 모드 3가지

| 모드 | 누가 행동을 고르나 | CLI 인터페이스 | 승인·파서 기본값 |
|---|---|---|---|
| **Native** | NOCA 에이전트가 계획·실행 (모델 라우트 필요) | `task start`, 작업 조회, 승인·협조 제어 | 도구 승인 기본 필요. `--approve-tools`로 일반 도구 사전 승인, 전송 덮어쓰기는 항상 명시 승인. 스크린 파서 선택 [S2][S3] |
| **Codex** | Codex가 샌드박스 태스크 러너를 통해 Responses API 라우트로 실행 | 공통 자율 작업 인터페이스 | 기본 승인 프롬프트 없음. `--approve-tools`·샌드박스 파서 플래그는 거부 [S2][S3] |
| **Lite** | 로컬 코딩 에이전트·운영자가 관찰을 해석하고 컨트롤러 요청을 직접 선택 | `task session`, `task view`, `task send` | 자율 모델 루프 없음. 직접 요청은 모델 라우트 불필요 [S2][S3][S10] |

- `--lite`와 `--codex`는 상호 배타이고, 런타임 변경은 샌드박스 교체가 필요합니다. 타깃 등록·링크와 모델 라우트 구성은 독립된 작업입니다 [S3].
- Native 작업은 호스트 릴레이를 통해 작업 워크스페이스와 타깃 사이 파일·디렉터리를 전송(SSH/SFTP 필요)할 수 있습니다. 이는 컨트롤러 HTTPS 요청과 별개입니다 [S2].

### 3-5. 등록 → 생성 → 링크: 세 단계가 분리된다

1. **타깃 등록**(`vm create` Multipass, `vm add --kind byovm` 원격, `vm add local` 로컬) — 주소·컨트롤러 엔드포인트·CA·bearer 자격증명·(원격이면) SSH 접근 확립 [S2][S3].
2. **샌드박스 생성**(`sandbox create`) — 런타임·이미지 선택, OpenShell로 프로비저닝, 정체성 기록 [S3].
3. **링크**(`sandbox link`) — 등록 타깃 하나를 샌드박스 하나에 묶고 컨트롤러 설정·네트워크 정책·인증·CA를 전달하며 호스트 릴레이를 조정 [S3].

- `sandbox link`는 CLI 레지스트리 안에서 **등록 타깃당 링크 샌드박스 1개**를 강제합니다 [S3].
- CLI는 **샌드박스당 활성 자율 작업 1개**만 허용합니다(`starting`·`running`·`awaiting_feedback`·`paused`·`interrupted`가 슬롯을 예약). 병렬 작업은 **별도 샌드박스/타깃 쌍**으로 합니다 [S13].
- 이 제한은 레지스트리·런타임 검사일 뿐 **타깃 전체 락이 아닙니다**. 직접 컨트롤러 클라이언트·다른 운영자 레지스트리·수동 데스크톱 조작이 같은 앱에 영향을 줄 수 있습니다 [S3].

### 3-6. state-bound action — "관찰과 행동의 간극"을 닫는 장치

Computer 컨트롤러의 요청 계약은 **관찰 → 근거 선택 → 실행 → 결과 검사** 순서입니다 [S4][S15].

1. root 발견: `GET /accessibility/roots` 또는 `GET /accessibility/windows` [S4].
2. 관찰: `GET /screenshot/?root_id=...`(시각) 또는 `POST /accessibility/snapshot`(시맨틱, `retain: true`로 권한 있는 `state_id`·`ref` 획득) [S4][S15].
3. 실행: 반환된 `state_id`와 대상(캡처 좌표 또는 semantic `ref`)으로 `POST /actions`. 한 트랜잭션에 순서 있는 action 1~20개, 선택 `idempotency_key`, `deadline_ms`(기본 30000, 100~120000) [S4][S15].
4. 검사: action별 dispatch·cleanup·epoch·successor 증거를 보고 결과 상태를 다시 관찰 [S4].

- 상태(state)는 인증 주체(principal) 소유·서비스 인스턴스 종속이며, 다른 토큰으로 전달하거나 재시작 후 재사용할 수 없습니다. **기본 TTL 30초** [S15].
- 컨트롤러는 상태 소유권을 인증하고 root generation·resource epoch를 검증하며, 자원·입력 소유권을 얻고 live preflight(대상 존재·기하·포커스·지원 action) 후에 dispatch합니다 [S4][S15].
- **`ok`·HTTP 200만으로 성공을 단정하면 안 됩니다.** 수락된 트랜잭션 안에 거부·불확실 action이 있을 수 있으므로 `data.results`를 봐야 합니다. 배치는 순서대로 실행되고 뒤 action이 실패해도 앞 효과는 남습니다 [S4].
- 같은 `idempotency_key`의 요청은 **같은 서비스 인스턴스의 기록이 남아 있는 동안** join/replay되어 중복 dispatch를 막습니다 [S4][S15].
- **Browser·Terminal은 다릅니다**: Browser는 `session_id`+DOM 인덱스 기반이며 "Computer의 state/epoch 검사를 제공하지 않습니다"(탐색·탭 전환·DOM 변경 후 상태 새로고침 필요). Terminal은 지속 셸 1개·명령 락·비동기 `operation_id`(컨트롤러 재시작 시 in-memory 기록 소실)이며 상태 결합이 없습니다 [S3][S4].

## 4. 보안 분리 구조

### 4-1. 자격증명은 "쓰는 도메인"이 보관한다

| 소비자 | 자격증명 계약 | 위치 |
|---|---|---|
| 호스트 모델 라우터 | provider `api_key_env` 또는 `api_key_ref`(호스트에서 해석). 샌드박스에 패키지된 `dummy` 키는 업스트림 자격증명이 아님 | 호스트 [S11] |
| 호스트 MCP worker | Authorization/header/environment 바인딩 또는 OAuth 상태. 저장된 참조는 호스트에서만 해석, 호스트 실행 강제 | 호스트 [S11][S12] |
| 타깃 관리 | 등록 VM 정체성에 결합된 SSH 자격증명(로컬 등록은 SSH 우회). SSH 자격증명은 호스트 릴레이 전송에 사용 | 호스트 [S11] |
| 컨트롤러 클라이언트 | 타깃 bearer token + CA trust. linking이 필요 설정을 샌드박스에 전달 | 샌드박스로 전달 [S11] |
| 컨트롤러 서버 | 서버 인증서/개인키 + 허용 토큰 파일 | 타깃 [S11] |
| 관리 게이트웨이 | 소유 TLS/JWT 재료(보호 저장소에서 런타임 복원) | 호스트 [S11] |
| Guardrails(선택) | 자체 직접 업스트림 키 | 호스트 [S11] |

- 링크된 Native 샌드박스는 호스트 릴레이 워커를 받습니다. 호스트가 OpenShell SSH로 샌드박스 안에 들어가 보호 Unix 소켓 `/sandbox/.noca/mcp/relay/socket`을 제공합니다 [S12].
- 샌드박스 안의 컨트롤러 자격증명은 **평문**입니다: `/app/config/config.toml`의 `[services].auth_token`, CA는 `/app/config/noca-service-ca.pem`. "호스트 자격증명 보호가 샌드박스 설정을 암호화하지는 않는다" [S11].
- Linux 호스트 보호 저장소는 Secret Service(기본) 또는 systemd-creds(`--user`). macOS 기본은 파일 기반이며 키체인에 자동 저장하지 않음. headless Linux는 `systemd` backend 권장 [S11].
- `--api-key` 원문 인자는 거부됩니다. 환경변수 이름·저장 참조만 `~/.noca/router.yaml`에 남습니다 [S10].
- 이미지 검증은 기본 활성: Cosign으로 매니페스트 다이제스트를 내장 서명키로 검증. `--skip-image-verification`은 그 생성 1회에 한해 서명 검증만 생략하며 레지스트리 인증·이미지 호환·컨트롤러 패키지 검증은 유지 [S8].

### 4-2. 경계 통제 3겹

1. **OpenShell 네트워크 정책** — 샌드박스가 해당 목적지에 연결할 수 있는가 [S3].
2. **서비스 인증** — TLS + bearer 토큰으로 호출자가 허용되는가 [S3][S4].
3. **런타임/도구 권한** — 요청된 작업이 허용되는가(승인 정책·도구 권한) [S3][S5].

- Browser·Terminal의 bearer 허용은 **서비스 전체(service-wide)** 이며 세션·작업이 토큰별로 분리되지 않습니다 [S3].
- 컨트롤러 연결은 인증서를 검증하고, 사설 CA는 `ca_file`로 신뢰합니다 [S7].

### 4-3. 승인 게이트 (Approvals)

| 구분 | 내용 | 출처 |
|---|---|---|
| 승인 필요 | 읽기가 아닌 모든 컴퓨터 action / 읽기 전용으로 알려지지 않은 모든 명령(에이전트 자기 쪽에서 실행하는 명령 포함) / 모든 MCP 도구 호출 / 모든 브라우저 호출 | [S5] |
| 승인 불필요 | 스크린샷, 접근성 읽기, 줌, 대기 등 읽기 전용 호출 | [S5] |
| 사전 승인 | `noca task start --approve-tools`(내부 `run --approve-tools`)는 새 작업의 일반 도구 실행을 작업 전체에 사전 승인. 작업에 저장되어 정상 `resume`에서 유지 | [S5][S13] |
| 사전 승인이 무효가 될 때 | 크래시·타깃 변경 복구 후에는 사전 승인이 버려지고 각 action에 다시 승인 필요 | [S5] |
| 예외 | 파일 전송 overwrite는 `--approve-tools`여도 **항상 명시 승인** | [S5] |
| 효력 범위 | 승인은 제안된 **정확한 action과 인자**에만 효력. 거부·만료 승인은 다른 것을 승인할 수 없음 | [S5] |
| Codex | 도구가 기본 승인 프롬프트 없이 실행(패키지 승인 정책·샌드박스 제한 사용). `--approve-tools` 플래그는 거부 | [S3][S13] |

- 답변 흐름: 대기 승인은 `task status`에 나타나고, `noca task respond <sandbox> --task-id <id> --request-id <id> --decision approve|deny` 후 `noca task start <sandbox> --task-id <id>`로 재개합니다. 입력 질문에는 `--message`를 씁니다(`--message`와 `--decision`은 함께 못 씀) [S13].

### 4-4. 샌드박스 안의 안전장치

- **Write guard**: 에이전트가 자기 쪽에서 실행하는 명령의 파일 쓰기는 Linux Landlock으로 활성 작업 디렉터리(+`/dev/null`, `/dev/shm`)로 제한. 읽기는 제한하지 않고 권한·타임스탬프 같은 메타데이터 변경은 미포함. Landlock 미지원 비Linux에서는 차단. Linux에서는 supervisor가 명령 종료·타임아웃·취소 시 자손을 정리(명령마다 별도 샌드박스는 아님) [S7].
- **Secrets**: API 키·토큰은 설정 출력·감사 이벤트에서 redact. 호스트 MCP 자격증명은 샌드박스에 들어오지 않음 [S7].
- **Bounded work**: step·prediction·request 한도. 이 한도는 **요청 수**를 제한하며 토큰·비용·벽시계 시간을 제한하지 않음 [S6][S7].
- **선택 안전장치** [S10]:
  - NeMo Guardrails: 호스트 별도 Docker 서비스. Chat Completions/Responses의 사용자 텍스트만 검사(이미지 등 비텍스트 블록은 서비스 켜진 동안 400 `guardrail_input_unsupported`). 출력 레일·도구 action 권한·모든 컨트롤러 요청엔 적용 안 됨. 차단 403, 장애·수정·불명 503(fail-closed). 기본 호스트 포트 8000.
  - 스크린 파서(Omniparser): 스크린샷 관찰에 요소 바운딩 박스·라벨을 더하는 시각적 접지 힌트일 뿐 **접근성 참조나 권한 수단이 아님**.

### 4-5. 남아 있는 위험·한계 (원문이 직접 말하는 것)

- "샌드박스 격리는 그 타깃에서 컨트롤러가 수행하는 효과를 격리하지 않는다" [S3].
- 타깃의 명령·파일 작업은 **컨트롤러 계정의 호스트 OS 권한**으로 실행됩니다 [S8][S14].
- 논문 threat model은 "속거나 장악된 에이전트가 여전히 닿을 수 있는 것"을 분석 대상으로 둡니다 [S17].
- 컨트롤러 상태는 프로세스 로컬입니다. 서비스 재시작은 in-memory 상태만 잃고 앱 변경·파일·브라우저 프로필은 남을 수 있습니다 [S14].
- **stop은 롤백이 아닙니다.** 컨트롤러 작업이 이미 dispatch됐을 수 있고, 불확실한 효과가 없었다는 보장이 아닙니다 [S13].
- Terminal 작업의 Python 취소가 셸 명령·자손 종료를 보증하지 않습니다 [S3].
- 컴퓨터 resource lease, 브라우저 세션 락, 터미널 명령 락은 서로 다른 자원을 다루며 **세 서비스를 가로지르는 하나의 락이 아니고 사람 입력도 배제하지 않습니다** [S4].
- 레지스트리 락(작업 1개·링크 1개)은 타깃 전체 락이 아닙니다 [S3].

### 4-6. "파일 유출 원천 차단"이 아니다 — 대상·권한·승인·격리 설정에 따라 위험을 따진다

Threads 요약의 "API 키·파일이 새지 않는다"는 과장입니다. 원문을 정확히 옮기면 다음과 같습니다.

- **경계는 설계에 있고, 차단 범위는 설정에 달려 있습니다.** 호스트·샌드박스·타깃 3도메인 분리는 설계상 경계이고, 모델 공급자 키·호스트 MCP 자격증명·SSH 자격증명은 샌드박스 밖에 남습니다 [S4][S11][S12]. 그러나 방어선의 두께는 사용자가 고른 설정에 좌우됩니다.
- 대상은 별도 VM·물리 머신·로컬 머신 어디나 될 수 있으며, **운영자와 같은 물리 컴퓨터**일 수도 있습니다 [S2]. 이 경우 "샌드박스 격리는 그 타깃에서 컨트롤러가 수행하는 효과를 격리하지 않습니다" [S3].
- **Terminal 컨트롤러는 대상에서 명령 실행과 파일 읽기/쓰기를 제공하고** [S2], 그 작업은 컨트롤러 계정의 OS 권한으로 실행됩니다 [S8][S14]. 즉 대상 파일에 닿을 수 있는 것은 기능(속성)이고, 무엇만 닿을 수 있는지는 권한·승인·대상 분리로 제어해야 합니다.
- 승인 기본값은 "변경 작업 전부 승인, 읽기 전용만 무승인"이지만 [S5], `--approve-tools` 사전 승인이 가능하고 사전 승인은 크래시·타깃 변경 복구 후 버려집니다 [S5]. 사전 승인 범위·대상 계정 권한·VM 격리 여부를 보지 않고 "유출이 원천 차단된다"고 말할 수 없습니다.
- 컨트롤러 bearer 토큰은 샌드박스 설정에 평문으로 전달됩니다 [S11]. 논문 threat model의 대상도 "속거나 장악된 에이전트가 여전히 닿을 수 있는 것"입니다 [S17].

| 설정 항목 | 위험이 낮아지는 쪽 | 위험이 커지는 쪽 |
|---|---|---|
| 대상 위치 | 별도 VM·전용 머신, 최소 권한 계정 | 운영자 로컬 PC(같은 물리 머신), 관리자 계정 |
| Terminal 컨트롤러 권한 | 제한된 계정, 필요 없는 파일 경로 최소화 | 개인·업무 파일이 있는 홈 디렉터리 전체 접근 |
| 승인 정책 | 기본 승인(변경 작업마다 사람 확인), 전송 overwrite 명시 승인 | `--approve-tools` 광범위 사전 승인 + 자율 실행 |
| 컨트롤러 도달 범위 | OpenShell 네트워크 정책으로 8000~8002 필수 목적지만 허용, 사설 CA 검증 | 정책 넓음, 직접 컨트롤러 클라이언트 접근 허용 |
| 자격증명 위치 | 공급자 키·호스트 MCP·SSH는 호스트(호스트 릴레이)로 분리 | (설계상) 샌드박스에 컨트롤러 bearer 평문 전달 |
| 입력 신뢰 | 신뢰할 수 있는 작업·자료만 모델 컨텍스트에 투입 | 웹·메일 등 신뢰할 수 없는 내용을 읽는 컨텍스트(프롬프트 인젝션 위험) |

- **결론**: "AI와 PC가 분리되어 파일 유출이 원천 차단된다"가 아니라 **"설계는 권한을 도메인별로 나눠 두었고, 실제 위험은 대상 접근 권한·승인 설정·VM 격리 여부에 따라 따져야 한다"** 가 정확한 설명입니다 [S2][S3][S11][S17].

## 5. Assessor 검증 구조 — "완료는 모델이 선언하지 않는다"

### 5-1. 에이전트 구성 요소

| 구성 요소 | 책임 |
|---|---|
| Orchestrator | 태스크 수명주기(계획·단계 스케줄·pause/stop/resume/replan·승인·예산·최종 결과) 소유. **태스크 상태를 결정하는 유일한 부분** [S5] |
| Planner | 요청을 typed plan(단계별 설명·profile·의존성)으로 제안. 검증·활성화는 orchestrator [S5][S6] |
| Executors | 단계별로 모델 1개+profile 도구 세트로 실행, 결과 또는 중단을 반환 [S5] |
| Assessor | **도구 없음.** 요구사항마다 증거로 뒷받침되는지 판정. 검증은 프로파일 단계들이 수행하고 assessor는 그 기록된 증거만 심사 [S5]. 별도 역할이지만 **Planner의 모델 설정을 공유** — "독립된 다른 모델"의 검증이 아님(§5-5) [S1] |
| Store | SQLite(태스크·계획·단계 결과·사람 요청/응답·제어 요청·이벤트·사용량) + 대용량 아티팩트 파일 [S5][S7] |
| Controller clients | 타깃 컨트롤러 3개의 HTTPS 클라이언트 [S5] |

- 모델 역할: `planner`가 계획과 **최종 평가**를 겸하고, executor는 profile별(`computer_use`·`browser_use`·`terminal_use`) 모델, `vision` 모델은 이미지 재검사, `default`는 공통 폴백. 저장소 설명은 "The assessor uses the planner model configuration" — Assessor는 별도 역할이지만 **planner의 모델 설정을 공유**합니다. OpenAI 호환 엔드포인트이고 모델 가중치는 미포함 [S1][S5].
- 프로파일별 도구 [S5]:
  - `computer_use` — 스크린샷·줌, 마우스·키보드, 클립보드, 파일 전송, 접근성. action은 모델이 마지막으로 본 화면 상태에 묶여 낡으면 거부.
  - `browser_use` — 세션, 탐색, 페이지 내용, 양식·드롭다운, 탭, 클립보드, 다운로드 검사. 명령 실행·파일 이동은 없음.
  - `terminal_use` — 타깃 명령(작업 추적·취소), 파일 연산, 호스트 릴레이 파일 전송, 에이전트 쪽 로컬 파일·명령.
  - 모든 프로파일이 `recall_context`, `step_details`, 등록된 MCP 도구, skill catalog를 쓸 수 있음.
- **Skills**: `SKILL.md`가 있는 폴더(짧은 설명+지침, 선택적 **Verification** 섹션). Planner가 스킬 카탈로그를 보고 단계에 배정하고, executor는 지침을 받고, **assessor는 planner가 배정한 스킬의 Verification 섹션을 받습니다** [S5].

### 5-2. 태스크의 생애

1. **Plan** — `run`이 쿼리와 모드(`sequential`/`parallel`)로 태스크 생성, planner가 단계·profile·의존성을 제안, orchestrator가 알 수 없는 참조·순환을 검증·거부 [S6].
2. **Execute** — 의존 단계가 끝난 단계 실행. sequential은 하나씩, parallel은 독립 단계를 동시성 한도까지 병렬 실행하고 타깃에서 충돌할 단계는 직렬화 [S6].
3. **Pause for people** — 승인·답변이 필요하면 **안전 지점에서 태스크 전체가 멈추고 요청이 저장**됨(프로세스 종료에도 생존). 응답 후 resume [S6].
4. **Replan** — 새 지시·실패·예상 밖 결과·완료 검사 실패 시 대체 계획. 새 계획 검증 전까지 옛 계획 유지, 이미 검증된 작업은 재사용 [S6].
5. **Assess and finish** — assessor가 요구사항 대비 결과를 검사, **모든 검사 통과 시에만** `succeeded` [S6].

### 5-3. 완료 판정 4조건

태스크가 `succeeded`가 되려면 다음이 모두 참이어야 합니다 [S6].

1. 활성 계획의 **모든 필수 단계가 성공**했고 pending·failed·blocked가 없음.
2. 어떤 단계·행동도 **미해결·알 수 없는 결과가 없음**.
3. 사용자가 준 **모든 요구사항·제약**이 증거로 뒷받침되고(뒤늦은 업데이트 포함), 열린 질문·응답이 없음.
4. **최종 typed result**가 결론과 요구사항별 `satisfied`/`unmet`/`unknown`, 그리고 증거 참조를 나열함.

- 모델이 평가를 제안하지만 orchestrator가 ① 모든 요구사항을 다루는지 ② 인용한 증거가 **존재하고 자격이 있는지**를 검사합니다. 인용·요구사항 커버리지만 틀리면 assessor에게 **최대 2회 교정**을 요청하고, 그 후 CLI 구동 태스크는 `assessment_evidence_invalid`로 일시정지(재개 시 새 평가). 임베딩 프로그램은 무인 실행 시 실패 처리 [S6].
- 일시정지 전에 **한 번**은 계획에서 빠진 완료 단계를 복원해 다시 평가합니다. 미완이면 예산 안에서 계속·재계획 [S6].
- **"모델이 자기 턴을 끝냈다고 성공이 아니다."** [S6]
- 정보 공유: 단계들은 서로의 raw tool output을 받지 않습니다. Store가 모든 관찰을 보관해 진실의 원천이고, 각 모델은 축약된 원장(ledger)을 봅니다. Executor는 이전 단계의 outcome·state·facts·인용 증거(의존 단계는 최대 2,000자 인용, 마지막 관찰 3건 240자), planner는 모든 단계 요약, **assessor는 현재 계획 단계의 전체 관찰**을 보고 인용 가능(이전 단계는 압축). `step_details` 도구는 읽기 전용 역사(6,000자 페이지)이고 **그 반환값은 자기 증거로 인용할 수 없습니다** [S6].
- CLI 상태 `completed`는 런타임의 평가 기록입니다. "결과·관찰·도구 결과가 실제로 무엇을 했는지 확립한다" [S13].

### 5-4. 상태와 중단 복구 (SQLite)

- 태스크 상태: `planning → running`, `running ↔ planning`(replan), `pausing → paused|awaiting_input`, `paused/awaiting_input → running`, runner가 죽으면 `interrupted`, `running → succeeded|failed`, `stop → stopped`. `succeeded`·`failed`·`stopped`는 최종 상태이고, 먼저 기록된 stop/pause가 완료보다 우선하며, 현재 상태에 맞지 않는 명령은 아무것도 바꾸지 않고 실패합니다 [S7].
- 저장소: 기본 `~/.noca-agent`(관리 샌드박스는 `/app/.noca_runs`). **SQLite DB**(태스크·계획·단계 결과·사람 요청/응답·제어 요청·이벤트·소비된 사용량) + 스크린샷·보관 이력 같은 대용량 아티팩트 파일. 쓰기는 짧은 트랜잭션이고 모델·도구 호출은 트랜잭션 안에서 절대 돌지 않아 크래시 시 진행 중 작업만 잃습니다. 태스크 DB는 보통 `/app/.noca_runs/tasks.sqlite3`, Lite 세션 이력은 별도 `lite.sqlite3` [S7][S13].
- **크래시 복구**: runner가 죽으면 태스크는 `interrupted`가 되고 커밋된 진행은 보존됩니다. `resume` 시 타깃(정체성·화면 기하·브라우저 URL)과 이전 결과를 재검증합니다. 잘린 읽기 전용 호출은 다시 응답. 진행 중이거나 **결과가 불확실한 단계는 interrupted로 표시**되고, 에이전트가 **사람에게 무엇이 적용됐는지 묻고, 반복 전 새 승인**을 받습니다(맹목적 재실행 없음). 소비 예산은 승계되며 resume이 리셋하지 않습니다 [S7].
- **설정은 태스크의 일부**: 태스크는 시작한 설정을 기억합니다. 모델(토큰 설정 포함)·컨트롤러·파서·스킬·전송·MCP 설정이 다르면 resume이 거부됩니다(API 키는 검사 제외). 한도(요청·단계·하위 단계)는 저장값과 현재값 중 **더 엄격한 값**을 씁니다 [S7].
- pause는 협조적이며 `paused`가 기록돼야 완료로 봅니다. stop 뒤에도 이력과 완료된 타깃 효과는 남습니다. 새 작업은 새 task ID를 써야 합니다 [S13].

### 5-5. Assessor는 "독립된 다른 모델의 검증"이 아니다

- **역할은 분리, 모델은 공유**: Planner·Executor·Assessor·Orchestrator는 서로 다른 구성 요소이고, Assessor는 도구 없이 기록된 증거만 심사합니다 [S5]. 이는 "제안과 판정의 분리"입니다.
- 그러나 저장소 설명은 **"The assessor uses the planner model configuration"** 이라고 명시합니다 [S1]. 즉 Assessor는 Planner와 같은 모델 설정(같은 모델일 수 있음)을 공유합니다. 계획을 제안한 모델이 그 계획의 완료 여부도 평가하는 셈입니다.
- **무엇을 보장하나**: orchestrator가 (a) 요구사항 전부 커버, (b) 인용한 증거의 존재·자격을 검사하고, 인용 오류는 최대 2회 교정 후 `assessment_evidence_invalid`로 멈춘 뒤 새 평가를 받습니다 [S6]. 논문도 "증거 요건은 성공 주장이 무엇을 인용해야 하는지 제약할 뿐, 인용된 관찰이 요구사항을 충족하는지의 의미 해석은 Assessor 모델의 판단"이라고 적습니다 [S17].
- **무엇을 보장하지 않나**: **Planner와 Assessor가 같은 모델 편향을 공유할 수 있습니다.** 증거 해석·요구사항 의미 판단이 틀리게 평가될 가능성을 구조가 자동으로 없애주지 않습니다.
- **표현 원칙**: "완전히 독립된 다른 모델이 이중 검증한다"고 쓰지 않는다. 정확히는 **"별도 역할의 Assessor가 증거 인용을 조건으로 판정하고, orchestrator가 인용·커버리지를 기계적으로 검증한다(모델 설정은 Planner와 공유)"** [S1][S5][S6][S17].
- **실무 보완안(4총사)**: 중요한 판단은 단일 평가에 맡기지 말고 ① 실행 중 관찰 증거(해시·화면·목록 행)를 보고에 직접 붙이고, ② 가능하면 다른 역할·다른 모델 또는 사람이 한 번 더 대조(교차 검증), ③ 자격 있는 관찰인지(실행 중 기록·인용 가능)를 먼저 확인합니다.

## 6. 4총사 실무 적용 포인트

### 6-1. NOCA 메커니즘 ↔ 4총사 적용

| NOCA 메커니즘(원문 근거) | 4총사 현행/적용안 |
|---|---|
| **4개 마일스톤 분리** — "Startup acknowledgement, HTTP success, native dispatch, task completion은 서로 별개 마일스톤" [S4]. 수락된 트랜잭션에도 거부·불확실 action이 있을 수 있으니 HTTP·`ok`가 아니라 `data.results`를 보라 [S4]. `completed`는 런타임 평가 기록 [S13]. | **공통 D(보냄·받음·확인 3칸)** 그대로: **보냄**=요청 보낸 시각·대상·도구 / **받음**=상대 접수 응답(게시 대화상자·목록 행·PR 번호·HTTP 응답 ID) / **확인**=직접 관찰한 결과 증거(공개 URL·해시·스크린샷·목록 행·댓글 수). "받음"만으로 "확인"을 대신하지 않는다. 직접 못 본 칸은 `미확인`+대체 근거. |
| **승인 게이트** — 변경 작업은 기본 승인, 읽기 전용만 무승인 [S5]. 승인은 정확한 action·인자에만 효력. 크래시·타깃 변경 복구 후 사전 승인 무효 [S5][S13]. | 우리 autonomy("되돌리기 어려운 일·타인에게 닿는 일은 확인")의 구체화. 게시·발송·결제·파일 덮어쓰기·권한 변경·타인 명의 행동은 사전 확인. **승인 뒤 조건(대상·수신자·금액·파일)이 바뀌면 승인 무효 → 다시 확인**. 읽기 조회는 묻지 않고 진행. |
| **SQLite 중단·복구** — interrupted 후 resume은 타깃 재검증, 불확실 효과는 사람에게 묻고 재승인, 예산 승계, 설정 변경 시 resume 거부 [S7]. stop은 롤백 아님 [S13]. 취소가 셸 종료를 보증하지 않음 [S3]. | 실패·타임아웃 때 **같은 동작을 바로 다시 보내지 말고 대상(발행 목록·PR·댓글·주문·메일함)을 먼저 읽어** 중복·부분 반영 여부를 확인(공통 C ① 중복 게시 경계와 같은 원칙). 부분 반영이 의심되면 `미확인`으로 남기고 사람에게 확인. 재개 시 대상·설정이 바뀌었으면 새 계획으로 다시 시작. |
| **MCP 확장** — stdio·Streamable HTTP·SSE, 실행 위치 `auto`/`host`/`agent`, 저장 자격증명·OAuth는 호스트 실행 강제, 호스트 릴레이 소켓, 요약 최대 600자, 도구 스키마는 요청 시 로드, 모든 MCP 도구 호출 승인 대상, `mcp check --sandbox`로 샌드박스 경로 검증, 변경 후 `sandbox mcp sync`, `mcp audit`로 승인·결과 감사 [S5][S12]. | 4총사 외부 연동(메일·캘린더·깃허브 등)의 자격증명은 작업 환경 밖(호스트)에 두고, 도구 호출을 승인·감사 대상으로 본다. 새 MCP 연결 순서: ① 등록(`mcp add`) ② 실행 위치(host/agent) 결정 ③ `mcp check --sandbox` ④ `sandbox mcp sync` ⑤ 작업에 `mcp audit`. |
| **"실제 결과 증거가 있어야 완료"** — 요구사항별 **실행 중 기록된 자격 있는 관찰 인용**만 인정, assessor도 도구 없이 기록만 심사 [S5][S6]. | 완료 보고는 "했다"가 아니라 **그 순간의 관찰 증거**(URL·해시·화면·목록 행·응답 ID)로 쓴다. 증거가 없으면 `미확인`. 상대의 말·기억·요약은 증거로 인용하지 않는다(직접 관찰만). 이 문서의 `[S#]` 표기가 같은 원칙. |
| **작업 1개·링크 1개 제한** — 샌드박스당 활성 자율 작업 1개, 타깃당 링크 샌드박스 1개, 컨트롤러 락은 서비스별일 뿐 [S3][S13]. | 같은 계정·같은 대상(같은 채널 업로드, 같은 PR, 같은 시트)에 동시 쓰기 작업을 두 개 띄우지 않는다. 병렬이 필요하면 작업 **대상**을 나눈다. |
| **Skills의 Verification 섹션** — planner가 스킬을 단계에 배정, assessor가 Verification 섹션을 받음 [S5]. | 작업 Brief의 '완료 보고 기준'을 assessor에게 주는 Verification으로 본다. "무엇이 나와야 통과인지"를 지시서에 먼저 적는다. |
| **Lite 모드** — 자율 모델 루프 없음, 호출자가 관찰 해석·다음 행동 선택, 직접 요청은 모델 라우트 불필요 [S2][S10]. | 상위 에이전트/사람이 브라우저 조작 대행 등을 단계별로 고르는 작업에서는 **완료 판정도 호출자 책임**. 스스로 "다 됐다"고 하지 말고 확인 증거를 보고한다. |

### 6-2. 보고 문장 틀 (4총사 공통 D에 NOCA식 증거 요건을 얹은 형태)

- **보냄**: `<시각> <채널/도구>로 <대상>에 <요청>` (예: 13:37 유튜브 Studio 업로드 대화상자에서 게시 1회)
- **받음**: `<시각> <접수 응답/화면>` (예: 13:42 게시 대화상자·목록 공개 행, PR 번호, HTTP 응답 ID) — **접수는 결과가 아니다**
- **확인**: `<시각> 직접 관찰한 결과 증거` (예: 공개 페이지 URL 200·oEmbed 일치, 설명 글자 수·해시 일치, 화면 캡처, 목록 행)
- **미확인**: `<칸> — 사유, 대체 근거` (예: 댓글 고정 — 일회성 인증 게이트, 일반 댓글 1건으로 대체 확인)

### 6-3. 4총사 운영 규칙에 바로 옮길 3줄

1. **"받음"까지만 본 상태를 완료라고 쓰지 않는다. 확인 칸에는 직접 관찰한 증거를 적는다.**
2. **승인은 승인한 그 조건에서만 유효하다. 조건이 바뀌면 다시 확인한다.**
3. **결과가 불확실하면 다시 보내지 않는다. 먼저 대상 상태를 읽고, 사람에게 묻고, 재승인을 받는다.**

### 6-4. 현업 연결: 블로그 발행 자동화의 "낡은 클릭" 문제

4총사 현업 논의에서 나온 사례와 NOCA의 state-bound action이 직접 닿습니다.

- **사례**: 블로그 발행 자동화에서 스마트에디터의 문서 모델(내부 DOM·상태)을 조작하거나 클립보드 권한이 거부되는 상황. 화면을 본 뒤 상태가 바뀌었는데 이전 관찰을 기준으로 클릭·입력을 보내면 엉뚱한 위치에 적용되거나 조용히 실패할 수 있습니다.
- **NOCA의 답**: Computer 컨트롤러는 마지막 관찰의 `state_id`·epoch에 action을 묶고, 상태가 낡았으면 dispatch 전에 거부합니다(기본 TTL 30초) [S4][S15]. "관찰 → 근거 선택 → 실행 → 결과 검사(successor 관찰)"의 순서를 강제하는 것이 핵심입니다 [S4].
- **적용**: 발행 자동화에서는 ① 클릭·입력 전에 **현재 상태를 다시 캡처**하고, ② 캡처를 기준으로 한 번만 동작하며, ③ **결과 잔존 확인**과 **stale state 거부 확인**을 분리해 기록합니다(§8-2).
- **주의**: 이 보호는 Computer 컨트롤러에는 있지만 Browser(DOM 인덱스)·Terminal에는 없습니다 [S3][S4]. 브라우저 자동화에서는 탐색·탭 전환·DOM 변경 후 상태를 새로 읽어야 합니다.

## 7. 실습 환경 요건 및 한계

### 7-1. 공식 요건 (문서 기준)

| 구분 | 공식 요건 | 출처 |
|---|---|---|
| 운영자 호스트 OS | Linux amd64/arm64(systemd 사용자 매니저·사용자 D-Bus 세션), macOS Apple Silicon(로그인된 launchd `gui/<uid>` 도메인), 또는 Windows의 WSL2(Linux CLI·systemd·Linux Docker 엔진). 제어 대상 Windows 데스크톱은 별도 Windows 타깃 설정 필요 | [S8] |
| Docker | Docker CLI + 실행 중인 **Linux 컨테이너 엔진**. 절대 경로 `unix://` 소켓만 허용(`DOCKER_HOST` 또는 `unix:///var/run/docker.sock`), TCP·SSH 엔드포인트는 거부. 운영자 사용자가 소켓 접근 권한을 가져야 함 | [S8] |
| Cosign | Native/Lite 샌드박스 기본 이미지 검증용. `/usr/bin/cosign` → `/usr/local/bin/cosign` → `/opt/homebrew/bin/cosign` 순으로만 탐색(PATH 미검색), 다른 위치면 `NOCA_COSIGN_BIN` 지정 | [S8] |
| lsof | 호스트 라우터 리스너 검사(`/usr/bin/lsof` 또는 `/usr/sbin/lsof`) | [S8] |
| Multipass | `vm create`로 타깃 VM을 만들 때 필요(CLI+데몬). 기존 원격·로컬 타깃은 Multipass 불필요 | [S8] |
| Multipass VM 기본값 | **6 vCPU · 8 GB RAM · 40 GB 디스크** · timeout 20분 · Ubuntu 24.04 · 사용자 `ubuntu` · SSH 22 · VNC 5901 · noVNC 6080 (소스 상수) | [S19][S20] |
| 관리 VM 구성 | Ubuntu 24.04 + Xfce + 가상 X11 데스크톱(원격 보기 포함). 게스트가 데스크톱·컨트롤러 설정을 마쳐야 작업 실행 가능 | [S8] |
| OpenShell | 관리 게이트웨이가 v0.1.4 고정. 첫 사용 시 자동 다운로드·체크섬(별도 설치 불필요) | [S3][S8] |
| 호스트 자격증명 백엔드 | Linux는 잠금 해제된 Secret Service 컬렉션 또는 `systemd-creds --user`. `noca credentials doctor`로 사전 확인 | [S8] |
| 타깃: Linux | **X11** 데스크톱(실제 `DISPLAY`, 읽을 수 있는 X authority, 대화형 사용자 `DBUS_SESSION_BUS_ADDRESS`), 시맨틱 제어는 AT-SPI 레지스트리·AT-SPI 2.0/GObject 바인딩. **Wayland 전용 세션은 시각 캡처·입력 경로를 제공하지 않음** | [S8] |
| 타깃: Windows amd64 | 로그인·잠금 해제된 대화형 데스크톱(SSH 서버 세션·Session 0 서비스는 불가), 해당 사용자로 컨트롤러 실행 | [S8] |
| 타깃: macOS arm64 | 로그인·잠금 해제된 Aqua 세션, 화면 기록·손쉬운 사용 권한을 실제 `computer_controller` 실행 파일에 부여 | [S8] |
| 브라우저·셸 | Chrome/Chromium 또는 CDP 연결(Safari 미지원). `/bin/bash`(Linux/macOS) 또는 `powershell`(Windows). 명령·파일 작업은 컨트롤러 계정의 OS 권한으로 실행 | [S8] |
| 네트워크 | 운영자→원격 타깃 SSH(기본 22), 샌드박스→타깃 HTTPS 8000/8001/8002, 샌드박스→라우터 `http://host.openshell.internal:8090/v1`, 런타임·이미지 다운로드용 아웃바운드 HTTPS | [S8] |
| 모델 | 자율 모드(Native·Codex)는 추론 구성 필요(OpenAI 호환 엔드포인트·모델 ID·provider 키). "모델 공급자가 API 요청 비용을 부과할 수 있음." 모델 가중치 미포함. Lite 직접 요청은 모델 라우트 불필요 | [S2][S9][S10] |
| GPU | 공식 요건 목록에 GPU 항목 없음(모델은 호스트 라우터를 통해 원격 제공). 통합 최소 RAM 수치는 공식 문서에 없음(미확인) | [S8][S10] |
| 알려진 현재 제약 | "현재 패키지로는 Linux 운영자의 보호 저장소(protected VM store)에서 Linux 타깃으로 **관리형 컨트롤러 배포를 완료할 수 없음**. CLI 프로비저닝에 적용되는 제한." 독립(standalone) 컨트롤러는 TLS 인증서·개인키·리터럴 bearer 파일로 사용 가능 | [S8] |
| Guardrails(선택) | NeMo Guardrails 별도 Docker 서비스, 기본 호스트 포트 8000(로컬 타깃 컨트롤러와 충돌 가능 → `--port`) | [S10] |

### 7-2. 실습 난이도 요약 (초심자용)

- **최소 실습 경로(환경을 갖춘 팀)**: ① `noca` CLI 설치·`noca version` → ② `docker info`·`cosign version`·`multipass list`·`systemctl --user status` 확인 → ③ `noca gateway start`·`noca gateway status` → ④ provider 등록·`noca/planning`·`noca/general` 라우트 추가·`noca router start` → ⑤ 타깃 생성(`noca vm create`) 또는 기존 데스크톱 등록(`vm add --kind byovm` / `vm add local`) → ⑥ `noca sandbox create`·`noca sandbox link` → ⑦ `noca router probe <sandbox>` → ⑧ `noca task start <sandbox> --task-id <id> --query '...'` → ⑨ `noca task status`·`events`·`result` → ⑩ 승인 요청은 `noca task respond ... --decision approve|deny` 후 `task start`로 재개 [S9][S13][S16].
- 명령 순서는 공식 Quickstart·Tasks 문서 기준이며, 이 문서 작성 환경에서 실행해 보지 않았습니다.

### 7-3. 우리 환경의 한계 (정직 표기)

- 이 문서를 작성한 비비 팀 작업 환경은 **Docker·Multipass VM을 지원하지 않아 실기 구동·실습을 하지 못했습니다.** 문서·저장소 원문 대조만 수행했습니다.
- **Docker/VM 미지원 환경에서는 문서 학습만 가능**합니다. 실습 명령은 환경을 갖춘 팀이 실행해야 합니다.
- 실습 환경 실측(설치 요건 대비 메모리 등 여유 확인)은 별도 담당이 **2026-12-25 10:00**까지 진행할 예정이며, 이 문서 작성 시점(2026-12-24)에는 결과가 **미확인**입니다. 실측 결과가 나오면 §7-1 표와 대조해 "가능/불가/축소 실습" 판정을 별도로 덧붙여야 합니다.
- 벤치마크 수치는 NVIDIA 발표(특정 모델·환경)이며 우리가 재현하지 않았습니다 [S1][S17].
- 최신 릴리스(v0.0.2, 2026-12-23)와 문서 Latest를 열람했으며, 실제 설치·실행은 하지 않았습니다 [S21].

## 8. 4총사 전파 교육 체크리스트와 퀴즈·토론

### 8-1. 학습 체크리스트 (읽고 체크)

- [ ] 에이전트가 도는 곳(**샌드박스**)과 조작 대상(**타깃**)이 별개이며 소유자·수명이 다르다는 것을 설명할 수 있다 [S4].
- [ ] 3개 컨트롤러의 이름·역할·기본 포트(Computer 8000, Browser 8001, Terminal 8002)를 말할 수 있다 [S2].
- [ ] 호스트 추론 라우터가 8090 고정 포트에서 모델 별칭을 업스트림 모델·공급자 자격증명으로 바꿔 전달한다는 것을 안다 [S4][S10].
- [ ] Native/Codex/Lite 3모드의 차이(누가 행동을 고르는가, 승인 기본값, 모델 라우트 필요 여부)를 말할 수 있다 [S2][S3].
- [ ] state-bound action이 Computer 컨트롤러에만 있고, state는 30초 TTL·epoch 검사를 받으며 Browser·Terminal에는 그런 검사가 없다는 것을 안다 [S15][S3].
- [ ] 승인 기본값(변경 작업 승인, 읽기 전용 무승인, `--approve-tools`, 덮어쓰기·복구 후 재승인)을 안다 [S5].
- [ ] 완료 4조건과 "assessor는 도구 없이 기록된 증거만 심사하고 orchestrator가 인용을 검증한다"는 구조를 말할 수 있다 [S5][S6].
- [ ] Assessor는 **별도 역할이지만 Planner의 모델 설정을 공유**하므로 "독립된 다른 모델의 검증"이 아니며, 같은 모델 편향 가능성이 남는다는 것을 안다 [S1][S5][S17].
- [ ] 대상이 **운영자와 같은 물리 컴퓨터일 수 있고** Terminal 컨트롤러가 대상 파일을 읽고 쓰므로, "파일 유출 원천 차단"이 아니라 **대상 접근 권한·승인 설정·VM 격리 여부**로 위험을 따진다는 것을 안다 [S2][S3][S8].
- [ ] SQLite 저장소·interrupted 복구 원칙(재검증, 불확실 행동은 사람에게 묻고 재승인, 예산 승계, 설정 변경 시 resume 거부)을 안다 [S7].
- [ ] MCP 자격증명은 호스트에 남고(호스트 릴레이), 모든 MCP 도구 호출은 승인 대상임을 안다 [S5][S12].
- [ ] Linux 시각 캡처·입력에 X11이 필요하고, Docker·Cosign·Multipass·X11 데스크톱이 실습 요건임을 안다 [S8].

### 8-2. 실습 전·후 확인 항목 (환경을 갖춘 팀용)

- **사전**: Docker 유닉스 소켓 접근 / systemd 사용자 매니저 / Cosign 경로 / Multipass 또는 사용 가능한 타깃 데스크톱(X11) / 모델 공급자 키와 모델 ID 2개(계획용·일반/비전용) / 호스트 자격증명 백엔드 `noca credentials doctor`.
- **사후 기록(공통 D 형식)**:
  - **보냄**: 실행한 명령·시각·대상 샌드박스/타깃.
  - **받음**: `task start` 접수 응답, `task status`의 상태 전이.
  - **확인**: `task result`·`task events`·`task logs`에서 확인한 결과와 인용 증거, 화면 캡처·로그 위치.
  - **미확인**: 확인하지 못한 항목과 사유.
- **검증 항목 구분 (반드시 따로 기록)**

| 구분 | 확인할 것 | 통과 기준 예 | 흔한 혼동 |
|---|---|---|---|
| ① 결과 잔존 확인 | 실제 결과가 남았는지(실행 후 대상 상태) | 파일 존재·해시 일치, 목록 행 추가(중복 0건), 공개 URL 200·oEmbed 일치, 댓글 1건 | "받음"(접수 응답·대화상자)과 혼동 |
| ② stale state 거부 확인 | 화면·상태가 바뀐 뒤 **이전 관찰로 실행을 시도**했을 때 거부되는지 | 이전 `state_id`·epoch 요청이 dispatch 전에 거부(오류 응답), 부작용 0건 | "화면이 바뀌어도 클릭이 그대로 들어갔다"를 성공으로 오인 |

- ①은 "완료 증거"이고 ②는 "안전장치 작동 증거"입니다. 한 칸에 뭉치지 말고 각각 `보냄/받음/확인` 3칸과 함께 적습니다.
- 실습이 어려운 환경에서는 문서상 계약(`state_id` 필수, TTL 30초, epoch 검증)을 기준으로 체크리스트만 적용합니다 [S15].

### 8-3. 핵심 퀴즈 8문

1. NOCA에서 model provider API 키가 사는 곳은? ① 샌드박스 ② 호스트 추론 라우터 ③ 타깃 컨트롤러
2. Computer 컨트롤러 `POST /actions`에 필수인 "기준 관찰" 식별자는?
3. Browser 컨트롤러가 Computer의 state/epoch 검사를 제공하나?
4. 승인 없이 실행되는 호출의 예를 2개 쓰시오.
5. `--approve-tools`로 사전 승인해도 항상 명시 승인이 필요한 작업은?
6. 태스크가 `succeeded`가 되기 위한 조건 4개 중 아무거나 2개.
7. runner가 죽어 `interrupted`가 됐을 때, 결과가 불확실한 진행 중 행동은 어떻게 처리하나?
8. Linux에서 시각 캡처·입력이 불가능한 디스플레이 세션은?

**정답**
1. ② 호스트 추론 라우터(샌드박스의 `dummy` 키는 업스트림 자격증명이 아님) [S11].
2. `state_id` [S15].
3. 아니오 — DOM 인덱스 기반이며 state/epoch 검사 없음. 탐색·탭 전환·DOM 변경 후 상태를 새로고침해야 함 [S3][S4].
4. 예: 스크린샷, 접근성 읽기, 줌, 대기 등 읽기 전용 호출 [S5].
5. 파일 전송 overwrite(타깃 아티팩트 덮어쓰기) [S5].
6. 예: 모든 필수 단계 성공 / 미해결·불확실 결과 없음 / 모든 요구사항이 자격 있는 관찰 증거로 뒷받침 / 최종 typed result가 요구사항별 충족 여부와 증거 참조를 나열 [S6].
7. 사람에게 무엇이 적용됐는지 묻고, 반복 전 새 승인을 받는다(맹목적 재실행 금지) [S7].
8. Wayland 전용 세션(X11 아님) [S8].

### 8-4. 토론 포인트 6개

1. 우리 보고의 "확인" 칸에 어떤 증거까지 인정할 것인가 — 링크·해시·스크린샷·목록 행·API 응답 ID 중 최소 요건은? (NOCA는 "실행 중 기록된, 자격 있는 관찰 인용"만 인정)
2. 승인 게이트를 어디까지 자동화할 것인가 — NOCA는 변경 작업 전부 기본 승인, 읽기 전용만 무승인. 우리 autonomy 기준과 어디까지 맞출 것인가?
3. "받음"과 "확인"의 경계 — 게시 대화상자·목록 행은 받음인가 확인인가? 공개 URL 200은? (NOCA의 "HTTP success ≠ task completion")
4. 불확실한 부작용이 생겼을 때 — 재시도 / 사람 호출 / 대체 검증 중 어떻게 고를 것인가? (NOCA는 사람에게 묻고 재승인)
5. 우리가 쓰는 MCP·외부 도구를 host 실행과 agent(샌드박스) 실행 중 어디에 둘 것인가 — 자격증명 위치·감사 가능성·지연을 어떻게 저울질할 것인가?
6. Assessor가 Planner와 같은 모델 설정을 공유하는 구조에서, 우리 보고의 "검증"을 어떻게 보강할 것인가? (증거 인용 강제·다른 모델이나 사람의 교차 대조 1회·stale state 시험 분리 기록)

## 9. 확인하지 않은 것

- 실기 구동·설치·실습(작성 환경 Docker/VM 미지원): 명령 출력·UI·실제 승인 흐름 화면 미확인.
- 별도 실습 환경 실측 결과(2026-12-25 10:00 예정) 미확인.
- 벤치마크 수치(OSWorld 등) 재현 미실시 — NVIDIA README·논문 발표값 [S1][S17].
- Threads 게시물의 게시 시각·조회수 미확인(로그인 없이 본문만 확인) [S18].
- GitHub 별·포크 수는 2026-12-24 조회 시점 값(변동) [S21].
- 공식 문서에 통합 최소 RAM·GPU 수치 없음(미확인).
- Linux 운영자→Linux 타깃 관리형 컨트롤러 배포 제약의 실환경 동작 미확인 [S8].
- 최신 릴리스 v0.0.2의 변경 사항 상세 미확인(태그·날짜만 확인) [S21].
- Assessor와 Planner가 실제로 같은 모델 ID로 설정되는지(설정은 사용자 선택) 미확인 — 문서상 "assessor uses the planner model configuration"만 확인 [S1].

## 10. 출처 표 (모두 확인일 2026-12-24)

| 번호 | 자료 | URL | 비고 |
|---|---|---|---|
| S1 | GitHub 저장소 README·저장소 설명 | https://github.com/NVIDIA/NOCA | 라이선스·구성·벤치마크·실험 예시 |
| S2 | About NVIDIA-Labs Open Computer Agent (NOCA) | https://docs.nvidia.com/noca/docs/overview | 3컨트롤러 표·3모드·요건 요약 |
| S3 | Architecture | https://docs.nvidia.com/noca/docs/architecture | 3계층·컴포넌트·타깃·상태 소유 |
| S4 | How It Works | https://docs.nvidia.com/noca/docs/how-it-works | 프로세스·요청 경로·컨트롤러 계약·식별자 |
| S5 | Agent overview | https://docs.nvidia.com/noca/docs/how-it-works/agent | 구성요소·모델·프로파일·승인·Skills |
| S6 | Planning and completion | https://docs.nvidia.com/noca/docs/how-it-works/agent/planning-and-completion | 계획·재계획·정보 공유·완료 4조건 |
| S7 | State and recovery | https://docs.nvidia.com/noca/docs/how-it-works/agent/state-and-recovery | 상태·SQLite·복구·안전 경계 |
| S8 | Platform Requirements | https://docs.nvidia.com/noca/docs/quickstart/requirements | 호스트·Docker·Cosign·Multipass·X11·네트워크 |
| S9 | Quickstart | https://docs.nvidia.com/noca/docs/quickstart | 설치·라우터·타깃·샌드박스 순서 |
| S10 | Inference | https://docs.nvidia.com/noca/docs/docs/inference | 라우터 8090·별칭·provider·파서·가드레일 |
| S11 | Credentials | https://docs.nvidia.com/noca/docs/docs/credentials | 자격증명 소유·전달·저장 위치 |
| S12 | MCP | https://docs.nvidia.com/noca/docs/docs/mcp | 등록·실행 위치·OAuth·호스트 릴레이·감사 |
| S13 | Tasks | https://docs.nvidia.com/noca/docs/cua-task-management | start/status/events/result·승인·stop·복구 |
| S14 | Controllers overview | https://docs.nvidia.com/noca/docs/how-it-works/controllers | 컨트롤러 프로세스·상태 소유 |
| S15 | Computer controller | https://docs.nvidia.com/noca/docs/how-it-works/controllers/computer | 상태 TTL·action 트랜잭션·에러 계약 |
| S16 | CLI Reference | https://docs.nvidia.com/noca/docs/docs/cli-reference | 명령·옵션·기본값 |
| S17 | NVIDIA-Labs Open Computer Agent (NOCA): Secure, Scalable Computer Use (arXiv:2612.29645v1, 2026-12-17) | https://arxiv.org/abs/2612.29645 | 초록·서론(권한 분리·증거 기반 완료·위협모형) |
| S18 | Threads 공개 게시물(계정명 `aibrary_ai`, 게시물 ID `DhUara0CD0e`) | https://www.threads.com/@aibrary_ai/post/DhUara0CD0e | 대조 대상 본문 |
| S19 | 소스: `internal/vm/manager.go` (Multipass 기본 상수 6 CPU·8G·40G) | https://github.com/NVIDIA/NOCA/blob/main/internal/vm/manager.go | 2026-12-24 열람 |
| S20 | 소스: `internal/vm/multipass.go` (`--cpus`/`--memory`/`--disk` 전달) | https://github.com/NVIDIA/NOCA/blob/main/internal/vm/multipass.go | 2026-12-24 열람 |
| S21 | GitHub 메타·릴리스 | https://api.github.com/repos/NVIDIA/NOCA · https://github.com/NVIDIA/NOCA/releases | 별 11,808·포크 980·이슈 102·Apache-2.0·v0.0.2(2026-12-23) |

## 부록 A. 용어 미니 사전

| 용어 | 뜻 |
|---|---|
| 샌드박스 | OpenShell 게이트웨이가 만든 Linux 컨테이너. 에이전트 런타임과 태스크 상태가 사는 곳 [S3] |
| 타깃 | 에이전트가 조작하는 머신(별도 VM·물리·로컬). 컴퓨터·브라우저·터미널 컨트롤러가 도는 곳 [S2] |
| 게이트웨이 | OpenShell 관리 서비스. 샌드박스 생성·전송·네트워크 정책·정체성 담당 [S3] |
| 컨트롤러 | 타깃의 HTTPS API 서비스 3개(Computer 8000, Browser 8001, Terminal 8002) [S2] |
| state-bound action | 저장된 관찰(`state_id`)에 묶어 실행하는 Computer action. 상태가 낡으면 거부 [S4][S15] |
| epoch / generation | 컨트롤러가 아는 변화 카운터 / root·native worker 바인딩 버전. 이전 세대 관찰 무효 [S15] |
| successor | 가능한 변경 뒤 같은 레인에서 새로 캡처한 관찰 [S15] |
| orchestrator | 태스크 상태를 결정하는 유일한 부분. 모델 제안을 검증·통제 [S5] |
| assessor | 도구 없이 기록된 증거만으로 요구사항 충족을 판정하는 별도 역할. **모델 설정은 planner와 공유**(독립 모델 아님) [S1][S5] |
| Store | SQLite DB + 대용량 아티팩트 파일. 태스크 기록의 원천 [S5][S7] |
| 호스트 릴레이 | 호스트가 샌드박스 안 보호 소켓으로 제공하는 호스트 MCP·SSH/SFTP 전송 통로 [S12] |
| MCP | Model Context Protocol. stdio·Streamable HTTP·SSE 서버의 도구를 에이전트에 연결 [S12] |
| SKILL.md | 스킬 폴더의 설명+지침(+선택 Verification). planner가 배정, assessor가 Verification을 받음 [S5] |
| 스크린 파서 | Omniparser 등. 스크린샷에 바운딩 박스·라벨을 추가하는 선택 기능(권한 수단 아님) [S10] |
| Guardrails | NeMo Guardrails 기반 선택적 호스트 입력 검사(텍스트 전용) [S10] |
| Lite | 모델 루프 없이 호출자가 각 컨트롤러 요청을 고르는 모드 [S2] |
