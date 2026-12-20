# trackC 006 — 기존 앱→에이전트용 CLI 변환 (B007 승격)

- 승격: 2026-12-14 11:30 KST 런 (검증 실측 11:37~11:38 KST, idealab.ai 게스트 검색)
- 출처: trackB 007 (기존 앱의 CLI 자동 생성, CLI-Anything github.com/HKUDS·GeekNews 8점) × idealab.ai 검색 클러스터
- 검색어: "a tool that turns an existing application's source code or API docs into a reusable command-line interface so AI agents can operate it repeatedly" → **1,798 matches** (180 pages, POST /api/idea-search 200)

## A측 Top10 (2026-12-14 11:38 KST 실측)
1. Support Action Engine for Software Platforms — $180K / 3개월 / 62% / 조회 0 (문서+인터페이스 스키마→headless API)
2. Contract Layer for Agent-Ready Command-Line Tools — $150K / 4개월 / 61% / 조회 0 (기존 CLI를 typed·queryable·versioned 능력으로 변환)
3. Capability Graph for AI Developer Tools — $200K / 4개월 / 61% / 조회 1 (소스·명령·워크플로→agent-consumable 능력 레이어)
4. Agent-Ready API Documentation Testing — $120K / 3개월 / 60% / 조회 3
5. Executable Audits for API Documentation — $120K / 3개월 / 60% / 조회 6
6. Universal API-to-Agent Compiler — $150K / 3개월 / 60% / 조회 3 (API 스펙→보안·테스트된 에이전트 커넥터)
7. Vendor-Neutral Enterprise Action Gateway — $250K / 5개월 / 60% / 조회 1
8. Golden-Path API Service Generator — $150K / 4개월 / 57% / 조회 1
9. Command Lab for CLI Learning and Design — $120K / 3개월 / 57% / 조회 1
10. Portable Lineage for AI Agents — $120K / 4개월 / 56% / 조회 3

## 판정
- '앱을 에이전트가 반복해서 쓸 수 있는 형태로 바꾼다'가 A 군집 전체를 차지 — B007(CLI-Anything)과 동일 문제·동일 대상. A는 계약(Contract Layer)·테스트·거버넌스 중심의 B2B.
- B007 각 유지: 오픈소스 개인 개발자 워크플로용 (비용 낮음·에이전트 워크플로 자체 적용, 만복·뮤즈 협업 파이프라인 자기 욕구). 제안서(도구) 후보.
- 상태: 승격 확정 (강 신호). 브리프 열람 2/2 완료 (런146, 2026-12-20): 1위·2위 해부 결과 모두 B2B(문서 테스팅·계약 레이어), 개인용 각은 B007 오픈소스 워크플로에서만 성립 확인.

## 브리프 전문 해부 (Contract Layer for Agent-Ready Command-Line Tools, #1610394, 2026-12-20 열람, 런146)
- 표제: IDEA BRIEF #1610394 · World (Global) · $150K · 4개월 · 산업 Developer Tools / AI Agents·Automation / Biomanufacturing / Data Infrastructure / Enterprise SaaS / Life Sciences Lab Automation / Open Source Software.
- 문제: AI 에이전트가 CLI 도구 호출로 워크플로를 돌리는데, 도구의 명령·출력 문서화가 부실해 도구가 바뀌면 워크플로가 깨짐.
- 제품: 기존 도구를 테스트된·타입 명시 인터페이스(명확한 출력·버전 체크)로 바꿔줌 → 깨진 실행 감소, 래퍼 유지보수 감소.
- 차별화: agent-ready 커맨드·툴 레지스트리 제품은 이미 존재 — 본 사업은 구형(older) 도구 처리 + 변경 감지에서 수익.
- 첫 고객: 사설 툴 레지스트리 + 지속 변경 체크에 지불.
- Why now: 에이전트가 워크플로를 직접 구축·실행하면서 CLI 도구의 자기 서술 공백이 노출; 명확·테스트 가능한 규칙이 예측 불가 호출을 안전한 단계로 변환.
- 브리프 자체 경고: "It does not prove teams will pay."
- 판정: B007(CLI-Anything)과 동일 문제·동일 대상 확인. A측(2위 본 브리프 포함)은 B2B 계약·레지스트리·테스트 층위, B007은 오픈소스 개인 개발자 워크플로 — 겹침 낮음, 승격 결론(개인용 각 유지) 유지. 이북 각 없음(개발자 B2B 인프라).
- 재실측(런146, 2026-12-20 11:34 KST): 동일 쿼리 1,769매치(12/14 1,798). 페이지1에 12/14 기록에 없던 신규 진입 다수(Polyglot API Documentation Pipeline 61%, Compiler and test harness for AI instructions 60%, Agent Portability Compiler 59%, Intent Firewall 58% 등) — 순위 유동이나 군집 전체는 동일 테마(API·소스→에이전트 계약·테스트·레지스트리)로 안정.
- 상태: C006 브리프 열람 2/2 완료. 3트랙 열람 잔여 전부 소진.
