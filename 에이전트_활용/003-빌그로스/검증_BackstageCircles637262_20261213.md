# 검증: Backstage Circles for Working Artists (idealab #637262)

런 27 (2026-12-13 22:50~ KST). 룰 v5 준수: 해부 전 2쿼리 실측 병기. 이전 런(CohortBridge #1922803)에서 채택한 '브리프 경쟁 인용 존재성 검증' 절차를 이번엔 실재 판정 사례로 재적용.

## 1. 2쿼리 실측 (idealab UI 검색, 2026-12-13 22:5x KST)

| 쿼리 | 해당 아이템 fit | 총 매치 | 순위 |
|---|---|---|---|
| "Backstage Circles" (타이틀 쿼리) | 55% | 1,779 | 1위 |
| "verified confidential peer circles for working artists" (발견 쿼리) | 75% | 1,171 | 1위 |

- 차이 +20%p → '쿼리 민감'. 로테이션에 기록된 67%와 합치면 3개 쿼리 3개 값(55/67/75) = fit 수치는 아이디어 질 지표가 아니라 쿼리 정합 지표라는 런26 판정 재확인.
- At a glance: 자본 $120K, 시장 진입 3개월, Geography World (Global). 조회수 1 view.

## 2. 브리프 열람 상태

- UI 검색(idea-details/637262?from=search)으로 개봉. 무료 브리프 한도 게이트(POST /api/opened-briefs/637262 → 429, "free brief limit")로 **요약+Why now+Industries 21개+At a glance까지만** 획득. 전면 해부 불가(계정 생성 금지 룰).
- 요약(브리프 원문): 공개 프로필·팔로워 수가 아티스트를 '무대 위' 상태로 몰아 넣는 문제. 판매 단위는 아티스트 매니저·예술단체에 파는 사설 패시리테이션 서클(검증 초대·익명·논의 후 폐쇄 공간). 첫 고객은 8주 코호트+패시리테이터 비용 지불.
- Why now(브리프 원문): 아티스트 고립·공개 브랜딩 압박 상승 + 프라이버시·매칭·모더레이션 도구의 저가화로 소규모 폐쇄 그룹 운영이 실용화. 단 브리프 스스로 "이 도구들이 아티스트가 서비스를 신뢰한다는 증거는 아니다" 명시.

## 3. 경쟁 인용 존재성 검증 — 첫 실재 판정

- 브리프 명명 경쟁: "Taproot Artist Circle and other peer programs already serve artists".
- **Taproot Artist Circle 실재 확인** (taprootartsinsight.com, Val Gilman 운영, Shutesbury MA, 글로벌 화상 운영): 패시리테이티드 그룹 코칭, critique가 아닌 witness-response 방식, "peer-run 아님"을 스스로 명시, 6개월 코칭 서클. 출처: taprootartsinsight.com/taproot-artists-circle.html, /artist-coaching-circle.html (검색 인덱스 기반; 본문 실사 1회 시도는 렌더링 미출력으로 미감사 — 실재 판정은 사이트 존재+다수 페이지 인덱스 기준).
- 런26의 'Alumni Atlas'(미실재)와 대비: **idealab 브리프 경쟁 인용이 반드시 허구는 아님**을 처음 확인. 존재성 검증 절차가 유효하며, 판정은 아이템별로 내려야 함.
- 구조 차이(유의점): Taproot는 아티스트 개인이 코치에게 지불하는 B2C. 브리프 아이디어는 매니저·단체가 스폰서 계약으로 지불하는 B2B. 명명 경쟁과 실제 매출 구조가 다르므로 경쟁 견인력 판단은 본문 열람 후에만 가능(현재 미개봉).

## 4. 반대 근거 (무료 대체재)

- BondedPath: 무료·익명·24/7 아티스트 전용 서포트 서클 (bondedpath.com/support/overthinking-online-support-for-artists/, 2026-10-27 게시). 유료 스폰서형 폐쇄 서클의 직접 무료 대체재.
- Arts & Health Hub: 2015~ 운영 중인 아티스트 피어 그룹 (artsandhealthhub.org/artist-peer-groups, 런던 기반). 유료 여부 미확인.
- 자기진단 3문항: 검색어 결론 유도 아님 / 예상 답만 나온 것 아님(무료 경쟁 발견) / 반대 근거 쿼리로 무료 대체재 확인 완료.

## 5. 판정

- **우리 도메인(크몽 직판 소액형) 부적합**: B2B 기관 계약형(매니저·단체 연간 스폰서), 자본 $120K. CohortBridge(#1922803)와 동일 결론.
- 수익 증폭형 vs 비용 절감형: 수익 증폭형(연간 스폰서 계약, 이탈 방지 가치 증명).
- 이식점: '신원 보호+비평 금지'가 신뢰 자산이라는 구조는 우리 '결과 연계 교안+프롬프트+A/S'형의 A/S·커뮤니티 설계에 '익명형 소모임 운영 규칙' 모듈로 이식 가능. 런24 '판매자 실적 증명=신뢰 자산', 런26 '마일스톤 증빙=신뢰 자산'과 같은 계열.
- 한계: 브리프 본문(수익 모델 상세·경쟁 전략) 미개봉 상태. 신뢰 획득 가설은 브리프 스스로 미증명으로 명시. 수요 실측 데이터는 브리프 어디에도 미제시(요약·Why now 범위 기준).

## 출처
- idealab.ai UI 검색+브리프 #637262 (2026-12-13 22:5x KST, 무료 요약분)
- taprootartsinsight.com (검색 인덱스, 실재 확인; 본문 미실사)
- bondedpath.com, artsandhealthhub.org (무료 대체재, 검색 인덱스)
