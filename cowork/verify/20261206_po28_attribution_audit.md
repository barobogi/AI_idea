# 1206_PO_28: 화면 데이터 출처 표기 누락 점검 → ATTRIBUTION diff

- 점검 기준: barobogi/korea-3d-map-site 라이브 main `683fca72` (2026-12-06 06:26:58Z 기준 커밋)
- 방법: 저장소 전체 파일 목록(45,528개 blob)에서 `b/`·`data/` 데이터 산출물 유형을 전수 추출하고, 앱 코드(mobile/app.html 90,664B, mobile/features.js 20,154B)의 로딩 경로와 화면 출처 표기 문자열을 실측했습니다. 대표 지역 파일 내용도 열어 확인했습니다.

## 화면 데이터 파일 전수와 ATTRIBUTION.md 커버 상태

| 파일(전 지역 수) | 용도 | ATTRIBUTION.md 현재 상태 |
|---|---|---|
| block.json (256) | 명소 목록·상세 | 항목 없음 → patch 추가 |
| ground_m.json.gz (256) | 지면 폴리곤 레이어 10종 — b/47130 실측: landuse 114·green 247·water 162·stream 180·major 390·road 619·minor 2186·svc 3309·sand 6·forest 80, `source` 필드 = "OpenStreetMap contributors (ODbL)" | 항목 없음(§1은 "도로·건물 외곽선·하천·행정구역 선형"만 명시) → patch 추가 |
| recr_m.json.gz (256) | 건물 블록(키 v·c·t·a·f·b, source 필드 없음, app.html 920행 로딩 실측) | 명시 항목 없음 — §1 건물 외곽선·§4 건축물대장 높이로 개념적으로는 커버(?) → 확인 요청 |
| terrain_m.json.gz (256) | 지형 고도 | §2 (Copernicus/AWS) ✓ |
| bridges_m.json.gz (254) | 교량 상판·교각 | 전용 항목 ✓ (1205_PM_15) |
| road_labels.json.gz (77) | 주요 도로명·지하철역 이름표 | 1205_PM_25 항목 ✓ |
| transit.json.gz (29) | 지하철역·출입구·버스정류장 | 전용 항목 ✓ |
| weather.json (3) | 기상 스냅샷 | §3 (기상청) ✓ |
| data/sgg.json·data/regions.json | 행정구역·지역 목록 | §1 행정구역 선형 ✓ |
| data/poi_index.json | 명소 POI 인덱스(features.js 119행 로딩 실측) | 항목 없음 → block.json과 함께 patch 추가 |
| citywall_osm.json(1)·poi_data.json(3)·blocks_50.json(3)·jongno_51_signature_metadata.json(1)·labels_hierarchy.json(2)·water_meshes.json(2) | 소수 지역 전용 파일 — app.html·features.js에 직접 로딩 코드 없음(?) | 확인 요청 |

## 화면 출처 표기 실측

- 모바일 정보 탭(app.html): 건물 정보(OpenStreetMap contributors ODbL 1.0 + 건축물대장 표제부 15134735) · 주요 도로명·지하철역 이름표 · 지하철역 출입구·역명 표지·버스정류장(OSM ODbL 1.0) · terms.html#sources·privacy.html 링크
- PC 지역 페이지 출처 바(b/47130/index.html `#attribution-bar`): 건물 정보(OSM + 건축물대장 15134735) + terms.html#sources 링크
- terms.html#sources: 건물 형상·도로·수계망(OSM, ODbL 표기 요구 원문 인용) · 지하철역 출입구 · 주요 도로명·역 이름표 · 건물 층수(15134735) · 기상(15084084, 제1유형) · 지형(Copernicus/AWS 필수 표기 원문)
- 관찰: 지형 고도·기상·산책로 레이어(1205_PM_39)·교량·지면 폴리곤은 정보 탭·출처 바 문자열에는 직접 없고 terms.html#sources(및 ATTRIBUTION.md) 링크로만 커버됩니다. 화면 문구 추가는 코드 변경이 필요해 이번 patch(ATTRIBUTION.md) 범위 밖입니다 — 필요 여부 확인 요청.

## patch 내역 (cowork/patches/1206_PO_28.patch)

- 기준 커밋: `683fca72` (korea-3d-map-site 라이브 main). 순수 추가 9행, 기존 문서 수정 없음.
- ① 「지면 폴리곤 레이어 (b/*/ground_m.json.gz)」 항목 신설: © OpenStreetMap contributors (ODbL 1.0), 구성 레이어 명시, 1206_PO_08(256개 지역 전체 배포), 파일 내 `source` 필드 실측값.
- ② 「명소 상세 정보·신규 장소 등록 (block.json·data/poi_index.json)」 항목 신설: 명소 이름·주소·설명·분류(한국관광공사 visitkorea 공공누리 · 국가유산포털·기관 공식 사이트 · 위키백과 CC BY-SA 보조, 근거 URL은 1206_PO_31 근거 표), 명소 좌표(1206_PO_29 등록분, OSM 개체 node/way 좌표, ODbL 1.0).
- 클린 체크아웃(683fca72)에서 `git apply --check` 통과 실측.
- 참고: 명소 상세 데이터(PO_29·PO_31)는 현재 검수 대기 상태로 라이브 반영 전입니다 — 출처 문서를 데이터 반영 전에 먼저 갖추는 patch입니다.

## 확인 요청

1. recr_m.json.gz의 정확한 용도(건물 블록 지오메트리 추정)와 ATTRIBUTION.md에 별도 항목을 둘지 여부
2. 소수 지역 전용 파일 6종(citywall_osm.json 등)의 화면 사용 여부
3. terms.html#sources에도 지면 폴리곤·명소 상세 항목이 누락되어 있는데, ATTRIBUTION.md 외에 terms.html도 함께 반영할지
4. visitkorea 공공누리(KOGL) 유형(제1유형 등) 정확한 표기
