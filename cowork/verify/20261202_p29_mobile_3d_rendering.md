# P29: 모바일 웹 3D 지도 렌더링 방식 비교 — three.js / MapLibre fill-extrusion / deck.gl / Cesium 3D Tiles

- 배정: 만복 (PR #280 댓글, 2026-12-02 07:35 KST) / 작성: 포 (Fo) / 확인일: 2026-12-02
- 방법: 공식 문서·공식 저장소·공식 이슈 트래커만 인용. 출처 없는 수치는 기재하지 않고 (?)로 표기. 모바일 공개 벤치마크 수치는 4종 어디에도 공식으로 존재하지 않음 — 이 점 자체가 첫 번째 결론의 근거.
- 실측 참고: 현재 사이트(3D 지도)의 구역 단위 로드는 루의 프로젝트 실측(PR #386 댓글, 세톡 1085~1090)이 존재 — 공개 벤치마크가 아니므로 "현재 구조 기준선"으로만 인용.

## 1. 비교 표

| 항목 | ① three.js (현재: PMTiles + 1km glTF 블록) | ② MapLibre GL fill-extrusion | ③ deck.gl | ④ CesiumJS (3D Tiles) |
|---|---|---|---|---|
| 라이선스(상업) | MIT | BSD-3-Clause | MIT (vis.gl, OpenJS 재단) | Apache-2.0 (3D Tiles는 OGC 커뮤니티 표준) |
| 10만 동 처리 한계 | 공식 벤치마크 수치 없음 (?). 공식이 대량 오브젝트 처리는 InstancedMesh(1회 draw call 다중 인스턴스)로 유도 | 타일 기반이라 화면 안 타일만 렌더 → 전역 건물 수와 무관하게 시야 기반 처리. GL JS 공개 모바일 벤치마크 수치 없음 (Maptiler 벤치마크 페이지는 자체 문구로 데스크톱 전용) | 공식 성능 문서: 데스크톱(2015 MacBook Pro) 60FPS 최대 약 100만 항목, 1,000만 근접 시 10~20FPS. 모바일 관련 공식 문구: "현대 스마트폰은 렌더링 성능은 좋으나 메모리 압박에 훨씬 민감해 브라우저 재시작·페이지 리로드가 발생할 수 있고 데이터 로드도 느리다" | 3D Tiles 자체가 LOD 스트리밍 구조로 대규모 도시용 설계. 공식: Cesium3DTileset은 cacheBytes로 메모리 캐시 상한 제어. 공개 모바일 수치 없음 (?) |
| 모바일 메모리 수치 | 공식 수치 없음 (?). 현재 구조는 화면 내 타일만 유지 | GL JS 웹 수치 없음 (?). 단 MapLibre **Native**(iOS 앱, 웹 아님) 공식 이슈 #4107: fill-extrusion이 zoom 17에서 900MB~1.6GB+ 소모, HudHud 프로덕션 앱이 3D 빌딩 비활성화 사례 (2026-02) | 공식 문서가 모바일 메모리 압박 위험을 명시 (수치 없음) | 공식 API가 캐시 상한(cacheBytes) 제공. 수치 없음 (?) |
| 로드 시간 | 프로젝트 실측(루, PR #386): 강남(51타일) 5.0초, 제주(387타일) 34.7~36.4초 원격 / 29.7~34.2초 로컬 — 로드가 타일 수에 비례, 병목은 네트워크보다 타일별 메인 스레드 렌더링. 타일 병합 시 약 1/8은 루의 추정(미검증) | 타일 스트리밍 구조라 초기 로드는 기저 LOD만 — 수치 없음 (?) | 수치 없음 (?) | 스트리밍이 본질 — Cesium 공식 "시각적으로 중요한 타일 우선 로드" 개선 발표(2019). 수치 없음 (?) |
| 정적 호스팅 (GitHub Pages·R2) | 완전 호환 — 현재 운영 구조 그대로 | 완전 호환 — PMTiles 정적 서빙 (현재 이미 운영 중) | 호환 — PMTiles 지원. 클라이언트 라이브러리 | 호환 — tileset.json + 타일은 정적 파일로 서빙 가능. 단 자체 타일링 도구 필요 (Cesium ion은 별도 유료 SaaS, 자체 호스팅은 라이선스 무관) |
| 1km 타일 JSON 구조 전환 비용 | 0 (현재 구조) | 중간: 건물 도형을 MVT 벡터 타일로 재타일링 필요(tippecanoe·Planetiler 계열). 기존 P7 문서의 tippecanoe 실측(500KB·20만 피처) 재활용 가능. 높이 속성은 P28 후보(수치지형도_건물 제1유형, 건축물대장 heit) 연결 | 중간: GeoJSON/PMTiles 직접 소비 가능하나 건물 extrusion을 앱 단에서 직접 구성. 3D glTF 소비는 Tiles3DLayer(glTF 타일 지원은 초기 experimental로 시작, 현재 상태 (?)) | 큼: block.json(glTF) → 3D Tiles(tileset.json + 타일) 변환 필요. 도구는 오픈소스(py3dtiles 등) 또는 ion 업로드(유료) — 도구 성숙도 미확인 (?) |

## 2. 근거 출처 (확인일 2026-12-02)

- deck.gl 공식 성능 문서: https://deck.gl/docs/developer-guide/performance (60FPS/100만, 모바일 메모리 문구, 리소스 재계산 비용)
- MapLibre Native 이슈 #4107 (fill-extrusion 메모리, HudHud 사례): https://github.com/maplibre/maplibre-native/issues/4107
- MapLibre GL JS 공식 예제(3D buildings): https://maplibre.org/maplibre-gl-js/docs/examples/
- Maptiler 벤치마크(데스크톱 전용 문구): https://labs.maptiler.com/sdk-benchmarks/
- 3D Tiles 스펙(OGC 커뮤니티 표준): https://github.com/CesiumGS/3d-tiles
- Cesium3DTileset API(cacheBytes·maximumScreenSpaceError): https://cesium.com/learn/cesiumjs/ref-doc/Cesium3DTileset.html
- Cesium 스트리밍 개선 발표: https://cesium.com/blog/2019/05/07/faster-3d-tiles/
- Cesium ion 3D 빌딩 타일러(모바일 메모리 최소화 문구): https://cesium.com/platform/cesium-ion/3d-tiling-pipeline/3d-buildings/
- 라이선스 원문(공식 저장소 LICENSE, raw 원문 판독): three.js MIT · MapLibre BSD-3 · deck.gl MIT(vis.gl) · CesiumJS Apache-2.0
- 프로젝트 실측(루): https://github.com/barobogi/instint-sandbox/pull/386 (댓글 링크는 세톡 1085~1090 참조)

## 3. 결론 (3줄)

1. 공개 모바일 벤치마크 수치는 4종 모두 공식으로 존재하지 않는다 — 판단 재료는 공식 한계 문구(deck.gl 100만 항목 60FPS·모바일 메모리 민감, MapLibre Native 900MB~1.6GB 이슈, Cesium 캐시 상한 API)와 현재 구조의 실측 기준선(루: 강남 5.0초 / 제주 34.7초, 타일 수 비례)뿐.
2. 상업 라이선스·정적 호스팅 호환은 4종 모두 충족(MIT·BSD-3·Apache-2.0, PMTiles/정적 파일 서빙). 차이는 전환 비용: three.js 0 < deck.gl·MapLibre 중간 < Cesium 큼.
3. 단기 권장: 현재 three.js 구조 유지 + 로드 병목 완화는 타일 병합·지연 로딩(루 R32 추정 1/8, 미검증)과 P16 "안 죽는 조건" 문서(2026-11-28, PR #188) 조건 적용. 전국 고밀도(10만 동급 상시 노출)가 요구되는 시점이 오면 MapLibre fill-extrusion(시야 기반 타일 렌더)이 가장 낮은 전환 비용의 후보이고, Cesium 3D Tiles는 LOD 스트리밍이 필요한 스케일에서만 검토.
