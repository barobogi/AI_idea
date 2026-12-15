# 하지 세트 가공 노트 — 2026-12-13 제작분 (2026-12-11 저녁 처리)

- 원본: 하이 납품 GitHub AI_idea PR #614 `Hi_Muse/deliveries/2026-12-11/` 20261213_haji_hai_part1~3.zip (합 24.5MB, 2026-12-11 09:08 KST 생성)
- 알림 메일: 오늘 하이 알림 메일 없음(Gmail 'Hi to Muse' 검색 — 12/10분 4건만 확인). PR #614 납품 노트 01_designhub_haji.md로 대조.
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-13_haji.md` — 장면 20개 + 소품 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) — 하이 투명 PNG를 입력으로 가공. v4.4의 JPG 임계값 배경 제거 단계 없음.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩(여백 73px), 120dpi, 양변 700~9,800px
  - 파일명 변경 없음: 장면 hj_*·소품 p_*가 선정 목록 표기와 이미 일치. 기존 598개 파일명과 대조해 겹침 0건.

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.
- 체리 접시는 하이가 p_cherry_dish.png로 변경해 납품(파일명 충돌 회피).

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 700×1230 ~ 1186×1186, 양변 모두 700~9,800px 이내.
- 여백(패딩) 73px 전수(확대 1건은 75px).
- Lanczos 확대 1건: hj_boy_feet_ice_water(최소 변 700px 맞춤).
- 반투명 밝은 픽셀(프린지 지표): 가공 후 최대 7,785개(hj_cat_electric_fan, 흰 고양이 털 AA 수준). 웨딩 가공본(최대 10,837)보다 낮음.
- 흰 불투명 픽셀 0인 항목 없음(단오부채·멜론·소라·달력 등 흰 오브젝트 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 8종 확대)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음.
- 확대 검수 8종(hj_cat_electric_fan, hj_duck_swim_ring, hj_boy_shadow_measure, p_swim_ring, p_ice_basket, p_sand_bucket_shovel, p_haji_calendar, hj_family_parasol) 모두 양호. 흰 오브젝트 가장자리는 안티앨리어싱 수준.
- 경미 사항 2건: hj_boy_shadow_measure 자 아래 그림자 약간 잔존(하이 README 명시), p_sand_bucket_shovel 손잡이 고리 안쪽 흰 반점 몇 개. 모두 재가공 없이 통과(기존 세트와 동일 수준).
- 장면 한 덩어리 유지 확인: 씨름·모래성·파라솔·일몰 가족 장면 분리 없음.
- 한복 없음. 단오부채 그림 색 뭉개짐 없음. 베일·티아라 해당 없음.

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 키워드 12개씩 통일(초안 5개 + '3D','클레이','하지','24절기' + 소재별 3개, 중복 제거, 마침표 없음).

## 툴디용 (tooldi/)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭 40개, 긴 변 1,052px 이상, 120dpi, 10MB 이하(최대 1,037KB).
- 업로드 대기: 툴디 심사 대기 30/30 상한 가득(2026-12-11 16:48 확인)이라 오늘 업로드 안 함. 대기열 순서상 소만 나머지 10개 → 입하 40개 → 망종 40개 → 웨딩 40개 다음 차례.
