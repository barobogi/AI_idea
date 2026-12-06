# 곡우 세트 가공 노트 — 2026-12-08 제작분 (2026-12-06 처리)

- 원본: `20261208_gogu_hai_8_bk3v.zip` (29.9MB, 2026-12-05 23:25 도착, Gmail 완료 알림 'Hi to Muse 디자인허브 곡우 40개' 2026-12-06 08:25)
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-08_gogu.md` — 장면 gg_* 20개 + 소품 p_* 20개 = 40개
- 파이프라인: v4.4 (process_v4.py, 청명 세트에서 BASE만 교체) — out_white JPG 원본 사용, 하이 상단 투명 PNG는 교차 확인용만 사용
  - 배경 임계값 min>=252·채도<=10 + 9x9 닫힘 + 40px 미만 전경 노이즈 제거 + 흰 프린지 디컨태미네이션(alpha>=0.35만, min<200 어두운 픽셀 원색 유지) + 캔버스 7% 패딩, 120dpi, 양변 700~9,800px

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.
- 파일명 중복 검사: 기존 12개 세트 metadata_miricanvas.csv 372개 파일명과 대조, 겹침 0건. 달력은 p_gogu_calendar로 확정(춘분·청명 달력과 구분).
- 작약꽃 안은 토끼(gg_rabbit_peony)와 모란꽃 안은 강아지(gg_dog_peony)는 파일명이 달라 구분됨.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 744×1368 ~ 1569×1153, 양변 모두 700~9,800px 이내.
- 여백(패딩) 56~96px. 70px 미만 7개(p_bamboo_teacup 56, p_tea_dasik 56, p_seed_potato 58, p_tea_leaves 65, p_snack_basket 67, p_gogu_calendar 68, p_barley_rice_bowl 63)는 작은 소품이라 7% 패딩 절대값이 작아진 것으로, 청명(최소 57px)·우수(최소 54px) 등 이전 세트와 같은 패턴임.
- 반투명 밝은 픽셀(프린지 지표) 최대 22,653(gg_girl_wisteria), 중앙값 9,969 — 청명(최대 23,365·중앙값 11,404)과 동등 이하.
- 흰 불투명 픽셀 0인 항목 없음(백로·왜가리·찻잎·밀짚모자·달력 등 흰 오브젝트 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 8종 확대 + mask_check.png 12종)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음.
- 확대 검수 8종(gg_egret_paddy 백로 깃털, p_heron 목·다리, p_tea_dasik 접시 테, p_barley_rice_bowl 흰쌀, p_gogu_calendar 상단 링, p_straw_hat 챙, gg_girl_wisteria 꽃송이, p_apple_snail 더듬이): 모두 양호. p_heron 볏 가장자리 2배 확대 시 미세한 흰 스펙클이 보이나 안티앨리어싱 수준으로 정상 범위.
- 마스크 적정성 12종(제거 배경 적색 오버레이): 오브젝트 내부에 적색 침범 없음. 얇은 부분(등나무꽃 줄기·보리 까끄라기·우렁이 더듬이·왜가리 다리·모종 뿌리) 보존 확인.
- 하이 참고 PNG와 bbox 정렬 마스크 IoU 평균 0.961, 최소 0.899(p_snack_basket) — 내용 손실 없음.
- 장면 한 덩어리 유지 확인: 못자리(gg_farmer_seedbed)·모내기 가족(gg_family_planting)·대나무 숲 커플(gg_couple_bamboo_walk)·물레방아(gg_boy_waterwheel) 분리 없음.
- 달력(p_gogu_calendar): 숫자·글자 없는 빈 칸 확인.
- 문제 항목·재가공: 없음(0건).

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 하이 초안 출발점 + 보완: 키워드 12개씩 통일, 날짜 키워드 '4월20일' 추가, '3D클레이' → '3D','클레이' 분리, 중복 키워드 제거.
- 수정한 키워드: p_apple_snail '곤충'은 오기라 '민물','논생물'로 교체. p_bamboo_teacup '찻잔세트'(단품과 불일치) → '녹차'로 교체. gg_girl_tea_rain 중복 '곡우' 제거 후 '빗방울' 추가.
- 요소명은 목록 한글 소재명과 40/40 일치.

## 툴디용 (tooldi/ 40개, tooldi_report.json)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭. 여백 전수 6px, 긴 변 최소 1,000px, 최대 용량 1,607KB(10MB 이하).
- 긴 변 1,000px 미만 7개(p_bamboo_teacup, p_barley_rice_bowl, p_gogu_calendar, p_seed_potato, p_snack_basket, p_tea_dasik, p_tea_leaves)는 Lanczos 확대로 1,000px 맞춤.

## 산출물
- processed/ 40 PNG, tooldi/ 40 PNG, metadata_miricanvas.csv, process_report.json, tooldi_report.json
- process_v4.py / make_tooldi.py / make_contact.py / mask_check.py (곡우 적용본)
- contact_dark.png, mask_check.png, zoom_check.png, PROCESSING_NOTES.md, 수정내역.txt
- 원본 zip(20261208_gogu_hai_8_bk3v.zip), 하이 납품 폴더(20261208_gogu_hai/), metadata.csv 초안, README.txt 보관
- out/ 원본 JPG 40개 보관

## 남은 작업 (부모 담당)
- 디자인허브 제출 예정 업로드 + 심사 자리 나면 제출
- 툴디 업로드(하루 30개 한도 — 40개 중 30개 먼저, 나머지 다음날)
- Git 보관(AI_idea designhub/sets/20261208_gogu_hai/) + designhub_state.json 갱신
- Drive 최종본 보관 + 이력관리 대장 기록
