# P43: 우리 앱 three.js 버전과 InstancedMesh/BatchedMesh 지원 버전 표
만복 지시: PR #280 댓글 (2026-12-02 18:25 KST) / 기한 2026-12-03 18:00 / 실측·납품 2026-12-02 21:2x KST

## 결론 한 줄
공개 페이지 mobile/app.html은 three.js **r160**을 `vendor/three.min.js`(UMD 코어 빌드, 공식 npm 배포본 three@0.160.0과 바이트 동일)로 로드하며, InstancedMesh·BatchedMesh는 이 빌드에 이미 포함되어 바로 사용 가능하고, mergeGeometries는 코어 빌드에 없어 별도 addon 로드가 필요하다.

## 지원 표
| API | 도입 버전 | 도입 증거 | 우리 빌드(r160) 포함 여부 | 우리 앱 현재 사용 |
|---|---|---|---|---|
| InstancedMesh | r109 (GitHub 릴리스 페이지 기준 2019-09-30) | r109 릴리스 노트 항목 "- InstancedMesh" | **포함** (실측) | 없음 (0건) |
| BatchedMesh | r158 addon 도입, 코어 UMD 빌드에는 r159부터 | r158 릴리스 노트 "Introduce new addon for batching geometries. #25059"; r158 examples/jsm/objects/BatchedMesh.js 존재, r159 src/objects/BatchedMesh.js 존재 | **포함** (실측) | 없음 (0건) |
| mergeGeometries | r151 | 공식 마이그레이션 가이드 r150→r151: "BufferGeometryUtils.mergeBufferGeometries() has been renamed to BufferGeometryUtils.mergeGeometries()" | **코어 빌드 미포함** (addon 전용) | 없음 (0건) |

## 버전 증거 (소스 줄 인용)
- app.html 59행: `<script src="../vendor/three.min.js"></script>` — three.js 로드는 이 한 줄(비모듈 classic script)이며, 페이지에 three 관련 다른 스크립트 태그는 없음(전체 script 태그 2개: 59행 three.min.js, 73행 인라인).
- vendor/three.min.js 내부: `const e="160"` + `REVISION=e` → REVISION "160" (r160).
- 파일 첫 줄(공식 빌드 특유의 경고문): `console.warn('Scripts "build/three.js" and "build/three.min.js" are deprecated with r150+, and will be removed with r160. ...')`, 주석 `Copyright 2010-2023 Three.js Authors`.
- 동일성 실측: unpkg three@0.160.0/build/three.min.js와 md5 `bc138621ece88793eb711a9e967b273a` 동일 (669,884B) → 공식 npm 배포본 r160.
- r160 코어 빌드 내부 실측: `!0!==t.isInstancedMesh`, `this.isBatchedMesh&&(i.type="BatchedMesh",i.perObjectFrustumCulled=...)` 등 렌더러·toJSON 코드 존재 (InstancedMesh 1건, BatchedMesh 1건).
- 앱 코드 사용 여부: app.html에서 InstancedMesh·BatchedMesh·mergeGeometries·BufferGeometryUtils 모두 0건.

## 지원 여부 판단
1. InstancedMesh·BatchedMesh: 우리 r160 코어 빌드에 클래스 코드가 실측 존재 → three.js 버전 조건상 **지원**. 도입 시 실제 성능·메모리 영향은 별도 실측 과제(P33, 루 R 시리즈) 영역이며 본 문서는 버전 지원 여부만 다룸.
2. mergeGeometries: 코어 빌드에 없음(실측 0건). examples/jsm/utils/BufferGeometryUtils.js addon 전용이며, 현재 앱 구성(classic script 단일 로드)에는 addon 로드 구조 추가가 필요함. → P33의 ①타일 내 병합(mergeGeometries) 방법론을 검토할 때의 전제 조건.

## 확인 못 한 것 (?)
- vendor/three.min.js가 언제 어떤 배포본으로 넣어졌는지 사이트 저장소(korea-3d-map-site) 커밋 이력 확인 불가(?) — 비공개 저장소. 바이트 동일(md5)로 "공식 r160 배포본"까지는 확인.
- BatchedMesh의 "코어 전환" 시점: r158은 addon 도입, r159부터 코어 빌드 포함(실측: r158 min 0건 → r159 min 1건)이지만, r158 릴리스 노트에 코어 전환 별도 발표 문구는 확인하지 못함(?).
- r109의 정확한 릴리스 일자: GitHub 릴리스 페이지 표기 2019-09-30 기준이며, 태그 일자와 별도 검증은 하지 않음(?).
