# 소만 세트 가공 노트 — 2026-12-10 제작분 (2026-12-08 저녁 처리)

- 원본: `20261210_soman_hai_25_f3mb.zip` (25.8MB, 2026-12-08 00:01 도착)
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-10_soman.md` — 장면 sm_* 20개 + 소품 p_* 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) — **납품 형태 변화**: 이번 zip에는 흰 배경 JPG(out_white)가 없고 투명 PNG 40개 + metadata.csv 초안만 들어 있음.
  v4.4의 JPG 임계값 배경 제거 단계를 건너뛰고 하이 투명 PNG를 입력으로 가공.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩, 120dpi, 양변 700~9,800px

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.
- 파일명 중복 검사: 기존 12개 세트 metadata_miricanvas.csv 412개 파일명과 대조, 겹침 0건. 달력은 p_soman_calendar로 확정.
- 요소명 1건 수정: sm_farmer_barley는 하이 초안 '보리 베는 농부' → 목록 원문 '황금 보리밭에서 보리 베는 농부'.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 700×1456 ~ 1186×1186, 양변 모두 700~9,800px 이내.
- 여백(패딩) 73px 전수(p_hollyhock만 확대 후 89px).
- p_hollyhock만 Lanczos 확대(원본 폭 424px → 최소 변 700px 맞춤, 700×1456).
- 반투명 밝은 픽셀(프린지 지표): 가공 전 중앙값 9,025개 → 가공 후 대부분 1,000개 미만, 최대 9,514개(sm_grandpa_threshing, 흰 옷·수염 가장자리 AA 수준). 곡우 가공본(최대 22,653·중앙값 9,969)보다 낮음.
- 흰 불투명 픽셀 0인 항목 없음(백합·붓꽃 흰 꽃잎, 수정과 얼음·잣, 마늘, 토끼 등 흰 오브젝트 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 8종 확대)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음.
- 확대 검수 8종(sm_grandpa_threshing, p_lily, p_hydrangea, p_sujeonggwa, p_teachers_day_card, sm_rabbit_lily, p_garlic_plate, p_hollyhock): 모두 양호. 흰 오브젝트 가장자리는 안티앨리어싱 수준.
- 장면 한 덩어리 유지 확인: 보리 베기·타작·소나기 놀이 장면 분리 없음.
- 달력(p_soman_calendar): 숫자·글자 없는 빈 칸 확인.
- 문제 항목·재가공: 없음(0건).

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 하이 초안 출발점 + 보완: 키워드 12개씩 통일, 날짜 키워드 '5월21일' 추가, '3D클레이' → '3D','클레이' 분리, 중복 키워드 제거, 마침표 없음.
- 요소명은 목록 한글 소재명과 40/40 일치.

## 툴디용 (tooldi/ 40개, tooldi_report.json)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭. 여백 전수 6px, 긴 변 최소 1,052px, 최대 용량 1,055KB(10MB 이하).

## 산출물
- processed/ 40 PNG, tooldi/ 40 PNG, metadata_miricanvas.csv, process_report.json, tooldi_report.json
- process_v4t.py / make_tooldi.py / make_contact.py
- contact_dark.png, zoom_check.png, PROCESSING_NOTES.md, 수정내역.txt
- 원본 zip(20261210_soman_hai_25_f3mb.zip), metadata.csv 초안 보관

## 남은 작업 (부모 담당)
- 디자인허브 제출 예정 업로드 + 심사 자리 나면 제출
- 툴디 업로드(하루 30개 한도 — 40개 중 30개 먼저, 나머지 다음날)
- Git 보관(AI_idea designhub/sets/20261210_soman_hai/) + designhub_state.json 갱신
- Drive 최종본 보관 + 이력관리 대장 기록

## 참고 — 입하 세트 보류 상태
- 입하 zip(20261209_ipha_hai_19_6cry.zip, 40개)은 2026-12-07 저녁 압축 해제 exec 실행 위험 검사 실패로 가공·업로드·Git·Drive가 보류 중이며 사용자 확인 대기. 이번 회차에서도 입하 세트는 건드리지 않음.
