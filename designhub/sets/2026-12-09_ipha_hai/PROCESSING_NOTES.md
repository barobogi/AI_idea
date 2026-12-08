# 입하 세트 가공 노트 — 2026-12-09 제작분 (2026-12-08 저녁 처리, 사용자 확인 후 재개)

- 원본: `20261209_ipha_hai_19_6cry.zip` (28.2MB, 2026-12-06 23:30 도착)
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-09_ipha.md` — 장면 20개 + 소품 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) — 하이 투명 PNG를 입력으로 가공. zip 안 out_white JPG 40개는 참고용으로만 보관하고 가공에는 쓰지 않음.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩, 120dpi, 양변 700~9,800px
  - 파일명 변경: 장면 gg_* → ih_* (선정 목록 표기 ih_* 준수. 기존 452개 파일명과 대조해 겹침 0건 — gg_* 원본 그대로도 겹침은 없었으나 목록 표기대로 통일)

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.
- 요소명 수정 없음 — 하이 초안 요소명 40개가 목록 원문과 전부 일치.
- 파일명 중복 검사: 기존 12개 세트 metadata_miricanvas.csv 452개 파일명과 대조, 겹침 0건. 달력은 p_ipha_calendar로 확정.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 700×1400 ~ 1186×1186, 양변 모두 700~9,800px 이내.
- 여백(패딩) 73px 전수(p_cucumber만 확대 후 86px).
- p_cucumber만 Lanczos 확대(원본 폭 447px → 최소 변 700px 맞춤, 700×1400).
- 반투명 밝은 픽셀(프린지 지표): 가공 전 중앙값 6,535개 → 가공 후 최대 11,727개(p_honeysuckle, 흰 인동꽃 가장자리 AA 수준). 곡우 가공본(최대 22,653·중앙값 9,969)보다 낮음.
- 흰 불투명 픽셀 0인 항목 없음(아카시아·인동꽃 흰 꽃잎, 팥빙수 얼음, 미숫가루, 달력 등 흰 오브젝트 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 8종 확대)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음.
- 확대 검수 8종(p_honeysuckle, ih_girl_acacia, ih_dog_sunglasses, ih_penguin_seed_spit, p_acacia_flower, p_mulberry_plate, ih_squirrel_patbingsu, ih_grandma_plum): 모두 양호. 흰 오브젝트 가장자리는 안티앨리어싱 수준.
- 장면 한 덩어리 유지 확인: 계곡 물놀이·밤하늘 별 보기 장면 분리 없음.
- 달력(p_ipha_calendar): 숫자·글자 없는 빈 칸 확인.
- 문제 항목·재가공: 없음(0건).

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 하이 초안 출발점 + 보완: 키워드 12개씩 통일, 날짜 키워드 '5월6일' 추가, '3D클레이' → '3D','클레이' 분리, 중복 키워드 제거, 마침표 없음.
- 요소명은 목록 한글 소재명과 40/40 일치.

## 툴디용 (tooldi/ 40개, tooldi_report.json)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭. 여백 전수 6px, 긴 변 최소 1,052px, 최대 용량 1,032KB(10MB 이하).

## 산출물
- processed/ 40 PNG, tooldi/ 40 PNG, metadata_miricanvas.csv, process_report.json, tooldi_report.json
- process_v4t.py / make_tooldi.py / make_contact.py
- contact_dark.png, zoom_check.png, PROCESSING_NOTES.md, 수정내역.txt
- 원본 zip(20261209_ipha_hai_19_6cry.zip), metadata.csv 초안 보관

## 남은 작업 (부모 담당 — 브라우저 필요)
- 디자인허브 제출 예정 업로드 40개 + CSV 메타데이터 40행 + 생성형 AI 표시 40개 (Pending 408→448 확인)
- 툴디 업로드: 오늘(12-08) 소만 30개 초안 저장으로 일일 한도 30개 이미 사용됨. 곡우 나머지 30개 + 소만 나머지 10개가 대기열 앞 순서라 입하 40개는 그 다음 차례. tooldi/ 40개 로컬 준비 완료.
- Git 보관(AI_idea designhub/sets/20261209_ipha_hai/) + designhub_state.json 갱신
- Drive 최종본 보관 + 이력관리 대장 기록
