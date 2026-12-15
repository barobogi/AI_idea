# trackC 007 — 검색 밀수·AI 조사 왜곡 검증 (trackB 008 승격)

- 승격: 2026-12-15 11:30 KST 런(런41) · 출처: trackB_008(danshapiro.com "Search Smuggling", GeekNews 토픽 38853) × idealab.ai A측 군집 2개
- B-side 문제: AI가 검색어를 미리 심어 자기 답을 뒷받침하는 자료만 수집하는 '검색 밀수'(11개 AI 재현). 퍼블리셔 트래픽 유출과 조사 왜곡 양쪽 피해.

## A측 군집 1 — 아이디어 층위 (전면 일치)
- 쿼리: "a tool that audits an AI research agent's search queries and collected sources to detect when the agent biased the search toward a predetermined conclusion" → **1,550매치 / 155p** (POST /api/idea-search 200, 실측 2026-12-15).
- Top10 전반이 AI 검색·답변의 근거 감사·편향 관측 도구군:
  1. Editorial Bias Gate for AI Content — $180K/4mo/65%
  2. Search Provenance Control Room — $120K/3mo/64% (팀 대상 독립 근거 감사 레이어, B008 검출기와 가장 근접)
  3. Shared Audits for Scholarly AI — $180K/4mo/64% (비영리)
  4. Independent AI Assurance Network — $250K/4mo/64%
  5. EvidenceOps for AI Search — $180K/3mo/63% (8 views — 군집 내 최다 열람)
  6. Evidence Ledger for High-Stakes AI Search — $280K/4mo/63%
  7. OmissionBench for Model Release Gates — $250K/4mo/62%
  8. Evidence Ledger for High-Stakes AI — $250K/5mo/61%
  9. Evidence QA for AI Search — $90K/3mo/61%
  10. SourceLens AI Bias Observatory — $350K/6mo/59% (비영리)

## A측 군집 2 — 문제 층위 보강 (퍼블리셔 피해 측정)
- 쿼리: "a tool that measures how AI chatbots and answer engines use a site's content to answer users without sending traffic back to the publisher" → **1,739매치 / 174p** (실측 2026-12-15).
- Top10 전면 퍼블리셔 AI 어트리뷰션 측정군. 1위 AnswerLoss Attribution for Publishers 67% — 이번 트랙 전체 최고 적합도.

## 브리프 전문 해부 (AnswerLoss Attribution for Publishers, #1257925, 2026-12-15 열람)
- 문제: AI 답변이 원문 방문을 대체하는데 퍼블리셔는 유실이 답변 때문인지 순위·계절·수요 때문인지 구분 불가.
- 사업: 퍼블리셔 자체 데이터 + 반복 답변엔진 관측을 결합한 유료 포렌식 리포트 — 유실 방문·매출 추정을 matched queries + 신뢰구간으로 제시.
- 경쟁: Conductor·Blankspace 등이 AI 트래픽/답변 가시성 측정(웹 검증: conductor.com "AI Visibility" 엔터프라이즈 AEO 플랫폼 실존, ChatGPT·Gemini·Claude 가시성 추적, 2026-12-04 인덱스). 이 사업은 포렌식 리포트(법적 협상·청구 근거)에서 시작해 모니터링 구독으로 전환.
- 첫 고객: 라이선싱 협상·청구 판단 근거로 $15,000~$50,000 지불.
- At a glance: $250K / 4개월 / World (Global). 산업: Data Infrastructure, Search/Knowledge Management.

## 차별화·확장
- A측 군집은 '관측·가시성' 중심. B008의 검출기(검색어 로그 선입견 어휘 탐지 + 반대 증거 강제 수집 루프 + 조사 신뢰도 리포트)는 '수정' 층위라 직접 겹침 낮음.
- 우리 빌그로스 트랙 파이프라인 자체 적용 가능(자기 욕구). 확장 우선권 부여.
- 승격 근거: 소스 다른데 같은 결론 = 신호 최강 등급.
