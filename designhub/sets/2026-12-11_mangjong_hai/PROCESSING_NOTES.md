# 망종 세트 가공 노트 — 2026-12-11 제작분 (2026-12-09 저녁 처리)

- 원본: `20261211_mangjong_hai_30_zmlw.zip` (26.3MB, 2026-12-08 23:30 도착)
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-11_mangjong.md` — 장면 20개 + 소품 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) — 하이 투명 PNG를 입력으로 가공. v4.4의 JPG 임계값 배경 제거 단계 없음.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩(여백 73px, p_bamboo_hug_pillow만 확대 후 112px), 120dpi, 양변 700~9,800px
  - 파일명 변경 없음: 장면 mj_*·소품 p_*가 선정 목록 표기와 이미 일치. 기존 532개 파일명과 대조해 겹침 0건. 달력은 p_mangjong_calendar로 확정.

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.
- 요소명 수정 없음 — 하이 초안 요소명 40개가 목록 원문과 전부 일치.
- 죽부인은 p_bamboo_hug_pillow(대나무 죽부인)로 납품됨.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 700×1400 ~ 1186×1186, 양변 모두 700~9,800px 이내.
- 여백(패딩) 73px 전수(p_bamboo_hug_pillow만 Lanczos 확대 후 112px).
- p_bamboo_hug_pillow만 Lanczos 확대(원본 1040×308 → 최소 변 700px 맞춤, 1400×700... 실제로는 1400×700 비율 유지, 최소 변 700).
- 반투명 밝은 픽셀(프린지 지표): 가공 후 최대 9,004개(mj_grandpa_wheat_threshing, 밀 타작 흩날리는 낟알 가장자리 AA 수준). 곡우 가공본(최대 22,653)보다 낮음.
- 흰 불투명 픽셀 0인 항목 없음(밀가루 자루·모기장 흰 망사·오미자차·달력 등 흰 오브젝트 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 8종 확대)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음.
- 확대 검수 8종(mj_grandpa_wheat_threshing, mj_grandpa_mosquito_coil, mj_grandpa_porch_nap, p_flour_sack, p_omija_tea, p_mosquito_net, mj_grandma_kneading_dough, p_kalguksu_bowl) 모두 양호. 흰 오브젝트 가장자리는 안티앨리어싱 수준.
- 장면 한 덩어리 유지 확인: 밀 타작·논 물 대기·장마비 창가 장면 분리 없음.
- 달력(p_mangjong_calendar): 숫자·글자 없는 빈 칸 확인(밀 이삭·새싹 모티프만 있음).
- 문제 항목·재가공: 없음(0건).

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 키워드 12개씩 통일('3D클레이' → '3D','클레이' 분리, '6월5일'·'절기' 추가, 중복 제거, 마침표 없음).
- 달력 행은 초안 키워드가 7개뿐이라 '여름'·'6월'·'한국'을 추가해 12개로 맞춤.

## 툴디용 (tooldi/)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭 40개, 긴 변 1,052px 이상, 120dpi, 10MB 이하(최대 1,038KB).
- 업로드 대기: 대기열 순서상 곡우 나머지 30개 → 소만 나머지 10개 → 입하 40개 다음 차례.
