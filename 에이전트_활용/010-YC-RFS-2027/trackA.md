# 트랙 A — YC RFS 공식 요청 수집 (Winter 2027)

상태 (2026-12-13 02:38 KST 런): 현재 배치 Winter 2027 11건 전건 열람·등록 완료(`trackA_001`~`011`). 직전 배치 Fall 2026 13건도 같은 페이지 탭에서 열람해 아래 비교표로만 남겼다.

## 수집 규칙
- 원문 제목·저자·요청 내용을 그대로 옮기고, 우리 해석은 '국내 실무 연결' 칸에만 쓴다.
- 출처는 항목 앵커까지 적는다: `https://www.ycombinator.com/rfs#<slug>`.
- 열람일을 파일마다 기록한다. 원문에 없는 수치·날짜를 보태지 않는다.
- YC 파트너 의견이므로 투자·시장 수치로 인용할 때는 'YC RFS 원문'이라고 밝힌다.

## Winter 2027 (현재 배치, 11건) — 한눈에
| # | 제목 | 저자 | 한 줄(원문 요지) | 대조 판정 |
|---|---|---|---|---|
| 001 | Startups in a World of Abundant Space Access | Ankit Gupta | 발사비 100분의 1 시대에 성립할 우주 사업 | 도메인 밖 |
| 002 | The $15-an-Hour Expert | Brad Flora | AI로 비전문가를 전문가 업무에 투입 | **강한 대조** |
| 003 | Robots Made in America | Diana Hu | 로봇·부품 공급망의 미국 내 생산 | 도메인 밖 |
| 004 | LLMs That Write Well | Jared Friedman | 코딩 특화 학습 때문에 나빠진 글쓰기 품질 | **강한 대조** |
| 005 | Plaid for Government Benefits | Gustaf Alströmer | 정부 급여·자격 데이터 검증 레이어 | 부분 대조 |
| 006 | Wall Street for the Physical Buildout | Brad Flora | 로봇·GPU·데이터센터 금융 상품 | 도메인 밖 |
| 007 | Vertical Foundation Models | Diana Hu | 제조·에너지·바이오 특화 파운데이션 모델 | 부분 대조 |
| 008 | AI for City Hall | Gustaf Alströmer | 지자체 인허가·민원·기록 자동화 | **강한 대조** |
| 009 | Data Center Supply Chain | Jared Friedman | 데이터센터 공급망 병목 | 도메인 밖 |
| 010 | AI for the Air-Gapped Economy | Brad Flora | 폐쇄망·온프레미스 AI | 도메인 밖 |
| 011 | Own Your Intelligence | Jon Xu | 오픈웨이트 모델을 사내 자산으로 소유 | 부분 대조 |

## 직전 배치 Fall 2026 (13건) — 비교용
테마: "AI가 물리 세계로 이동". 항목 수 13, 첫 항목은 교육, 마지막은 개발자 도구다.

| # | 제목 | 저자 | 한 줄 |
|---|---|---|---|
| 01 | The Primer | Andrew Miklas | 어린이 읽기·쓰기·셈을 개인교사 수준으로 가르치는 적응형 제품 |
| 02 | The Future of American Defense | Daniel P. Driscoll (미 육군장관) | 저비용 요격체·센서·드론·물류 |
| 03 | A Cloud for Small Software | Pete Koomen | 1인~소수 사용자용 소형 소프트웨어를 배포·공유하는 클라우드 |
| 04 | Multiplayer AI | Aaron Epstein | 팀이 같은 에이전트 세션을 함께 보고·조종·인계 |
| 05 | Compute at Sea | Francois Chaubard | 바다 위 모듈러 데이터센터 |
| 06 | AI-Powered Consumer Products for 1 Billion People | Raphael Schaad | 10억 사용자 규모 AI 소비자 제품 |
| 07 | AI for the Aging Population | Max Kolysh | 고령자 음성 인터페이스·안전 모니터링·돌봄 조율 |
| 08 | New Operating Systems for the Physical World | Charlie Warren | 에이전트·로봇·현장 인력을 함께 배차·관리 |
| 09 | The Best Time to Build in Crypto | Nemil Dalal | 스테이블코인·에이전트 결제·토큰화 |
| 10 | Data for the Real World | Austin Tindle, Diana Hu | 로봇·센서로 물리 세계 밀도 데이터 수집 |
| 11 | Proving You're Human | Max Kolysh | 딥페이크 시대의 실사용자 검증 레이어 |
| 12 | AI-Native Compliance Infrastructure | Daivik Goel | 규제 추적·이상 탐지·감사 추적 |
| 13 | Self-Maintaining APIs | Harsha Gaddipati | API 변경 시 고객 코드에 수정 PR을 여는 에이전트 |

## 두 배치를 겹쳐 본 것 (해석)
- Winter 2027의 무게중심은 **실물 인프라·정부·금융**으로 더 옮겨갔다. Fall 2026에 있던 교육(The Primer)·소형 소프트웨어·멀티플레이어 AI·고령자·실사용자 검증·API 유지보수 같은 '개인·팀 단위 소프트웨어' 요청은 현재 배치에 그대로 이어지지 않았다.
- 다만 방향은 끊기지 않았다. Fall 2026의 "Data for the Real World"와 Winter 2027의 "AI for City Hall"은 같은 뿌리(공공·물리 데이터를 다루는 소프트웨어)이고, Fall 2026의 "A Cloud for Small Software"는 Winter 2027의 "The $15-an-Hour Expert"와 함께 **비전문가가 도구를 만들어 쓰는 쪽**을 가리킨다.
- 그래서 이번 런의 승격 후보는 현재 배치 3건을 축으로 삼고, 직전 배치 2건(소형 소프트웨어·API 유지보수)은 보조 근거로만 붙였다. 직전 배치 항목을 현재 요청처럼 쓰지 않는다.

## 수집 이력
- 2026-12-13 02:38 KST (런 1): Winter 2027 11건 등록, Fall 2026 13건 비교표 기록.
- 다음 수집: Winter 2027 배치에 항목이 추가·교체되거나 새 배치 탭이 생길 때.
