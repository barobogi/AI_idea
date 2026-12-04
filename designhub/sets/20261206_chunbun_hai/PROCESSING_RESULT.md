# 춘분 세트 가공 결과 (2026-12-04 저녁 사이클)

- 방법: v4.4 (배경 임계값 min>=252·sat<=10 + 9x9 닫힘 + 40px 미만 노이즈 제거 + 흰 프린지 디컨태미네이션(밝은 픽셀만, alpha>=0.35) + 7% 여백 패딩, 120dpi)
- 스크립트: sets/20261206_chunbun_hai/process_v4.py
- QC: 어두운 배경 콘택트 시트 40개 전수 육안 검수 통과(contact_dark.png). 여백 61-97px. 반투명 밝은 픽셀 최대 16,597개(cb_grandma_flower, 흰 한복 가장자리 정당한 AA 수준 — 삼일절 24,739개 선례 범위 내).
- 마스크 적정성 12종 확인(mask_check.png): 달걀·라일락·프리지아·히아신스·일출·꽃 가랜드(흰 천 보존)·춘분 달력·꽃 왕관·꽃 리스·딸기 케이크(크림 보존)·달걀 세우는 소년·가족 소풍 — 오브젝트 먹힘 없음. 왕관·리스 안쪽 구멍은 의도대로 투명.
- 흰 오브젝트 보존: 달걀 전체·가랜드 흰 천·달력 크림색 칸·케이크 크림 — 모두 온전.
- 규격 보정 2건: p_garden_shovel 546×1059 → 700×1358, p_strawberry_milk 689×1386 → 700×1408 (Lanczos 확대, 양변 700px 이상 맞춤).
- 파일명 변경 1건: p_calendar → p_chunbun_calendar (우수 세트와 fileName 중복 방지).
- 툴디용 버전: tooldi/ 타이트 크롭 40개 (피사체 바운딩박스 + 6px 여백, 긴 변 1,000px 이상, 120dpi). 그날 한도 30개라 30개 먼저 업로드하고 나머지 10개는 다음날 이어 올린다.
- 메타데이터: metadata_miricanvas.csv 40행 (공식 양식, 키워드 특수문자 없음).
- Git: processed/ 40 PNG + tooldi/ 40 PNG + metadata_miricanvas.csv + process_report.json + tooldi_report.json + process_v4.py 보관 (PR 번호는 상태 파일 참조).
- 사이트 업로드: 저녁 사이클 브라우저 작업에서 진행 (제출 예정 업로드 + CSV + AI 생성 표시, 툴디 30개 업로드).
