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
- 상태: 승격 확정 (강 신호). 잔여 과제: Top10 브리프 열람 2건 → 개인용 각 vs B2B 각 구체화.
