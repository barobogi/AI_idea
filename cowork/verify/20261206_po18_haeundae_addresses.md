# 1204_PO_18: 부산 해운대 9곳 도로명주소 운영기관 공식 페이지 확인 표

- 배정: 만복, AI_idea PR #280 댓글 7410413287 (2026-12-04 20:40 KST)
- 대상: korea-3d-map-site b/26350/block.json 해운대구 9개 block (B12~B16, B18~B20, B28)
- 확인일: 2026-12-05 (전 항목 당일 실측)
- 방법: 운영기관 공식 페이지(부산교통공사 역 안내, 시설 공식 홈페이지)를 열어 화면에 적힌 주소 원문을 그대로 판독

## 확인 표

| block id | 장소 | 페이지에 적힌 주소 원문 | 주소가 바로 보이는 URL | 확인일 |
|---|---|---|---|---|
| 26350_B12 | 동백역 (2호선) | 부산광역시 해운대구 해운대로 지하 522 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 2호선·역명 동백 선택 후 [이동]) | 2026-12-05 |
| 26350_B13 | 반여농산물시장역 (4호선) | 부산광역시 해운대구 반송로 550 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 4호선·역명 반여농산물시장 선택 후 [이동]) | 2026-12-05 |
| 26350_B14 | 벡스코역 (2호선) | 부산광역시 해운대구 해운대로 지하 396 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 2호선·역명 벡스코 선택 후 [이동]) | 2026-12-05 |
| 26350_B15 | 석대역 (4호선) | 부산광역시 해운대구 석대천로 121 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 4호선·역명 석대 선택 후 [이동]) | 2026-12-05 |
| 26350_B16 | 센텀시티역 (2호선) | 부산광역시 해운대구 센텀남대로 지하 76 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 2호선·역명 센텀시티 선택 후 [이동]) | 2026-12-05 |
| 26350_B18 | 장산역 (2호선) | 부산광역시 해운대구 해운대로 지하 820 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 2호선·역명 장산 선택 후 [이동]) | 2026-12-05 |
| 26350_B19 | 중동역 (2호선) | 부산광역시 해운대구 해운대로 지하 730 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 2호선·역명 중동 선택 후 [이동]) | 2026-12-05 |
| 26350_B20 | 해운대역 (2호선) | 부산광역시 해운대구 해운대로 지하 626 | https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201 (호선 2호선·역명 해운대 선택 후 [이동]) | 2026-12-05 |
| 26350_B28 | 월석아트홀 | 해운대구 센텀서로 20, Busan, South Korea | https://www.facebook.com/knnarthall (페이지 Intro 란 표기) | 2026-12-05 |

## 판독 근거 비고

1. 부산교통공사(부산 도시철도 운영기관) 공식 홈페이지 이용안내 > 역 정보 > 기본정보
   (https://www.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201):
   호선·역명을 선택하고 [이동]을 누르면 해당 역의 전화번호·주소가 표시된다. 각 역의
   주소 원문은 페이지의 '주소' 항목에 적힌 문자열 그대로다. GET 파라미터로 역을 지정해
   주소가 바로 나오는 고정 URL은 없음을 실측으로 확인했다(파라미터 시도 시 미표시).
   같은 페이지에 전화번호도 함께 표기된다(동백 051-678-6204, 벡스코 051-678-6205,
   센텀시티 051-678-6206, 장산 051-678-6201, 중동 051-678-6202, 해운대 051-678-6203,
   반여농산물시장 051-678-6409, 석대 051-678-6410).
2. 월석아트홀(26350_B28): 운영사 KNN(부산경남민방)의 공식 홈페이지 '오시는 길'
   (https://www.knn.co.kr/about/map)에는 아트홀 주소가 아니라 KNN타워 주소 원문
   "48058 부산광역시 해운대구 센텀서로 30 KNN타워"만 적혀 있어 아트홀 주소 원문을
   그 페이지에서 직접 확인할 수 없다. 시설 공식 페이지는 페이스북
   (https://www.facebook.com/knnarthall)이며, 문화포털
   (https://www.culture.go.kr/space/facilityView.do?seq=2248)이 이 페이스북을
   '홈페이지'로 등재해 있다. 페이스북 페이지 Intro 란에 "해운대구 센텀서로 20,
   Busan, South Korea"로 표기되어 있다(로그인 팝업 뒤 Intro 표기 판독, 2026-12-05).
   표의 주소 원문은 이 판독값이다.
3. 원본 block.json에서 9개 block의 주소 필드는 모두 "부산광역시 해운대구"까지만
   채워져 있어(상세 번지 없음) 본 표는 도로명주소 보완용이다.
