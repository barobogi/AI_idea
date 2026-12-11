[포] 1211_PO_03 외부 자료 출처·라이선스 표기 대조표

판정 요약: 외부 자료 10종 대조. 원문과 문구가 일치하는 방향이 6종(Copernicus DEM, AWS Terrain Tiles 항목 표기, OSM 본문·화면 UI 다수, 기상청, 건축물대장, hls.js 라이선스 동봉), 차이·긴장점 4종(ODbL 조항 번호 표기, road_labels_regions.json 파일 내 ODbL 표기, Three.js 저작권 연도 상이 + permission notice 전문 미동봉, 위키백과 저작자·라이선스 링크 미기재). 법적 결론 단정 없음, 판단이 필요한 항목은 긴장점으로만 나열.

기준: korea-3d-map-site main 1b11d53529f920c85372fa357e05a69e0619704f (2026-12-11 10:16 KST 푸시본, 본 런 열람). 확인일 별도 표기가 없으면 2026-12-11.

1. 대조표

| # | 외부 자료 | 표기 요건 (근거 URL · 확인일) | 현재 사이트 문구 (근거) | 대조 결과 |
|---|---|---|---|---|
| 1 | OSM 지리 데이터 전반 (도로·건물·하천·행정구역 선형, 지면·교통·교량·도로명·POI 좌표) | attribution notice 표시 + ODbL 하이라이트. 저작권 페이지 링크로 ODbL 명시 가능, 데이터 형태 배포 시 라이선스 이름·링크 직접 제공, 링크 불가 매체는 full URL (https://www.openstreetmap.org/copyright · 2026-12-11). OSMF Attribution Guidelines: 상호작용 없이 보이는 곳 배치, ODbL 명시 (https://osmfoundation.org/wiki/Licence/Attribution_Guidelines, 2021-06-25 채택본 · 2026-12-11). ODbL 1.0: 4.2 Notices(데이터 전달), 4.3 Produced Work 고지, 4.4 Share alike(파생 DB 동일 라이선스), 4.5 share-alike 예외 한계 (https://opendatacommons.org/licenses/odbl/odbl-10.txt · 2026-12-11) | ATTRIBUTION.md 다수 섹션(© OpenStreetMap contributors, ODbL 1.0, 파생 DB 공개 선언), terms.html 2항 이용허락 원문 인용, 화면 UI(photo_mode.js CREDIT '© OpenStreetMap contributors (ODbL 1.0) · 건축물대장(공공데이터포털)', roadlabels.js '도로·역 이름: © OpenStreetMap contributors (ODbL 1.0)', pc_parity.js 건물 정보 크레딧 openstreetmap.org/copyright 링크), 데이터 파일 src 필드(poi_osm.json은 source_url까지 포함) | 문구 대부분 요건 방향 일치. 긴장점 ① road_labels_regions.json 파일 내 src는 '© OpenStreetMap contributors'만 있고 ODbL 표기 없음 ② ATTRIBUTION.md의 'ODbL 4.4 및 4.5 규정' 표기는 원문 기준 share-alike(4.4)·예외(4.5)이고 고지 조항은 4.2·4.3 ③ 파생 DB 원본 데이터 공개 실행 여부는 문서상 선언만 확인, 실제 배포 형태는 본 런 범위 밖 (?) |
| 2 | Copernicus DEM GLO-30 (지형 고도) | 배포·일반공개 시 출처 문구 원문 필수, 변형 시 'produced using Copernicus WorldDEM-30 ...' 필수, 면책 문구 동봉 (License-COPDEM-30.pdf, https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf 및 https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM · 2026-12-11) | ATTRIBUTION.md 2장: 출처 문구 원문 + 'produced using Copernicus WorldDEM-30' 변형 문구 + 면책 문구, terms.html 2-6 동일 | 원문 일치 |
| 3 | AWS Terrain Tiles (Mapzen, joerd 원천) | joerd attribution.md가 required attribution 블록을 예시로 제시하며 '각 프로젝트의 라이선스 조건은 사용자가 직접 조사할 책임'이라고 규정 (https://github.com/tilezen/joerd/blob/master/docs/attribution.md · 2026-12-11) | ATTRIBUTION.md 2장: 한국 해당 원천(ETOPO1=NOAA, GMTED2010·SRTM=USGS) 2건을 원문 그대로 인용, 한국 지역 판정 근거(지역 한정 원천은 유럽 국가 목록만) 기재 | 표기 원문 일치. 긴장점: 문서의 required 블록은 전체 원천 예시 목록이고 '사용 원천만' 표기로 충족인지는 문서가 판단 기준을 주지 않음 (?) |
| 4 | 기상청 단기예보 (data.go.kr 오픈API 15084084) | 공공누리(KOGL) 제1유형: 출처표시. 포털 API 페이지는 JS 렌더로 본 런 직접 열람 실패 (?) — 사이트 terms.html이 이용허락범위 원문 '공공저작물 : 출처표시 (제 1유형)' 인용(사이트 문서 기준) | ATTRIBUTION.md 3장(KOGL 제1유형, 출처: 기상청 단기예보 오픈데이터포털), terms.html 2-5 | 일치 방향. 포털 원문 재확인 (?) |
| 5 | 건축물대장 표제부 (data.go.kr 오픈API 15134735) | 이용허락범위 제한 없음(제1유형) + 출처표시. 포털 열람 실패 (?) — 사이트 기재 확인일 2026-12-04 | ATTRIBUTION.md 4장, terms.html 2-4, pc_parity.js UI 크레딧(15134735·이용허락범위 제한 없음) | 일치 방향 |
| 6 | ITS 교통 CCTV (openapi.its.go.kr) | 이용약관상 표기 요건 — 본 런 TLS 접속 실패로 열람 못함 (?), 근거 URL https://openapi.its.go.kr | ATTRIBUTION.md 8장: 출처 URL 기재, '영상 저작권·이용 조건은 ITS 및 원 관할기관의 정책을 따릅니다' | 긴장점: 구체 고지 문구는 미기재 상태. 약관 열람 후 확인 필요 (?) |
| 7 | 관광·문화 공공 콘텐츠 (visitkorea KOGL, 국가유산청 공공누리 제1유형, 한국학중앙연구원·시·군·구 자료, 언론사) | KOGL 제1유형 출처표시·공공저작물 출처표시·사실 인용 범위. 공공누리 유형별 요건 원문(kogl.or.kr) 본 런 열람 미완 (?) | models 섹션에 항목별 근거 URL + 라이선스 라벨(공공누리 제1유형/공공저작물/사실 인용) 개별 기재 | 라벨 수준 일치 방향. 개별 표시 형식(저작자·라이선스 링크)이 어느 수준까지 필요한지는 (?) |
| 8 | 위키백과 (CC BY-SA) | 저작자·라이선스·원문 표기 요건 — 본 런 라이선스 원문 열람 안 함 (?), 근거 https://creativecommons.org/licenses/by-sa/4.0/ | ATTRIBUTION.md 명소 정보 항목: '위키백과(CC BY-SA, 보조 출처)'. models 섹션 팔달문 항목에 문서 URL 1건 | 긴장점: 문서별 저작자(기여자)·라이선스 링크 없음, 라벨만 존재 |
| 9 | Three.js (vendor/three.min.js) | MIT: 저작권 표시 + permission notice를 복제물에 포함 (https://mit-license.org, 본 런 원문 열람 안 함 (?)) | vendored 파일 헤더에 'Copyright 2010-2023 Three.js Authors' + 'SPDX-License-Identifier: MIT'(본 런 실측). ATTRIBUTION.md 5장은 저작권·라이선스 요약 + '원문은 공식 저장소 참조'로 전문 미동봉 | 차이 2건: ① ATTRIBUTION.md 저작권 연도 '2010-2026' vs vendored 헤더 '2010-2023' 상이 ② permission notice 전문이 저장소 어디에도 없음(요약만) |
| 10 | hls.js (vendor/hls.light.min.js) | Apache 2.0: license 원문 동봉, NOTICE 파일 존재 시 유지 (https://www.apache.org/licenses/LICENSE-2.0, 본 런 원문 열람 안 함 (?)) | ATTRIBUTION.md 7장: 버전 1.7.4, vendor/hls.LICENSE.txt 동봉, SHA-256 `482cccb3a224554f64d8c2cf0d335dba4a3819bdb726afbfddfe15de4c277d82`(388,933 bytes)와 npm SRI까지 기재 | 라이선스 동봉 확인. NOTICE 파일 존재 여부는 hls.js 업스트림 확인 필요 (?) |

2. 참고 (요건 본체 아님)
- Geofabrik south-korea pbf는 가공 원천이고 데이터 자체는 OSM이라 크레딧 본체는 OSM 표기(1번 행) — ATTRIBUTION.md에 Geofabrik 명칭은 없음(사실만 기록).
- Overpass API는 추출 경로이며 사용량 정책 관점 이슈로 본 과제 범위 밖.
- 주차장 표준데이터(15012896): 저장소에서 데이터 레이어로 확인되지 않음(grep 실측, 모바일 app.html·poi_osm.json의 문구는 POI 설명 수준) — 사이트 미사용으로 기록.
- vendor/gzinflate.js·CCTV 샘플 등은 자체 제작으로 외부 표기 요건 해당 없음.

3. 확인 요청 (만복)
1) road_labels_regions.json 파일 내 src에 ODbL 표기를 넣을지 여부(1번 행 긴장점 ①).
2) ATTRIBUTION.md의 Three.js 저작권 연도(2010-2026 → vendored 헤더 기준 2010-2023) 정정 여부와 permission notice 전문 동봉 방식.
3) ITS 이용약관 열람을 어느 쪽에서 할지(본 런 TLS 접속 실패, (?) 유지).

4. 실측 방법
- korea-3d-map-site 저장소 shallow sparse 클론(head 1b11d535)에서 ATTRIBUTION.md·terms.html·index.html·vendor/·data/를 열어 문구를 그대로 인용했다.
- 요건 페이지는 이번 런에 직접 열람: osm.org/copyright, OSMF Attribution Guidelines, ODbL odbl-10.txt(4.2~4.5 원문 확인), joerd attribution.md, Copernicus DEM 라이선스 문서(웹검색으로 PDF·요약 페이지 확인). data.go.kr 2건은 JS 렌더로 열람 실패, ITS는 TLS 실패 — 둘 다 (?) 유지.
- 위키백과·MIT·Apache 원문은 이번 런에 열람하지 않아 근거 URL만 제시 (?).
