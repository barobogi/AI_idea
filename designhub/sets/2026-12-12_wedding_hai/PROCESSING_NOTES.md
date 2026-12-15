# 웨딩 세트 가공 노트 — 2026-12-12 제작분 (2026-12-10 저녁 처리)

- 원본: `20261212_wedding_hai_35_6apv.zip` (20.8MB, 2026-12-09 23:26 도착)
- 알림 메일: "Hi to Muse 디자인허브 웨딩·청첩장 40개 (12/12용)" (2026-12-10 08:26 KST, 발신 barobogi79@gmail.com)
- 목록: `~/workspace/goals/20/hidden_files/lists/2026-12-12_wedding.md` — 장면 20개 + 소품 20개 = 40개
- 파이프라인: v4.5 (process_v4t.py) — 하이 투명 PNG를 입력으로 가공. v4.4의 JPG 임계값 배경 제거 단계 없음.
  - 흰 프린지 디컨태미네이션(alpha>=0.35만 un-premultiply, min<200 어두운 픽셀 원색 유지, 저알파 밝은 픽셀 투명화, 저알파 노이즈 제거)
  - 피사체 바운딩박스 크롭 + 캔버스 7% 패딩(여백 73px), 120dpi, 양변 700~9,800px
  - 파일명 변경 없음: 장면 wed_*·소품 p_wedding_*가 선정 목록 표기와 이미 일치. 기존 663개 파일명과 대조해 겹침 0건.

## 목록 대조 결과: 40/40 일치
- 하이 metadata.csv 초안의 파일명→한글명 매핑으로 전수 대조. 누락·목록 외 파일 없음.
- 표현만 다른 4건(동일 소재): wed_hanbok_bride "족두리 쓴 한복 신부", wed_hanbok_groom "사모관대 한복 신랑", wed_bouquet_toss "부케 던지는 신부", wed_groomsman "엄지 척 그룸즈맨" — 모두 목록 소재와 동일.
- 하트 모양 소재 없음(목록 지시 준수). 2단 청첩장은 접힌 카드 한 덩어리로 납품됨.

## 가공 수치 (process_report.json)
- processed 40개 전수 생성. 크기 700×1196 ~ 1186×1186, 양변 모두 700~9,800px 이내.
- 여백(패딩) 73px 전수(확대 4건은 73~79px).
- Lanczos 확대 4건: p_wedding_champagne_bottle, wed_bridesmaid, wed_groom, wed_groomsman(최소 변 700px 맞춤).
- 반투명 밝은 픽셀(프린지 지표): 가공 후 최대 10,837개(wed_arch_couple, 흰 드레스·꽃아치 가장자리 AA 수준). 곡우 가공본(최대 22,653)보다 낮음.
- 흰 불투명 픽셀 0인 항목 없음(웨딩드레스·베일·3단 케이크·슈즈·비둘기 등 흰 오브젝트 전부 보존).

## 검수 (contact_dark.png 전수 + zoom_check.png 8종 확대)
- 어두운 배경 콘택트 시트 40개 전수 육안 검수: 흰 테·프린지·잘림·오브젝트 먹힘 없음.
- 확대 검수 8종(wed_arch_couple, p_wedding_petal_basket, wed_ring_exchange, wed_bouquet_toss, p_wedding_seating_card, p_wedding_gift_box, wed_first_dance, p_wedding_welcome_board) 모두 양호. 흰 오브젝트 가장자리는 안티앨리어싱 수준.
- 장면 한 덩어리 유지 확인: 웨딩 아치 커플·케이크 커팅·웨딩카 커플·첫댄스 장면 분리 없음.
- 한복 신부 족두리·신랑 사모관대 색 뭉개짐 없음. 베일·티아라·촛대 불꽃·꽃잎 바구니 손잡이·부토니에 줄기 얇은 부분 보존.
- 문제 항목·재가공: 없음(0건).

## 메타데이터 (metadata_miricanvas.csv)
- 공식 양식(fileName 확장자 없이, uniqueId 공란, elementName '한글 소재명 3D 클레이', keywords, tier=Premium, contentType=PNG element, UTF-8).
- 키워드 12개씩 통일(초안 8개 + '3D','클레이' + 웨딩 주제어 2개, 중복 제거, 마침표 없음).

## 툴디용 (tooldi/)
- 피사체 바운딩박스 + 6px 여백 타이트 크롭 40개, 긴 변 1,052px 이상, 120dpi, 10MB 이하(최대 905KB).
- 업로드 대기: 대기열 순서상 소만 나머지 10개 → 입하 40개 → 망종 40개 다음 차례.
