# 1211_PO_10 — 지역 페이지 256곳 접속 전수

결론: b/<코드>/ 와 b/<코드>/block.json 은 256곳 전부 200(어긋남 없음). 어긋난 것은 ① 페이지가 fetch하는 tiles_1000m/tiles_manifest.json 이 256곳 전부 404, ② 제목 지역명 254곳이 시·도 접두어 포함으로 regions.json name 과 불일치, ③ tiles_1000m/ground_manifest.json 을 11110·11215 만 404.

## 측정 조건
- 대상: 라이브 https://barobogi.github.io/korea-3d-map-site/ (만복 지정 라이브 기준, 스냅샷 시각 아래 명시)
- 실측: 2026-12-11 19:00~19:28 KST, 요청 간격 0.55초 이상(지시 0.5초 이상 충족), UA "PO-1211-PO10/1.0", 총 요청 약 1,290회
- 방법: data/regions.json 의 코드 256개 순서대로 ① GET b/<코드>/ (200 여부) ② 페이지 HTML 에서 fetch 대상 .json 경로 추출 후 각각 GET (200 여부) ③ b/<코드>/block.json 직접 GET ④ <title> 지역명과 regions.json name 비교. 코드별 전수 실측은 data.json 참조.

## 어긋난 것만 (표)

| 항목 | 대상 | 내용 |
|---|---|---|
| tiles_manifest.json 404 | 전체 256곳 | 모든 지역 페이지가 fetch('tiles_1000m/tiles_manifest.json') 하나 파일이 없음(전 지역 동일 404). 사이트 전반 사항이라 지역별 나열 생략 |
| 제목 지역명 불일치 | 254곳 | 제목이 "<시·도> <지역명> 3D 지도" 형태로 시·도 접두어를 포함(regions.json name 은 접두어 없음). 전남 지역 접두어는 "전라남도/광주" 표기. 예: 서울특별시 중구 / 경기도 평택시 / 세종특별자치시 세종시 / 전라남도/광주 목포시 |
| 제목 예외 | 11110 종로구, 11215 광진구 | 접두어 없이 name 과 일치. 타 254곳과 패턴이 다름 |
| ground_manifest.json 404 | 11110, 11215 | fetch 대상 404. 나머지 254곳은 200 |
| block_legacy_rich.json | 11110 만 참조 | 11110 만 HTML 에서 fetch 하며 파일 200. 나머지 255곳은 HTML 참조 없음(파일 자체는 11110 외 404 이나 미참조라 페이지 오류 아님 — 영향 판단은 만복 확인 (?) |

## 정상 확인 (어긋남 없음)
- b/<코드>/ 페이지: 256/256 → 200
- b/<코드>/block.json: 256/256 → 200
- weather.json·labels_hierarchy.json·water_meshes.json: HTML 에 fetch 가 있는 페이지 전부 200

## 확인 불가 (?)
- block_manifest.json·model_lod2.gltf: 블록 단위 동적 경로(base = def.dir)로 해석되어 정적 전수 확인 불가
- tiles_manifest.json 404 의 실영향: 11110 은 block_legacy_rich.json(200)으로 후속 로딩이 관측됨. 신형 페이지의 폴백 경로는 동적 fetch(u)로 정적 판독 불가 → 판단은 만복 (?)
- 페이지 템플릿 2종 혼재 관측: 11110(구형: legacy rich + 블록 매니페스트 로더) vs 그 외(신형: tiles 매니페스트 로더). 11110·11215 의 제목·ground_manifest 편차와 연관 가능성 (?)

