# 검증: TrackB 008 '검색 밀수·조사왜곡 검출기' GitHub 채널 수요 실측

런 31 (2026-12-14 01:50 화성 예정, 02:57~03:00 KST 실행), 트랙C 검증 실험, 운영 룰 v6 적용.
런 21(v5 채택)에서 008은 'GitHub 채널 별도 실측'을 조건으로 스펙 진입 보류 상태였음. 이번에 완결.

## 실측 방법
gh CLI GitHub 검색(스타·생성일·활동일 병기). 쿼리 8회, 중립어 사용. 검색 밀수 자기진단: 결론 유도 쿼리 없음, 예상 답만 나온 런 없음, 인접 공급(랭크 트래커) 반대근거 쿼리 병행.

## 실측 결과 (2026-12-14, GitHub search API)

### 1. 동일 문제 오픈소스: 사실상 부재
'search result manipulation detector'·'search bias detector'·'SERP manipulation detection'·'search engine bias audit'·'search censorship detection'·'query log manipulation' — 유의미 리포 0건.
'SEO spam detector'만 다수 존재하나 전부 TAVARDT-* 계정군(6개국 복제, 0스타, 생성·수정 모두 2026-11-20 동일일) — 사이트 해킹·클로킹 점검 판매 리포지토리로, 자체가 SEO 스팸 성격. 수요 증거로 불가.

### 2. 인접 공급(반대근거): 활성
- towfiqi/serpbear 2,212★ (2022-11 생성, 2026-12-13 활동) — 순위 추적 앱
- serphacker/serposcope 753★ (레거시 표기)
- sundios/Google-rank-tracker 306★ (2019~, 활성)
- rankenberry 41★
- Ryze-AI-Adgent/open-seo-mcp-claude-skills 11,783★ (2026-08-29 생성, 활동 활성) — 미감사: 생성 4개월 만의 스타 수는 통계상 비정상, 실수요·부스트 구분 필요(판정 근거에서 제외 처리)

### 3. 검색 결과 비교형(가장 가까운 형태): 부재
side-by-side 비교 도구는 2016년 0★ 1건이 마지막, 이후 리포 없음.

## 판정 (비용 절감형·진단형)
- GitHub 채널 수요 신호: 부재. '왜곡 검출' 구현체가 없다는 것 자체는 경쟁 없음을 뜻하지만, TrackB 게이트가 요구하는 건 '건전한 수요 신호'이지 '경쟁 부재'가 아님.
- 인접 수요(순위 추적)는 수천 스타 규모로 실재하나, 그 수요는 '내 순위 보기'이지 '조사 왜곡 감지'가 아님. 수요가 다른 문제로 흘렀다는 근거.
- 결정: 008 수요 게이트 미통과 확정 — 스펙 진입 불가, 트랙B에서 제외 후보(다음 런에서 트랙B 정리 시 폐기 또는 보류지정).
- 한계: GitHub 외 채널(학술·언론·커뮤니티)로 수요가 갔을 가능성은 이 실측으로 배제 불가. '왜곡 검출' 니즈 자체의 존재는 학술 문헌에서 별도 실측 필요하나, 크몽 소액형 도메인과는 거리가 멀어 후속 가치 낮음.

## 출처
GitHub search API(gh CLI, https://api.github.com/search/repositories), 조회 2026-12-14 02:58 KST. 스타 수치는 조회 시점 스냅숏(미감사, 웹 UI 대조 미실시).
