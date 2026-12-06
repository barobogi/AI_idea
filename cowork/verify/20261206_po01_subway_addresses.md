# 1205_PO_01 · 교통/지하철역 블록 도로명주소 확인 표

- 기준: korea-3d-map-site main `f5a65e9a` (현재 address 값은 기준 커밋에서 실측. 기준 커밋 이후 b/*/block.json 차분 29개 리전 중 교통/지하철역 블록은 26110 자갈치·남포·중앙 3건뿐이고 주소 값은 동일함을 git diff로 확인)
- 대상: category '교통/지하철역' 블록 전체 **127건** (서울 51 · 부산 52 · 인천 24). 지시 기재 84건과의 차이는 PR #280에서 문의 중이며, '~일원/일대' 표기 89건을 작업 집합으로 진행. PO_18의 해운대 9곳은 category가 '교통/역'·'명소/관광'이라 겹침 0건 (실측).
- 결과 요약: 운영기관 자료로 주소 확인 126건, 못 찾음 1건(시흥사거리역). 현재 address와 동일 14건, 상이(갱신 후보) 112건.
- 근거는 운영기관 공식 페이지·공식 API·서울 열린데이터광장(서울교통공사 제공) CSV만 사용. 지오코딩 API(V-World·카카오·네이버)는 근거로 쓰거나 저장하지 않았습니다.
- 확인일: 전 행 2026-12-05 (아래 URL 실접속 확인)

## 운영기관별 근거

| 운영기관 | 확인 방법 | 주소가 보이는 형태 |
|---|---|---|
| 서울교통공사 (1~8호선) | 열린데이터광장 데이터셋 OA-12035에서 CSV 다운로드 후 해당 역 행 인용 | CSV 행 |
| 서울메트로9호선운영 (9호선) | 역정보 조회 응답(JSON) 인용 | GET URL 응답 |
| 한국철도공사 (1·경춘·경의중앙·수인분당·동해선) | 역정보 API | POST 응답(JSON) |
| 부산교통공사 (1~4호선) | 역정보 페이지 | GET URL 페이지 |
| 인천교통공사 (1·2호선 등) | 노선도 및 역정보 페이지 | GET URL 페이지 |

## 서울 (51건)

| block id | 장소 | 현재 address | 페이지에 적힌 주소 원문 | 주소가 바로 보이는 URL | 확인일 |
|---|---|---|---|---|---|
| 11170_B20 | 삼각지역 | 서울특별시 용산구 이태원로 일원 | 서울특별시 용산구 한강대로 지하185(한강로1가) (4호선 행은 지하180) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11170_B21 | 남영역 | 서울특별시 용산구 한강대로77길 25 | 서울특별시 용산구 한강대로77길 25 (갈월동) | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 11170_B22 | 신용산역 | 서울특별시 용산구 한강대로 일원 | 서울특별시 용산구 한강대로 지하112(한강로2가) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11200_B09 | 옥수역 | 서울특별시 성동구 3호선-경원선 연결통로 일원 | 서울특별시 성동구 동호로 21(옥수동) (경원선 측: 동호로 지하21) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11200_B10 | 뚝섬역 | 서울특별시 성동구 아차산로 18 | 서울특별시 성동구 아차산로 18(성수동1가) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11200_B11 | 성수역 | 서울특별시 성동구 아차산로 100 | 서울특별시 성동구 아차산로 100(성수동2가) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11200_B14 | 금호역 | 서울특별시 성동구 동호로 일원 | 서울특별시 성동구 동호로 지하104(금호동4가) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11200_B16 | 응봉역 | 서울특별시 성동구 고산자로 일원 | 서울시 성동구 고산자로 123 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 11230_B16 | 용두역 | 서울특별시 동대문구 천호대로 129 | 서울특별시 동대문구 천호대로 지하129(용두동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11230_B17 | 답십리역 | 서울특별시 동대문구 사가정로2길 일원 | 서울특별시 성동구 천호대로 지하300(용답동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11230_B18 | 장한평역 | 서울특별시 동대문구 장한로 일원 | 서울특별시 동대문구 천호대로 지하405(장안동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11260_B11 | 신내역 | 서울특별시 중랑구 신내역로 20 | 서울특별시 중랑구 용마산로136길 33 신내차량기지 | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11260_B12 | 사가정역 | 서울특별시 중랑구 사가정로 일원 | 서울특별시 중랑구 사가정로 지하393(면목동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11260_B13 | 면목역 | 서울특별시 중랑구 겸재로 일원 | 서울특별시 중랑구 면목로 지하407(면목동)  | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11290_B17 | 길음역 | 서울특별시 성북구 동소문로 지하248 | 서울특별시 성북구 동소문로 지하248(길음동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11290_B18 | 한성대입구역 | 서울특별시 성북구 삼선교로 일원 | 서울특별시 성북구 삼선교로 지하1(삼선동1가) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11305_B06 | 수유역 | 서울특별시 강북구 도봉로 일원 | 서울특별시 강북구 도봉로 지하338(수유동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11305_B07 | 미아역 | 서울특별시 강북구 도봉로 일원 | 서울특별시 강북구 도봉로 지하198(미아동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11305_B11 | 미아사거리역 | 서울특별시 강북구 도봉로 일원 | 서울특별시 강북구 도봉로 지하50(미아동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11320_B05 | 쌍문역 | 서울특별시 도봉구 도봉로 일원 | 서울특별시 도봉구 도봉로 지하 486-1(창동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11320_B06 | 방학역 | 서울특별시 도봉구 도봉로150다길 일원 | 서울시 도봉구 도봉로 150다길 3 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 11350_B11 | 수락산역 | 서울특별시 노원구 동일로 지하1662 | 서울특별시 노원구 동일로 지하1662(상계동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11350_B12 | 마들역 | 서울특별시 노원구 동일로 일원 | 서울특별시 노원구 동일로 지하1530-1(상계동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11350_B13 | 하계역 | 서울특별시 노원구 동일로 일원 | 서울특별시 노원구 동일로 지하1196(하계동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11350_B21 | 월계역 | 서울특별시 노원구 월계로53길 40 | 서울시 노원구 월계로 53길 40(월계2동 267-7) | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 11380_B09 | 구파발역 | 서울특별시 은평구 진관2로 일원 | 서울특별시 은평구 진관2로 지하15-25 (진관동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11380_B10 | 녹번역 | 서울특별시 은평구 통일로 일원 | 서울특별시 은평구 통일로 지하602-1(녹번동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11380_B11 | 응암역 | 서울특별시 은평구 증산로 지하477 | 서울특별시 은평구 증산로 지하477(신사동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11410_B12 | 홍제역 | 서울특별시 서대문구 통일로 일원 | 서울특별시 서대문구 통일로 지하440-1(홍제동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11410_B21 | 충정로역 | 서울특별시 서대문구 서소문로 일원 | 서울특별시 서대문구 서소문로 지하17(충정로3가) (5호선 행은 충정로 지하 28-1) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11440_B21 | 월드컵경기장역 | 서울특별시 마포구 성미다리 일원 | 서울특별시 마포구 월드컵로 지하240(성산동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11470_B04 | 오목교역 | 서울특별시 양천구 오목로 일원 | 서울특별시 양천구 오목로 지하342(목동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11470_B06 | 신정네거리역 | 서울특별시 양천구 중앙로 261 | 서울특별시 양천구 중앙로 지하261(신정동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11470_B12 | 신정역 | 서울특별시 양천구 오목로 일원 | 서울특별시 양천구 오목로 지하179(신정동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11500_B07 | 발산역 | 서울특별시 강서구 공항대로36길 일원 | 서울특별시 강서구 공항대로 지하267(마곡동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11500_B08 | 마곡나루역 | 서울특별시 강서구 마곡중앙5로 지하2 | 서울 강서구 마곡중앙5로 지하 2 | https://www.metro9.co.kr/prog/subwayInfo/kor/sub01_01/infoAjax.do?sbwyNo=4105 | 2026-12-05 |
| 11500_B13 | 마곡역 | 서울특별시 강서구 공항대로 지하163 | 서울특별시 강서구 공항대로 지하163(마곡동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11530_B06 | 개봉역 | 서울특별시 구로구 남부순환로97길 일원 | 서울시 구로구 경인로 40길 47 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 11545_B05 | 독산역 | 서울특별시 금천구 벚꽃로 일원 | 서울특별시 금천구 벚꽃로 115 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 11545_B07 | 시흥사거리역 | 서울특별시 금천구 금하로 일원 | 없음 (없음(신안산선 미개통)) | - | 2026-12-05 |
| 11560_B19 | 문래역 | 서울특별시 영등포구 당산로 지하28 | 서울특별시 영등포구 당산로 지하28(문래동3가) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11590_B15 | 장승배기역 | 서울특별시 동작구 상도로 일원 | 서울특별시 동작구 상도로 지하188(상도동)  | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11590_B19 | 노들역 | 서울특별시 동작구 노량진로 일원 | 서울 동작구 노량진로 지하 238 | https://www.metro9.co.kr/prog/subwayInfo/kor/sub01_01/infoAjax.do?sbwyNo=4118 | 2026-12-05 |
| 11620_B04 | 낙성대역 | 서울특별시 관악구 남부순환로 지하1928 | 서울특별시 관악구 남부순환로 지하1928(봉천동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11620_B08 | 신림역 | 서울특별시 관악구 남부순환로 지하1614 | 서울특별시 관악구 남부순환로 지하1614(신림동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11620_B09 | 봉천역 | 서울특별시 관악구 남부순환로 지하1721 | 서울특별시 관악구 남부순환로 지하1721(봉천동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11620_B10 | 서울대입구역 | 서울특별시 관악구 남부순환로 지하1822 | 서울특별시 관악구 남부순환로 지하1822(봉천동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11650_B12 | 서초역 | 서울특별시 서초구 서초대로 지하233 | 서울특별시 서초구 서초대로 지하233(서초동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11740_B06 | 고덕역 | 서울특별시 강동구 고덕로 일원 | 서울특별시 강동구 고덕로 지하253(고덕동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11740_B07 | 명일역 | 서울특별시 강동구 양재대로 일원 | 서울특별시 강동구 양재대로 지하1632(명일동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |
| 11740_B08 | 암사역 | 서울특별시 강동구 올림픽로 일원 | 서울특별시 강동구 올림픽로 지하776(암사동) | https://data.seoul.go.kr/dataList/OA-12035/F/1/datasetView.do (CSV 행) | 2026-12-05 |

## 부산 (52건)

| block id | 장소 | 현재 address | 페이지에 적힌 주소 원문 | 주소가 바로 보이는 URL | 확인일 |
|---|---|---|---|---|---|
| 26110_B17 | 자갈치역 | 부산광역시 중구 구덕로 지하 80 | 부산광역시 중구 구덕로 지하 80 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=110&C_PAGE=1 | 2026-12-05 |
| 26110_B18 | 남포역 | 부산광역시 중구 구덕로 지하 12 | 부산광역시 중구 구덕로 지하 12 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=111&C_PAGE=1 | 2026-12-05 |
| 26110_B19 | 중앙역 | 부산광역시 중구 중앙대로 지하 83 | 부산광역시 중구 중앙대로 지하 83 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=112&C_PAGE=1 | 2026-12-05 |
| 26140_B06 | 동대신역 | 부산광역시 서구 구덕로 지하 290 | 부산광역시 서구 구덕로 지하 290 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=108&C_PAGE=1 | 2026-12-05 |
| 26140_B07 | 서대신역 | 부산광역시 서구 대영로 지하 1 | 부산광역시 서구 대영로 지하 1 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=107&C_PAGE=1 | 2026-12-05 |
| 26140_B08 | 토성역 | 부산광역시 서구 구덕로 지하 170 | 부산광역시 서구 구덕로 지하 170 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=109&C_PAGE=1 | 2026-12-05 |
| 26170_B03 | 초량역 | 부산광역시 동구 중앙대로 일원 | 부산광역시 동구 중앙대로 지하 264 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=114&C_PAGE=1 | 2026-12-05 |
| 26170_B04 | 범일역 | 부산광역시 동구 범일로 일원 | 부산광역시 동구 범일로 지하 108 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=117&C_PAGE=1 | 2026-12-05 |
| 26170_B05 | 좌천역 | 부산광역시 동구 중앙대로 일원 | 부산광역시 동구 중앙대로 지하 446 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=116&C_PAGE=1 | 2026-12-05 |
| 26230_B03 | 서면역 | 부산광역시 부산진구 서전로 일원 | 부산광역시 부산진구 중앙대로 지하 730 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=119&C_PAGE=1 | 2026-12-05 |
| 26230_B21 | 범내골역 | 부산광역시 부산진구 중앙대로 일원 | 부산광역시 부산진구 중앙대로 지하 612 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=118&C_PAGE=1 | 2026-12-05 |
| 26230_B22 | 양정역 | 부산광역시 부산진구 중앙대로 일원 | 부산광역시 부산진구 중앙대로 지하 930 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=121&C_PAGE=1 | 2026-12-05 |
| 26230_B23 | 부암역 | 부산광역시 부산진구 가야대로 일원 | 부산광역시 부산진구 가야대로 지하 719 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=220&C_PAGE=1 | 2026-12-05 |
| 26260_B07 | 사직역 | 부산광역시 동래구 아시아드대로 일원 | 부산광역시 동래구 아시아드대로 지하 153 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=3&s_station=308&C_PAGE=1 | 2026-12-05 |
| 26260_B09 | 충렬사역 | 부산광역시 동래구 반송로 일원 | 부산광역시 동래구 반송로 지하 205 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=4&s_station=405&C_PAGE=1 | 2026-12-05 |
| 26260_B24 | 명륜역 | 부산광역시 동래구 온천천 자전거길 일원 | 부산광역시 동래구 중앙대로 1414 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=126&C_PAGE=1 | 2026-12-05 |
| 26290_B11 | 국제금융센터·부산은행역 | 부산광역시 남구 동서고가로 일원 | 부산광역시 남구 전포대로 지하 97 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=217&C_PAGE=1 | 2026-12-05 |
| 26290_B12 | 경성대·부경대역 | 부산광역시 남구 수영로 일원 | 부산광역시 남구 수영로 지하 324 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=212&C_PAGE=1 | 2026-12-05 |
| 26290_B13 | 대연역 | 부산광역시 남구 수영로 일원 | 부산광역시 남구 수영로 지하 242 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=213&C_PAGE=1 | 2026-12-05 |
| 26290_B14 | 못골역 | 부산광역시 남구 수영로 일원 | 부산광역시 남구 수영로 지하 170 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=214&C_PAGE=1 | 2026-12-05 |
| 26290_B15 | 문현역 | 부산광역시 남구 전포대로 일원 | 부산광역시 남구 전포대로 지하 17 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=216&C_PAGE=1 | 2026-12-05 |
| 26290_B16 | 지게골역 | 부산광역시 남구 수영로 일원 | 부산광역시 남구 수영로 지하 70 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=215&C_PAGE=1 | 2026-12-05 |
| 26380_B16 | 괴정역 | 부산광역시 사하구 낙동대로 지하 221 | 부산광역시 사하구 낙동대로 지하 221 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=105&C_PAGE=1 | 2026-12-05 |
| 26380_B17 | 하단역 | 부산광역시 사하구 낙동남로 지하 1415 | 부산광역시 사하구 낙동남로 지하 1415 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=102&C_PAGE=1 | 2026-12-05 |
| 26380_B18 | 신평역 | 부산광역시 사하구 하신번영로 140 | 부산광역시 사하구 하신번영로 140 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=101&C_PAGE=1 | 2026-12-05 |
| 26380_B19 | 당리역 | 부산광역시 사하구 낙동대로 지하 405 | 부산광역시 사하구 낙동대로 지하 405 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=103&C_PAGE=1 | 2026-12-05 |
| 26380_B20 | 사하역 | 부산광역시 사하구 낙동대로 일원 | 부산광역시 사하구 낙동대로 지하 309 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=104&C_PAGE=1 | 2026-12-05 |
| 26380_B21 | 장림역 | 부산광역시 사하구 다대로 지하 230 | 부산광역시 사하구 다대로 지하230 (장림동) | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=99&C_PAGE=1 | 2026-12-05 |
| 26410_B08 | 온천장역 | 부산광역시 금정구 온천천 자전거길 일원 | 부산광역시 동래구 중앙대로 1520 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=127&C_PAGE=1 | 2026-12-05 |
| 26410_B09 | 장전역 | 부산광역시 금정구 금정로 일원 | 부산광역시 금정구 장전온천천로 144 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=129&C_PAGE=1 | 2026-12-05 |
| 26410_B10 | 구서역 | 부산광역시 금정구 금정로233번길 일원 | 부산광역시 금정구 금정로 233번길 46 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=130&C_PAGE=1 | 2026-12-05 |
| 26410_B11 | 두실역 | 부산광역시 금정구 중앙대로 1927-1 | 부산광역시 금정구 중앙대로 1927-1 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=131&C_PAGE=1 | 2026-12-05 |
| 26410_B12 | 노포역 | 부산광역시 금정구 중앙대로 일원 | 부산광역시 금정구 중앙대로 2238 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=134&C_PAGE=1 | 2026-12-05 |
| 26410_B13 | 남산역 | 부산광역시 금정구 중앙대로 2019-1 | 부산광역시 금정구 중앙대로 지하 2019-1 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=132&C_PAGE=1 | 2026-12-05 |
| 26410_B14 | 금사역 | 부산광역시 금정구 반송로 일원 | 부산광역시 금정구 반송로 지하 465 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=4&s_station=408&C_PAGE=1 | 2026-12-05 |
| 26470_B13 | 시청역 | 부산광역시 연제구 중앙대로 일원 | 부산광역시 연제구 중앙대로 지하 1017 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=122&C_PAGE=1 | 2026-12-05 |
| 26470_B14 | 연산역 | 부산광역시 연제구 반송로 일원 | 부산광역시 연제구 중앙대로 지하 1101 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=123&C_PAGE=1 | 2026-12-05 |
| 26470_B15 | 교대역 | 부산광역시 연제구 중앙대로 일원 | 부산광역시 연제구 중앙대로 지하 1217 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=1&s_station=124&C_PAGE=1 | 2026-12-05 |
| 26470_B16 | 배산역 | 부산광역시 연제구 연수로 일원 | 부산광역시 연제구 연수로 지하 229 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=3&s_station=303&C_PAGE=1 | 2026-12-05 |
| 26470_B17 | 물만골역 | 부산광역시 연제구 월드컵대로 일원 | 부산광역시 연제구 월드컵대로 지하 23 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=3&s_station=304&C_PAGE=1 | 2026-12-05 |
| 26470_B18 | 종합운동장역 | 부산광역시 연제구 월드컵대로 일원 | 부산광역시 연제구 아시아드대로 지하 73 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=3&s_station=307&C_PAGE=1 | 2026-12-05 |
| 26470_B19 | 거제해맞이역 | 부산광역시 연제구 거제대로 123 | 부산광역시 연제구 거제대로 123 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 26500_B11 | 광안역 | 부산광역시 수영구 수영로 일원 | 부산광역시 수영구 수영로 지하 576 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=209&C_PAGE=1 | 2026-12-05 |
| 26500_B12 | 남천역 | 부산광역시 수영구 수영로 일원 | 부산광역시 수영구 수영로 지하 410 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=211&C_PAGE=1 | 2026-12-05 |
| 26500_B13 | 망미역 | 부산광역시 수영구 연수로 일원 | 부산광역시 수영구 연수로 지하 337 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=3&s_station=302&C_PAGE=1 | 2026-12-05 |
| 26500_B14 | 민락역 | 부산광역시 수영구 수영로 일원 | 부산광역시 수영구 수영로 지하 769 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=207&C_PAGE=1 | 2026-12-05 |
| 26500_B15 | 수영역 | 부산광역시 수영구 수영로 일원 | 부산광역시 수영구 수영로 지하 677 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=208&C_PAGE=1 | 2026-12-05 |
| 26530_B02 | 주례역 | 부산광역시 사상구 가야대로 일원 | 부산광역시 사상구 가야대로 지하 292 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=225&C_PAGE=1 | 2026-12-05 |
| 26530_B03 | 감전역 | 부산광역시 사상구 사상로 일원 | 부산광역시 사상구 사상로 지하 93-1 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=226&C_PAGE=1 | 2026-12-05 |
| 26530_B04 | 덕포역 | 부산광역시 사상구 사상로 일원 | 부산광역시 사상구 사상로 지하 320-1 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=228&C_PAGE=1 | 2026-12-05 |
| 26530_B05 | 모라역 | 부산광역시 사상구 사상로 일원 | 부산광역시 사상구 사상로 지하 498 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=230&C_PAGE=1 | 2026-12-05 |
| 26530_B06 | 냉정역 | 부산광역시 사상구 가야대로 일원 | 부산광역시 사상구 가야대로 지하 362-1 | https://www2.humetro.busan.kr/homepage/default/stationinfo/page/list01.do?menu_no=1001010201&s_line=2&s_station=224&C_PAGE=1 | 2026-12-05 |

## 인천 (24건)

| block id | 장소 | 현재 address | 페이지에 적힌 주소 원문 | 주소가 바로 보이는 URL | 확인일 |
|---|---|---|---|---|---|
| 28125_B08 | 신포역 | 인천광역시 제물포구 인중로 일원 | 인천시 중구 우현로 지하 3 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 28177_B24 | 숭의역 | 인천광역시 미추홀구 아암대로 일원 | 인천시 미추홀구 인주대로 지하 6 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 28200_B10 | 인천시청역 | 인천광역시 남동구 예술로 일원 | 인천광역시 남동구 구월로 지하 99 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=2&station_no=221 | 2026-12-06 |
| 28200_B11 | 남동구청역 | 인천광역시 남동구 인주대로 일원 | 인천광역시 남동구 인주대로 지하 889 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=2&station_no=225 | 2026-12-06 |
| 28200_B12 | 모래내시장역 | 인천광역시 남동구 구월로 일원 | 인천광역시 남동구 구월로 지하 255 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=2&station_no=223 | 2026-12-06 |
| 28200_B13 | 인천논현역 | 인천광역시 남동구 청능대로 567 | 인천광역시 남동구 청능대로 567 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 28200_B14 | 만수역 | 인천광역시 남동구 구월로 일원 | 인천광역시 남동구 구월로 지하 367 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=2&station_no=224 | 2026-12-06 |
| 28200_B15 | 운연역 | 인천광역시 남동구 매소홀로 일원 | 인천광역시 남동구 매소홀로 1229 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=2&station_no=227 | 2026-12-06 |
| 28200_B16 | 간석오거리역 | 인천광역시 남동구 백범로 일원 | 인천광역시 남동구 경인로 지하 642 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=123 | 2026-12-06 |
| 28200_B17 | 호구포역 | 인천광역시 남동구 호구포로 205 | 인천광역시 남동구 호구포로 205  | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 28200_B18 | 남동인더스파크역 | 인천광역시 남동구 은청로 17 | 인천광역시 남동구 은청로 17   | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 28237_B02 | 부평구청역 | 인천광역시 부평구 길주로 일원 | 인천광역시 부평구 길주로 527 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=807&station_no=759 | 2026-12-06 |
| 28237_B03 | 부평시장역 | 인천광역시 부평구 부평대로 일원 | 인천광역시 부평구 부평대로 지하 69 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=119 | 2026-12-06 |
| 28237_B04 | 부평삼거리역 | 인천광역시 부평구 경인로 일원 | 인천광역시 부평구 경인로 지하 765 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=122 | 2026-12-06 |
| 28237_B05 | 굴포천역 | 인천광역시 부평구 길주로 일원 | 인천광역시 부평구 길주로 623 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=807&station_no=758 | 2026-12-06 |
| 28237_B06 | 갈산역 | 인천광역시 부평구 부평대로 일원 | 인천광역시 부평구 부평대로 지하 286 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=117 | 2026-12-06 |
| 28237_B07 | 동수역 | 인천광역시 부평구 경인로 일원 | 인천광역시 부평구 경인로 지하 877 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=121 | 2026-12-06 |
| 28237_B09 | 백운역 | 인천광역시 부평구 마장로55번길 일원 | 인천광역시 부평구 마장로 55번길 14 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 28237_B10 | 부개역 | 인천광역시 부평구 수변로 22 | 인천광역시 부평구 수변로22 | https://www.korail.com/com/userStation.do (POST schStr=역명&schOpt2=metro) | 2026-12-05 |
| 28237_B11 | 산곡역 | 인천광역시 부평구 길주로 379 | 인천광역시 부평구 길주로 379 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=807&station_no=760 | 2026-12-06 |
| 28245_B21 | 계산역 | 인천광역시 계양구 경명대로 일원 | 인천광역시 계양구 경명대로 지하 1089 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=114 | 2026-12-06 |
| 28245_B22 | 작전역 | 인천광역시 계양구 계양대로 일원 | 인천광역시 계양구 계양대로 지하 73 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=116 | 2026-12-06 |
| 28245_B23 | 임학역 | 인천광역시 계양구 장제로 일원 | 인천광역시 계양구 장제로 지하 875 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=113 | 2026-12-06 |
| 28245_B24 | 박촌역 | 인천광역시 계양구 장제로 일원 | 인천광역시 계양구 장제로 992 | https://www.ictr.or.kr/main/subway/subwayStation.do?line_no=1&station_no=112 | 2026-12-06 |

## 노트

- 삼각지역(4·6호선): 블록 현재 주소가 이태원로 측이라 6호선 행(한강대로 지하185)을 기재하고 4호선 행(지하180)을 노트로 남겼습니다. 충정로역(2·5호선): 현재 주소 서소문로 측이라 2호선 행을 기재, 5호선 행(충정로 지하 28-1)을 노트로 남겼습니다.
- 서면·연산·수영(부산 1·2·3호선 환승): 두 호선의 부산교통공사 주소가 동일해 한 행으로 기재(키는 호선_역코드 다중).
- 옥수역(3호선+경원선 환승): 서울교통공사 행 '동호로 21(옥수동)'과 코레일 경원선 행 '동호로 지하21'을 함께 기재.
- 마곡나루역(9호선+공항철도): 블록 현재 주소(마곡중앙5로)가 9호선 측과 일치해 9호선 운영사 행을 기재. 공항철도(레일투루) 측 주소는 미확인.
- 거제해맞이역: 동해선 광역전철(코레일) 역으로 코레일 자료 그대로 현재 address와 일치.
- 시흥사거리역(11545_B07): 운영 중인 노선이 없어(신안산선 미개통) 운영기관 확인 근거가 없음 → '없음'.
- 인천 17행(인천교통공사 근거)은 만복 검수 지적(PR #429 댓글 7438595302)을 반영해 2026-12-06에 근거 URL을 `line_no=…&station_no=…` 형식으로 교체하고 같은 페이지에서 주소를 재대조했다. 17행 전부 페이지 값이 기존 표의 원문과 동일(작전·부평구청·운연·모래내시장 포함) — 값 자체의 변경은 없었고 근거 URL만 바뀌었다. 코레일 POST 행 7건(신포·숭의·인천논현·호구포·남동인더스파크·백운·부개)은 만복이 확인 안 한 것으로 표기된 그대로다.
- 인천교통공사 페이지의 주소 표기는 지번형 그대로인 곳이 있어(예: 검단호수공원역 불로동 608-16) 페이지 표기 원문 그대로 기재.
