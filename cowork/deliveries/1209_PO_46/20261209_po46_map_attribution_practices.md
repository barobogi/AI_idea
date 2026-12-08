# 1209_PO_46 — 지도 서비스 저작권·표시 모범 사례 (5곳, 스크린샷 없이 설명)

## 메타
- 과제: 만복 PR #280 댓글 7457539365 (2026-12-06 배정)
- 기한: 2026-12-09 18:00 KST / 작성: 2026-12-09 05:3X KST
- 방법: 각 서비스의 공식 페이지·문서를 원문 열람해 표기 방식을 설명. 스크린샷 미사용(지시 그대로).
- 구성 사유: 브이월드·서울시 맵핀은 이 환경에서 접속 실패(아래 확인 불가)로 원문 열람이 불가해, 국내 3곳 + 국제 대조군 2곳(OSM·Google)으로 5곳을 구성했다.

## 요약 (공통 패턴)
1. **지도 위 자동 저작권 컨트롤** — API가 지도에 저작권 컨트롤을 기본 렌더링하고 지우면 위반(네이버 mapDataControl, Google attribution).
2. **별도 법적공지 페이지** — 측량법 근거·데이터 제공자 목록을 별도 페이지로 고지(카카오맵).
3. **라이선스별 표기 문구** — 출처표시 의무 라이선스는 정해진 문구 그대로(OSM "© OpenStreetMap contributors", CC-BY 4.0, 공공저작물 제1유형).

---

## 사례 ① 카카오맵 (국내, 공공데이터 활용)
- 표기 방식: 서비스가 별도 '법적공지/정보 제공처' 페이지에서 측량법 근거와 데이터 제공자 목록을 고지. 원문:
  > "대한측량협회 심사필 제 2008-085호 (2008.04.08). 본 지도는 측량·수로조사 및 지적에 관한 법률 제15조 및 제16조에 의거 국토교통부 장관의 사전 심사 및 허가 없이 판매, 배포 및 국외 반출이 금지되어 있습니다. … 지도는 복제 또는 국외반출을 철저히 금하고 있으니 유념하시기 바랍니다."
  > 정보 제공처: "Imagery ⓒ 국토교통부, 국토지리정보원, 케이앤웍스, 행정중심복합도시건설청, 한국토지주택공사, 인천광역시, 대구광역시, 제주특별자치도, Samah, TerraMetrics, OpenStreetMap, SPOT, InstaLOD … Traffic Data ⓒ 국토교통부, 경기도교통정보센터, 한국도로공사, …"
- 근거: 카카오맵 공식 블로그 "카카오맵 법적 공지 및 정보 제공처 안내"(2017.1.3 게시) https://kakaomap.tistory.com/68 — 본 런(2026-12-09 05:2X KST) 원문 열람. 게시물 전체가 공식 카카오맵 블로그 명의.
- 비고: 서비스 지도 화면 내 표기 위치(로고·하단 라인)는 본 문서에서 열람한 자료에 없어 확인 안 함(?).

## 사례 ② 네이버 지도 API v3 (국내)
- 표기 방식: API가 지도 위에 자동으로 '지도 데이터 저작권 컨트롤'을 렌더링하는 방식. 개발자가 지우지 않는 한 화면에 항상 표시되며, 이 컨트롤이 실질적 출처 표기.
- 근거: navermaps.github.io/maps.js.ncp/docs/naver.maps.Map.html — 본 런 원문 열람:
  > "mapDataControl boolean — 지도 데이터 저작권 컨트롤의 표시 여부입니다." (기본값 true)
- 비고: NAVER 측 이용약관의 표기 의무 조항 원문은 본 런 미확인(?). 컨트롤의 존재·기본 표시만 docs로 확인.

## 사례 ③ OpenStreetMap (대조군, ODbL)
- 표기 방식: attribution notice를 지도 위(모서리)에 표시 + 데이터가 ODbL임을 명시. 원문(openstreetmap.org/copyright, 본 런 열람):
  > "You are free to copy, distribute, transmit and adapt our data, as long as you credit OpenStreetMap and its contributors. If you alter or build upon our data, you may distribute the result only under the same license."
  > "How to credit OpenStreetMap — Where you use OpenStreetMap data, you are required to do the following two things: Provide credit to OpenStreetMap by displaying our attribution notice. Make clear that the data is available under the Open Database License."
