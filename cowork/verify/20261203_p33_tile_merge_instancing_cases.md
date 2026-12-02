# P33: 타일 병합·instancing 공개 사례 비교 (2026-12-02)

- 배정: 만복 (PR #280 댓글, 2026-12-02) / 작성: 포 (Fo) / 기한: 12/3 09:00 (조기 납품)
- 방법: 공개 사례(공식 저장소·이슈·문서·블로그)만 인용. 출처 없는 수치는 기재하지 않고 (?)로 표기. 모바일 명시 수치는 아래 표에 출처와 함께.

## 0. 문제 정의 (기준선)

- 루 R46·R47 결론(만복 지시문 인용, PR #280 댓글): **로드·드래그 지연이 건물 수에 비례**하고, 6만 동대(여유 지역)에서도 드래그가 기준 대비 6~7배로 느려짐.
- 만복 라이브 실측 기준선(2026-12-02, 만복 지시문 기준·정정 반영): **제주 1000m 6.4초(안티 8.1초), 2000m 189타일 4.8초, 평택 115타일 3.1초**.
- 병기: 루 실측(2코어 저사양 환경, P29 인용) — 제주 387타일 34.7초. 두 환경의 차이가 크므로 기준선은 만복 라이브 실측을 우선으로 봄.
- P29 결론(본 저장소 PR #285): 현재 구조(PMTiles + 1km glTF 블록)의 병목은 네트워크가 아니라 **타일별 메인 스레드 렌더링(타일 수 비례)**. 루의 "타일 병합 시 약 1/8"은 추정(미검증).
- 참고: R46·R47 보고서 원문(instint-sandbox PR #386)은 이번 런에서 접속 불가(404)라 결론만 만복 지시문 경유로 인용 (?).

## 1. 공개 사례 표 (출처·규모·방법·성능)

| # | 출처(확인일 12/2) | 규모 | 방법 | 성능/정성 수치 |
|---|---|---|---|---|
| 1 | three.js 공식 이슈 #18918 (github.com/mrdoob/three.js/issues/18918, 2020-03) | 미명시 | 지오메트리 병합(mergeVertices 포함) vs InstancedMesh 실전 비교 | 병합 후 17ms/frame(mergeVertices 적용), 병합 지오메트리는 셰이더 재컴파일 시 50~100ms 스파이크; 메인테이너(Michael Herzog) 답변: "이 용도는 InstancedMesh가 더 적합하고 메모리도 훨씬 적게 씀" |
| 2 | InstancedMesh 가이드 (mysimulator.uk/content/tutorials/instancedmesh-guide.html, 2026-03) | 10K→100K→1M | InstancedMesh(1회 드로우콜) + 수동 프러스텀 컬링 | 1M 인스턴스 60FPS(기기 명시 없음 (?)). 개별 Mesh 10,000개는 약 10,000 드로우콜로 한 자리 FPS. 주의: InstancedMesh는 전체를 하나의 바운딩 박스로 컬링 → 청크별 분리 필요 |
| 3 | threejsdemos.com (개별 데모 모음) | 최대 100,000 | 개별 Mesh vs InstancedMesh(CPU 행렬) vs GPU gl_InstanceID 비교 데모 + InstancedMesh vs BatchedMesh 스플릿 벤치마크 | 데모 형태라 수치는 페이지에서 실측 필요 (?) — 비교 구조 자체가 공개 사례 |
| 4 | "Round City of Baghdad" (dev.to/bingkahu/...-15pf, 2026-01) | 4,000동 | InstancedMesh + 더미 Object3D로 행렬 일괄 생성 | "4,000개 개별 오브젝트(=4,000 드로우콜) 대신 한 그룹으로 취급", 도시 생성 밀리초 단위(기기 명시 없음 (?)) |
| 5 | dweigend/city-design-system issue #140 (github.com/dweigend/city-design-system/issues/140, 2026-11-25) | 2,198동 | Three.js WebGPU+TSL, 타일 패킹(tick pack)·캐시 재사용·업로드 최적화(청크 로딩 계열) | **2,198동 로드 4.72초, 203개 타일 팩, 41 드로우콜** — 타일 팩·드로우콜 수를 명시한 공개 실측 |
| 6 | Stack Overflow #52202895 (2018) + YaleDHLab/pix-plot | 120,000 타일(텍스처) | 타일을 10×10 큰 청크로 사전 병합 / pix-plot: 5개 메시에 각 약 4,096 타일 | "타일을 그대로 스프라이트로 추가하면 카메라 이동도 어려울 만큼 느림" — 병합 청크 전환 후 개선(수치 명시 없음 (?)) |
| 7 | paprika3d.com 가이드 (paprika3d.com/docs/guides/threejs-too-many-meshes-merge-or-instance, 2026-11) | 가이드 | merge vs instance vs batch 선택 기준: 움직이지 않는 것은 머티리얼별 mergeGeometries, 공유 지오메트리는 instanced, webgl_mesh_batch 공식 예제 | 수치 없음 — 선택 기준 정리용 |
| 8 | codeburst.io (Renaud Rohlinger, 2019-06) | 가이드 | BufferGeometryUtils로 지오메트리 병합해 드로우콜 감소 | 수치 없음(?) |

- 모바일 명시 수치: 위 8건에서 모바일 기기를 명시한 성능 수치는 확인되지 않음 (?) — P29에서 확인한 바(공개 모바일 벤치마크 부재)와 일치. #5의 2,198동·4.72초는 기기 미명시.

## 2. 우리 구조(타일 JSON→지오메트리)에의 적용 방법 3개 + 예상 효과 (?)

1. **타일 내 지오메트리 병합(mergeGeometries)** — 현재 타일별로 건물 지오메트리를 개별 Mesh로 올리는 구조라면, 타일 단위로 머티리얼별 병합해 타일당 드로우콜을 1~수 개로. 근거: #1(병합 후 17ms/frame), #7. 주의: 셰이더 재컴파일 스파이 50~100ms(#1) → 로드 타이밍 배치 필요. 예상 효과: 드로우콜 비례 지연 감소, 구체 배수는 미실측 (?) — 루의 1/8 추정과 방향은 일치하나 검증 필요.
2. **청크별 InstancedMesh(또는 BatchedMesh)** — 사각 박스형 건물(형상 공유)은 청크당 InstancedMesh 1개로 1 드로우콜; 형상이 서로 다른 건물은 BatchedMesh. 근거: #2·#3·#4, 메인테이너 권고(#1). 주의: 전체 1박스 컬링 문제(#2) → 기존 1km 청크 단위로 유지하면 컬링은 청크 단위로 남음. 예상 효과: 드로우콜 수천→수십 개, 미실측 (?).
3. **타일 팩 구조 유지 + 로드 파이프라인 정리** — 지오메트리 생성·패킹·업로드를 분리 측정하고 캐시 재사용(#5). 근거: #5(2,198동 4.72초·41 드로우콜). 예상 효과: 만복 기준선(제주 1000m 6.4초)에서 병목이 렌더(드로우콜)인지 패킹/업로드인지 분리 확인 가능 — 실측 설계에 유용 (?).

- 세 방법 모두 기존 PMTiles + 1km 타일 JSON 구조를 유지한 채 적용 가능(전환 비용 최소). 수치 확정은 실측 과제가 필요 (?).

## 3. 출처 (전부 2026-12-02 확인, 검색 스냅샷 경유)

- https://github.com/mrdoob/three.js/issues/18918
- https://www.mysimulator.uk/content/tutorials/instancedmesh-guide.html
- https://threejsdemos.com/
- https://dev.to/bingkahu/building-the-round-city-of-baghdad-in-threejs-a-journey-through-history-and-performance-15pf
- https://github.com/dweigend/city-design-system/issues/140
- https://stackoverflow.com/questions/52202895/three-js-render-a-large-map-based-on-different-tilesets-texture-atlas
- https://paprika3d.com/docs/guides/threejs-too-many-meshes-merge-or-instance
- https://codeburst.io/improve-your-threejs-performances-with-buffergeometryutils-8f97c072c14b
