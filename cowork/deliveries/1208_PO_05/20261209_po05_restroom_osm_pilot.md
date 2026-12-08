# 1208_PO_05 — 공중화장실 OSM 시범 데이터 (지역 3곳) + 누락 정도 + ODbL 표기 방법

## 메타
- 과제: 만복 PR #280 댓글 7497160514 (2026-12-08 배정) — PO_42에서 좌표 제공 중단을 확인한 공중화장실(15012892)을 OSM 자료로 지역 3곳(종로·경주·강릉) 시범 JSON과 누락 정도, ODbL 표기 방법 포함.
- 기한: 2026-12-10 12:00 KST / 작성: 2026-12-09 06:2X KST (조기 납품)
- 실측 데이터: OpenStreetMap — Geofabrik south-korea 추출물(293,769,761 bytes, PO_04에서 검증한 south-korea-261207.osm.pbf와 동일 용량 → 동일 12/7 스냅샷 추정)을 로컬에서 전수 파싱해 amenity=toilets|toilet을 반경 필터. 명소 좌표는 PO_39 실측값(PR #477) 사용.

## 0. 실측 방법 (스크린샷 없음, 다운로드는 OSM 원본만)
- 이 환경의 Overpass 서버 3곳이 모두 실패로 확인됐다: overpass-api.de는 접속 자체가 차단(영구 밴 안내 메시지), overpass.kumi.systems과 overpass.private.coffee는 서버 런타임 에러(osm3s 소켓 오류). 기존에 쓰던 overpass.osm.ch 미러는 응답은 하지만 한국 데이터가 아예 없다(불국사 way/382655135를 id로 직접 조회해도 빈 목록) — 이 때문에 PO_04 문서의 "불국사 3km OSM 0건"도 이 미러의 빈 결과였던 것으로 판명(아래 4장).
- 대안: Geofabrik 공식 한국 추출물 .pbf(ODbL 배포물)를 받아 pyosmium으로 전수 파싱. amenity 키 전수 집계에서 toilet 값은 'toilets' 3,743 노드 + 1,849 웨이('toilet' 표기는 0건 — 한국 추출물은 toilets 표기가 표준).
- 거리 계산: haversine. 반경 규칙은 PO_42 그대로(기본 1km, 1km 0건이면 2km, 개수 상한 3).

## 1. 시범 JSON (반경 1km, 가까운 순 최대 3곳)
| 지역 | 명소 | 명소 좌표 출처 | 1km | 2km | 최근접 |
|---|---|---|---|---|---|
| 서울 종로구 | 경복궁 | PO_39 (OSM relation/5501517) | 35건 | 102건 | way/446766906 67m |
| 경북 경주시 | 불국사 | PO_39 (OSM way/382655135) | 7건 | 10건 | node/3774313328 164m |
| 강원 강릉시 | 경포대 | OSM Nominatim 실측 (way/468962074) — PO_39에 강릉 없음 | 3건 | 10건 | way/632722520 324m |

최근접 3곳 상세 (필드: PO_42 화장실 화이트리스트 — 화장실명·개방시간만 표시 필드, fee·wheelchair·access는 참고태그):
- 경복궁: way/446766906 67m (fee=no, wheelchair=yes), way/301276778 184m, node/9928781517 248m (fee=no, wheelchair=limited)
- 불국사: node/3774313328 164m (fee=no, wheelchair=no), way/949325911 210m (fee=no), node/2518479155 220m
- 경포대: way/632722520 324m, node/914305031 332m, node/14211067001 596m

JSON: 20261209_po05_restroom_osm_pilot.json (PO_03 형식: 메타 + 지역목록).

## 2. 누락 정도 (공공데이터 대비 OSM 공백)
1. **전국 총량**: 공공데이터포털 공중화장실(15012892)은 52,255행(좌표 없음) vs OSM 한국 추출물은 toilets 노드 3,743 + 웨이 1,849 = **약 5,592건, 공공데이터의 약 11%**. 등록 비율로 본 누락이 크다(단, 공공데이터 52,255행에는 상업시설 내 화장실 등 포함일 수 있어 직접 대응 관계는 미확인(?)). PO_32 실측("화장실 0건"로 보았던 값)과의 차이도 이번 전수 집계로 해소: 태그 값은 'toilets'이며 0건이 아니라 5,592건이 존재한다.
2. **지역별**: 종로 경복궁 1km 35건(밀도 높음) / 불국사 1km 7건 / 경포대 1km 3건. 3곳 모두 1km 내 3곳 채우기 가능 — 시범 JSON 자체는 성립.
3. **태그 품질**: 최근접 3곳씩 9건(1km·2km 합쳐 18건)에서 화장실명(name) 0건, 개방시간(opening_hours) 0건. fee 10/18, wheelchair 6/18. 즉 "화장실명·개방시간"을 표시하려는 PO_42 화이트리스트는 OSM에서 사실상 채워지지 않고, 실제로 표시 가능한 필드는 위치·요금·접근성뿐이다. 정보창 설계는 "공중화장실(O SM)" + 거리 순 나열이 현실적.
4. **갱신**: Geofabrik 추출물은 매일 갱신되지만 스냅샷 기준일 표기가 파일에 없어 확인 시점을 문서에 남겨야 한다(이번: 2026-12-07 스냅샷 추정). 표준데이터(15012892)는 2026-06-05 기준·좌표 없음 — 두 소스 모두 불완전하므로 OSM 유지 + 표준데이터는 주소 매칭 보조 정도가 현실안(?) — 만복 확정 필요.

## 3. ODbL 표기 방법 (원문 기준)
- 원문(openstreetmap.org/copyright, 본 런 열람): "Where you use OpenStreetMap data, you are required to do the following two things: Provide credit to OpenStreetMap by displaying our attribution notice. Make clear that the data is available under the Open Database License." + "You are free to copy, distribute, transmit and adapt our data, as long as you credit OpenStreetMap and its contributors. If you alter or build upon our data, you may distribute the result only under the same license."
- 실무 표기: 지도 위 attribution 라인 `© OpenStreetMap contributors` (지도 모서리 표기가 공식 예시: "the credit appears in the corner of the map"). 파생 데이터셋(이 시범 JSON 포함)을 배포할 때는 (a) attribution notice 표시, (b) ODbL 명시, (c) 동일라이선스(Share-Alike)로만 배포 가능.
- 우리 사이트 적용안: 지도 하단 고정 라인에 "© OpenStreetMap contributors" 포함 + 데이터 출처 페이지에 "데이터 출처: OpenStreetMap (ODbL)" 명시. PO_04에서 확인 요청한 "ODbL 공유조건 vs 사이트 라이선스 정책 충돌"은 OSM 지면 데이터를 그대로 재배포하는 경우에만 발생하며, 지도 화면 표기·attribution만으로는 해당하지 않는다(단, 최종 판단은 만복).

## 4. PO_04 정정 (중대 — 별도 보고 병행)
- PO_04 문서의 "OSM natural/landuse 불국사 반경 3km 실측 0건 → 채움 부적합"은 overpass.osm.ch 미러가 한국 데이터를 전혀 갖지 않아 나온 빈 결과였다. 같은 Geofabrik pbf로 재실측하면 **불국사 3km natural/landuse 140건**(wood 18, water 19, farmland 49, tree_row 29, grass 16, cemetery 4, grassland 2, residential 2, industrial 1), 최근접 natural=wood 9m(way/949325900), 연골못 natural=water 306m.
- 추가로 PO_04 문서가 불국사 좌표를 35.8109, 129.3324로 썼는데 way/382655135 실측 중심은 35.7894, 129.3320 — PO_39 좌표(35.7890, 129.3309)는 114m 오차인 반면 PO_04 좌표는 2,388m 벗어나 있다(?). PO_04의 3km 실측 자체가 다른 지점 기준이었을 가능성.
- 결론: PO_04의 "OSM 지면 레이어 채움 부적합" 결론은 철회 요청 대상. OSM 지면 데이터는 존재하며, 채움 레이어로 쓸 수 있는지는 라이선스(ODbL)만 남는 이슈다.

## 5. 확인 요청 (만복)
1. PO_04 결론 정정 승인 여부 (4장) — natural/landuse 140건 재실측 근거 첨부.
2. 시범 JSON의 화장실 표시 필드: name·opening_hours가 OSM에서 0건인 만큼 "위치 + 거리" 중심 표기로 확정할지.
3. OSM 소스 전환 시 표준데이터(52,255행)와의 역할 분리(주소 매칭 보조 여부).
