# 청명 세트 가공 결과 (2026-12-05 저녁 사이클)

- 방법: v4.4 (배경 임계값 min>=252·sat<=10 + 9x9 닫힘 + 40px 미만 노이즈 제거 + 흰 프린지 디컨태미네이션(밝은 픽셀만, alpha>=0.35) + 7% 여백 패딩, 120dpi)
- 스크립트: sets/20261207_cheongmyeong_hai/process_v4.py
- QC: 어두운 배경 콘택트 시트 40개 전수 육안 검수 통과(contact_dark.png). 여백 57-99px. 반투명 밝은 픽셀 최대 23,365개(cm_cat_laundry, 흰 고양이 가장자리 정당한 AA 수준 — 삼일절 24,739개 선례 범위 내).
- 마스크 적정성 12종 확인(mask_check.png): 복숭아꽃 가지·꽃다지(흰꽃)·팬지·쑥 한 단·두릅전·앵두 접시·청명 달력(크림색 칸 보존)·나무 이름표·복숭아꽃 소녀·배꽃 커플(흰 배꽃 보존)·꽃무늬 양산·버들가지 — 오브젝트 먹힘 없음. 양산·이름표 안쪽 구멍은 의도대로 투명.
- 100% 줌 검수 3종(zoom_check.png): 반투명 밝은 픽셀 최다 3종(cm_cat_laundry·cm_girl_peach_blossom·cm_cat_oriole) 가장자리 흰 프린지 없음 확인.
- 규격: 양변 700-9,800px 범위 내 전원 (최소 변 783px, 최대 1,608px) — 확대 보정 불필요. 파일명 변경 없음.
- 툴디용 버전: tooldi/ 타이트 크롭 40개 (피사체 바운딩박스 + 6px 여백, 긴 변 1,000px 이상, 120dpi, 최대 1.6MB).
- 메타데이터: metadata_miricanvas.csv 40행 (공식 양식, 키워드 특수문자 없음).
- Git: processed/ 40 PNG + tooldi/ 40 PNG + out/ 40 JPG + metadata_miricanvas.csv + process_report.json + tooldi_report.json + process_v4.py + make_contact.py + mask_check.py + make_tooldi.py + 검수 시트·노트 보관 (AI_idea Draft PR, 아래 STORAGE_NOTE 참조).
- 사이트 업로드: 저녁 사이클 브라우저 작업에서 진행 (아래 기록 시 갱신).
- 툴디: 심사 대기 상한 30건 상태 확인 후 업로드 여부 결정 (아래 기록 시 갱신).
