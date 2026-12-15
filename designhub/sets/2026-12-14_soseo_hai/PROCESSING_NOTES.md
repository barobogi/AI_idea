# 소서 세트 가공 노트 — 2026-12-14 제작분 (2026-12-12 저녁 처리)

- 원본: 하이 납품 GitHub AI_idea PR #658 `Hi_Muse/2026-12-12/` 20261214_soseo_hai_part1~3.zip (합 25.9MB, PR OPEN 상태 — 브랜치 hi-muse-delivery-20261212 raw URL로 내려받음)
- 알림 메일: 오늘 하이 알림 메일 없음(Gmail 확인 — 17:47 채널 점검 기준 새 하이 메일 없음). PR #658 납품 노트 항목1_소서40_결과.md로 대조.
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-14_soseo.md` — 장면 20개 + 소품 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) — 하이 투명 PNG를 입력으로 가공. v4.4의 JPG 임계값 배경 제거 단계 없음.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩(여백 73px), 120dpi, 양변 700~9,800px
  - 파일명 변경 1건: p_raincoat.png → p_raincoat_soseo.png (우수 세트 p_raincoat.png와 파일명 충돌 회피 — 12/03 우수 세트 이미 제출 예정 업로드됨).

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 728×1186 ~ 1186×1186, 양변 모두 700~9,800px 이내.
- 여백(패딩) 73px 전수. 확대 0건.
- 반투명 밝은 픽셀(프린지 지표): 가공 후 최대 10,278개(ss_couple_moonlight_walk). 웨딩 가공본(최대 10,837)과 비슷한 수준.
- 흰 불투명 픽셀 0인 항목 없음(얼음주머니·비치타월 흰 줄무늬·우비 흰 후드·물안경 흰 렌즈·인삼 흰 뿌리 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 8종 확대)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음.
- 확대 검수 8종(ss_couple_moonlight_walk, ss_kids_fountain, p_ginseng_root, ss_kids_puddle_raincoat, p_ice_pack, p_beach_towel, p_raincoat_soseo, ss_family_night_market) 모두 양호. 흰 오브젝트 가장자리는 안티앨리어싱 수준.
- 경미 사항: ss_family_night_market은 밤하늘 배경이 장면에 포함돼 가장자리가 사각형에 가까움(하이 README 명시, 장면 자체의 배경). 인삼 잔뿌리 끝은 확대 시 약간 거칠 수 있음(하이 README 명시, AA 수준).
- 장면 한 덩어리 유지 확인: 삼계탕 가족·수영장 다이빙·야시장·분수 물놀이 장면 분리 없음.
- 얇은 부분 보호: 인삼 잔뿌리·물안경 끈·모기채 그물·캠핑 랜턴 손잡이·요트 돛대·우비 끈 보존.

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 키워드 12개씩 통일(초안 5개 + '3D','클레이','소서','24절기' + 소재별 3개, 중복 제거, 마침표 없음; 초안에 '소서'가 이미 있는 행은 대체 키워드 1개 추가해 12개 맞춤).

## 툴디용 (tooldi/)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭 40개, 긴 변 1,052px 이상, 120dpi, 10MB 이하(최대 1,120KB).
- 업로드 대기: 툴디 심사 대기 30/30 상한 가득(2026-12-12 17:47 확인)이라 오늘 업로드 안 함. 대기열 순서상 입하 나머지 20개 → 망종 40개 → 웨딩 40개 → 하지 40개 → 소서 40개 차례.
