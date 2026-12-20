# trackB 025 — AI 음악 제작 대행 (ACE Music V1 Flash, 스코어 4)

- 등록: 2026-12-20 16:21 KST 런150 (GeekNews /new 신규 발굴 스캔)
- 문제 문장: 크몽의 BGM·사운드 로고·기념일 커스텀 노래 등 "음악 제작" 대행 수요는 이미 있으나, 개인 대행자는 SaaS(Suno 등) 구독비와 라이선스 불명확성에 묶여 있음
- 대상: ACE Music V1 Flash (TimeDomain) — 노트북급 로컬 실행 오픈 웨이트 노래 생성 모델. 최대 10분 곡, 재생 속도보다 빠른 스트리밍, 38개 언어(한국어 포함), base Qwen3.5-2B looped transformer

## 실측 (2026-12-20 16:21 KST)
- HF ACE-Music/ACE-Music-V1-Flash: 다운로드 10,868 · 좋아요 1,228 (좋아요/다운로드 11.3%, 이례적으로 높음), created 2026-12-11 (9일), lastModified 2026-12-12
- HF Comfy-Org/ACE-Music-V1-Flash (ComfyUI 리팩): 다운로드 127,417 (created 2026-12-10)
- HF audio-cpp/ACE-Music-V1-Flash-GGUF (CPU 추론 포트): 다운로드 93,399 (created 2026-12-11, 출시 하루 만에 포트) → 로컬·저사양 추론 수요 실증
- GitHub ACE-Music/ACE-Music-V1-Flash: 스타 5,891 · 포크 316 · created 2026-12-11 · last push 2026-12-19 · 코드 라이선스 Apache-2.0
- GeekNews: "ACE Music V1 Flash - 노트북에서 최대 10분짜리 노래를 생성하는 AI 모델" 5점, 2026-12-16 게시 (토픽번호 미확보)

## 라이선스 (결정 요인 — HF LICENSE 원문 직접 읽음)
- 가중치는 코드(Apache-2.0)와 별도로 "ACE Music v1 Flash Community License"(TimeDomain, Inc.)
- Section 4 Commercial Use: 상업 사용 명시 허용. 연매출 50만 달러 초과 시 30일 내 통지·90일 유예 후 별도 라이선스 필요
- 핵심 예외 (b): 대행 서비스 — 직접 실행·생성 지휘·완성본(Outputs)만 고객 전달, 셀프서브·자동 접근 없으면 라이선스 불필요 → 크몽 대행 모델과 정확히 일치
- Outputs에 권리 주장 안 함. 저작권(작사·작곡·녹음) 침해 책임은 사용자. Outputs로 다른 AI 모델 학습 금지. 제품 배포 시 "ACE Music" 표기 의무(대행 예외 경로엔 미해당)
- 미독: AUP 전문·라이선스 후반부 조항 → 후속 정독 필요

## 존재성/경쟁
- 전작 ACE-Step 1.5 (MIT, 다운로드 130,807) — 오픈 음악 생성 레인은 이미 성숙. Comfy-Org ACE-Step-1.5 (Apache-2.0) 1,377,066 다운로드
- SaaS(Suno 등)와의 각: 자가 실행으로 구독비 제거 + 대행 라이선스 경로. V1-Flash 차별점: AA 보컬 리더보드 1위 주장(오픈 웨이트 중 품질·프롬프트 준수 1위, WSB/ASB)

## 판정
- 스코어 4 — 크몽 AI 음악 제작 대행: 대행 예외(b)로 라이선스 리스크 실질 해소 + 한국어 지원 + 노트북급 실행으로 실행비 절감. 상태: 관찰(상세 해부 후속)
- 후속: ① 커뮤니티 라이선스 AUP·후반부 조항 정독 ② VRAM/노트북 실측 ③ 크몽 음악 카테고리 수요 실측

## 런151 v5 수요 게이트 (2026-12-20 17:0x KST)

- DataLab 92일 일간 (2026-09-19~12-19, hashKey N_5a992178eead8c3ecdd4277507fad703): 대행 의뢰군 12어 평균 0.03 (92일 중 3일만 0 아님) vs 대조군 웹제작 41.68 → 0.07%. 양성대조 자장가 74.72·동요 50.94로 측정 정상.
- 판정: 파생 각도 'AI 음악 제작 대행' 탈락 유지, 스코어 4 관찰 유지. 후속: AUP 정독, VRAM 실측, 크몽 음악 카테고리 수요 실측.
