# 대서 세트 가공 노트 — 2026-12-15 제작분 (2026-12-13 처리)

- 원본: 하이 납품 GitHub AI_idea PR #694 `Hi_Muse/2026-12-13/` 20261215_daeseo_hai_part1~4.zip (PR OPEN 상태 — 브랜치 hi-muse-delivery-20261213 raw URL로 내려받음)
- 알림 메일: 별도 확인 없이 PR #694 납품 노트 항목1_대서40_결과.md + 항목1_추가1_에이전트활용2_어두운배경_점검.md로 대조.
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-15_daeseo.md` — 장면 20개 + 소품 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) — 하이 투명 PNG를 입력으로 가공. v4.4의 JPG 임계값 배경 제거 단계 없음.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩(여백 73px), 120dpi, 양변 700~9,800px
  - 파일명 변경 0건: 기존 세트와 파일명 충돌 없음(전수 대조 확인).

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 700×1326 ~ 1186×1186, 양변 모두 700~9,800px 이내.
- 여백(패딩) 73px 전수. 확대 1건(p_zucchini, 원본 짧은 변 480px → 700px).
- 반투명 밝은 픽셀(프린지 지표): 가공 후 최대 11,523개(ds_boy_waterski). 소서 가공본(최대 10,278)과 비슷한 수준.
- 흰 불투명 픽셀 0인 항목 없음(오리백숙 맑은 국물·전복죽 흰 쌀·동치미 맑은 국물·무화과 연한 속살·유자 노란 껍질 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 14종 확대)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음. 통과 40/40.
- 확대 검수 14종(p_duck_soup, p_jeonbok_porridge, p_dongchimi_bowl, p_fig, p_yuja, ds_girl_snorkeling, ds_couple_kayak, ds_boy_surfing, ds_boy_waterski, ds_girl_paddleboard, ds_boy_meteor_shower, ds_couple_fireworks, ds_family_outdoor_movie, p_zucchini) 모두 양호. 흰 오브젝트 가장자리는 안티앨리어싱 수준.
- 경미 사항: ds_couple_fireworks·ds_boy_meteor_shower·ds_family_outdoor_movie는 밤하늘 배경이 장면에 포함돼 가장자리가 사각형에 가까움(하이 README 명시, 장면 자체의 배경).
- 장면 한 덩어리 유지 확인: 서핑·스노클링·카약·바나나보트·수상스키·패들보드 장면 분리 없음.
- 얇은 부분 보호: 스노클링 호흡관·카약 노·수상스키 줄·패들보드 노·유성우 궤적·능소화 줄기·채송화 줄기 보존.

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 키워드 12개씩 통일(초안 5개 + '3D','클레이','대서','24절기' + 소재별 3개, 중복 제거, 마침표 없음; 초안 키워드와 겹치는 소재별 키워드는 대체 키워드로 12개 맞춤).

## 툴디용 (tooldi/)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭 40개, 긴 변 1,052px 이상, 120dpi, 10MB 이하(최대 1,127KB).
- 업로드 대기: 툴디 심사 대기 30/30 상한 가득(2026-12-12 17:47 확인)이라 오늘 업로드 안 함. 대기열 순서상 입하 나머지 20개 → 망종 40개 → 웨딩 40개 → 하지 40개 → 소서 40개 → 대서 40개 차례.

## 제출
- 디자인허브 심사 대기 20/20 가득 차 있어 오늘 제출 안 함. 제출 예정(Pending) 588 + 40 = 628개.