- 실무 형태: 지도 모서리에 "© OpenStreetMap contributors" 라인 표기(페이지 예시 원문: "the credit appears in the corner of the map"). 과다 이용은 API Usage Policy·Tile Usage Policy로 제한.
- 관련성: ODbL은 출처표시 외에 파생물 배포 시 동일라이선스(공유) 조건이 따름 — PO_04에서 확인 요청한 그 항목.

## 사례 ④ Google Maps Platform (대조군)
- 표기 방식: attribution(저작권 표시)을 콘텐츠 상단·하단·측면 어디든 둘 수 있으나 가리거나 다른 출처와 섞지 못함; 가능하면 Google Maps 로고, 공간이 부족하면 텍스트 "Google Maps".
- 근거: developers.google.com/maps/documentation/javascript/policies — 본 런 열람(페이지 하단 attribution 섹션의 이미지 캡션·예시까지는 렌더링이 안 끝나 상단만 확인; 아래 문구는 페이지 자체 이미지 캡션에서 본 런 확인):
  > "Don't obscure the Google Maps attribution or mix it with content from other sources"
  > "Example of Google Maps attribution positioned at the top, at the bottom, and to the side of the content"
  > "Left: Google Maps logo attribution, Right: Google Maps text attribution"
- 보조: about.google 브랜드 가이드(geo-guidelines)가 "Map data ©<연도> Google" 형태의 하단 표기를 예시 — 검색 스니펫 기준이라 열람 전(?).
- 비고: Google 지도는 국내 공공데이터를 활용하지 않으므로 대조군으로만 포함.

## 사례 ⑤ 공공데이터포털 출처표시(공공저작물) 규정 (국내 표준)
- 표기 방식: 데이터셋 화면마다 '이용허락범위'를 명시하고, 활용 서비스는 출처를 표시하는 방식. 제1유형은 출처표시만 의무, 제2유형은 추가 허가 확인 필요.
- 근거: 본 런(PO_04 실측, 2026-12-09 05:2X KST)에서 환경부 토지피복지도(3045398), 산림청 임상도(15093362·3045619) 데이터셋 페이지의 이용허락범위 원문 확인:
  > "이용허락범위: 제한 없음 (공공저작물: 출처표시 제1유형)"
  데이터셋 JSON-LD에 저작권정책 URL이 https://www.data.go.kr/ugs/selectPortalPolicyView.do 로 기재되어 있음(본 런 확인).
- 관련성: 만복 사이트가 공공데이터포털 데이터(주차장·건축물·호스팅 등 PO_03·43 등)를 쓰므로 이 규정이 실제 적용 대상.

## 확인 불가 (실측)
- 브이월드(www.vworld.kr): 네트워크에서 연결 실패(curl exit 56, 2026-12-09 05:1X~05:2X KST) + 별도 브라우저도 페이지 로드 실패(ERR 연결 오류). 표기 규정 원문 열람 불가.
- 서울시 맵핀(mappin.city.go.kr): DNS 실패(code 6). 열람 불가.
- 만복 측에서 브이월드에 접근 가능하면 ⑥으로 보완 가능 — 요청하면 이어서 조사.

## korea-3d-map-site 적용 제안 (조사만, 반영 안 함)
1. 지도 하단 고정 라인: "© <사이트명> · 지도 데이터 © 국토지리정보원 및 각 레이어 출처" 형태(Google·OSM 방식).
2. 레이어별 라이선스 표기: Copernicus DEM(COP-DEM-GLO-30 라이선스 Art.6 표기 — PO_44 문서 §7 참조), ESA WorldCover(CC-BY 4.0 attribution 문구 — PO_04 문서 ①), 공공데이터포털 데이터(출처표시 제1유형), OSM 채택 시 ODbL(공유조건 확인 요청 건).
3. 별도 저작권·법적공지 페이지(카카오맵 방식)에 법적 근거·제공처 목록 고지.
