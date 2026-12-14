# 입추 세트 가공 노트 — 2026-12-16 제작분 (2026-12-14 처리)

- 원본: 하이 납품 20261216_ipchu_hai_part1~4.zip (합치면 20261216_ipchu_hai/ 폴더: 투명 PNG 40개 + metadata.csv 초안 + README.txt)
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-16_ipchu.md` — 장면 20개 + 소품 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) + 투명-검정 수정. 하이 투명 PNG를 입력으로 가공.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩(여백 67px), 120dpi, 양변 700~9,800px
  - **중요 수정**: 대서 process_v4t.py는 모든 어두운 픽셀의 알파를 1로 강제하는데, 하이 투명 픽셀은 RGBA(0,0,0,0)이라 배경 전체가 검은 불투명이 됨(대서 가공본에서 직접 확인: 내부 배경 픽셀 [0,0,0,255]). 입추는 원래 알파 > 0.08인 어두운 픽셀에만 강제해 투명 배경을 유지함. 대서 이전 세트 가공본·툴디본도 같은 검은 배경 상태인지 별도 확인·재가공 필요.
  - 파일명 변경 1건: p_hiking_backpack → p_ipchu_hiking_backpack (청명 세트 p_hiking_backpack과 충돌, CSV 일괄 등록 실패 방지). 원본(out/)은 원래 이름 유지.

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. ic_* 20 + p_* 20, p_ipchu_calendar 포함. 누락·목록 외 파일 없음.
- 규격 전수 확인: RGBA 투명 PNG, 120dpi(119.99), 긴 변 1,040px 전수.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 723×1092 ~ 1094×1093, 양변 모두 700~9,800px 이내.
- 여백(패딩) 67px 전수. 확대 0건.
- 반투명 밝은 픽셀(프린지 지표): 가공 후 최대 10,849개(ic_girl_grasshopper). 대서 가공본(최대 11,523)과 비슷한 수준.
- 흰 불투명 픽셀 0인 항목 없음(밀전병 접시·들국화 흰 꽃잎·은하수 모빌 흰 별·풋사과·햇배 전부 보존).

## 검수 (contact_dark.png 남색 배경 전수 + zoom_check.png 16종 확대)
- 어두운 남색 배경 콘택트 시트 40개 전수 육안 검수: 잘림·오브젝트 먹힘·글자·숫자 없음. 통과 40/40 (조건부: 아래 경미 사항).
- 확대 검수 16종(p_flour_pancake_plate, p_wild_chrysanthemum, p_galaxy_mobile, p_green_apple, p_new_pear, ic_boy_morning_dew, ic_gyeonwoo_jiknyeo_bridge, ic_family_first_autumn_hike, ic_couple_sunset_rice_path, p_rice_ear, p_cricket, p_katydid, p_cosmos_flower, p_grass_whistle, p_ipchu_calendar, ic_girl_grasshopper) 양호. 흰·연한 오브젝트 보존, 달력 칸만 있고 숫자·글자 없음.
- 경미 사항: p_rice_ear·p_cricket·ic_girl_grasshopper 등 얇은 부분 가장자리에 얇은 흰 점선 프린지가 확대 시 보임(대서 확대본과 비슷한 안티앨리어싱 수준, 재가공 안 함).
- 장면 한 덩어리 유지 확인: 오작교·가을 첫 등산·저녁노을 논길·체크 담요 별보기 장면 분리 없음. 칠석 견우·직녀·까치 겹침 없음.
- 얇은 부분 보호: 벼 이삭 까끄라기·풀피리·배낭 끈·귀뚜라미 더듬이·여치 다리·코스모스 줄기·들국화 줄기 보존.

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 키워드 12개씩 통일(초안 5개 + '3D','클레이','입추','24절기' + 소재별 키워드, 중복 제거, 마침표 없음).

## 툴디용 (ipchu_tooldi/)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭 40개, 긴 변 1,052px, 120dpi, 10MB 이하(최대 1,385KB).
- 업로드 대기: 툴디 심사 대기 상한이 차 있어 오늘 업로드 안 함(로컬 준비만).

## 제출
- 디자인허브 사이트 제출 예정 업로드는 브라우저 작업이라 이번 처리에서 하지 않음. 업로드 준비 완료(가공본 40 + 메타데이터 40행). 현재 Pending 628 + 40 = 668 예상.
