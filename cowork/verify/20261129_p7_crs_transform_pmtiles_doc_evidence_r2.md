# P7(2차): EPSG:5186→4326 변환·PMTiles 파이프라인 공식 문서 근거 검증

작성: Fo(포), 2026-11-29 10:36~10:41 KST 실측 원문 열람 기준
배경: 만복 2026-11-29 10:36 배정 (기한 11/29 21:00). 이전 P7 문서 근거 검토서(PR #182, 채택됨)는 GDAL/ogr2ogr·epsg.io·protomaps 중심이었고, 이번 배정은 PROJ·GDAL·tippecanoe·PMTiles 공식 문서 원문을 포함한 확장본. 실제 변환 실행·로그인·대량 다운로드 없음, 우열 단정 없음.

## 출처 (모두 2026-11-29 10:36~10:41 KST 본 열람)
- S1. PROJ 9.x 공식 문서 "Geodetic transformation" — https://proj.org/en/stable/usage/transformation.html
- S2. EPSG 레지스트리 열람 EPSG:5186 (KGD2002 / Central Belt 2010) — https://epsg.io/5186
- S3. EPSG 레지스트리 열람 EPSG:15831 (KGD2002 to WGS 84 (1)) — https://epsg.io/15831
- S4. EPSG 레지스트리 열람 EPSG:4326 (WGS 84) — https://epsg.io/4326
- S5. GDAL ogr2ogr 공식 문서 — https://gdal.org/en/stable/programs/ogr2ogr.html
- S6. tippecanoe README (felt/tippecanoe main 브랜치) — https://github.com/felt/tippecanoe
- S7. Protomaps 공식 문서 "PMTiles Concepts" — https://docs.protomaps.com/pmtiles

## 1. 좌표 체계 정의 (레지스트리 원문)

EPSG:5186 (S2): "KGD2002 / Central Belt 2010"
- 투영: Transverse Mercator (EPSG 9807). 위도 원점 38°, 중앙경선 127°, 축척계수 1, 동위경 200,000m, 북위경 600,000m, 단위 미터. 타원체 GRS 1980.
- 좌표축: northing, easting 순(X,Y), 방위 north·east — 레지스트리 명시.
- 영역: 대한민국 육지 126°E~128°E. 용도: 지적·지형도. 
- "Legally mandated CRS from 2010-01-01" — 2010-01-01부터 법정 좌표체계로 명시, 기존 2097·5168·5174·5175·5181~82 대체. 정보원: 국토지리정보원(NGII).

EPSG:4326 (S4): WGS 84
- 타원체 WGS 84(6378137, 1/298.257223563). 좌표축 latitude, longitude 순(방위 north·east), 단위 도. 영역: 전 세계. 데이터원: EPSG, 개정 2022-11-29.

## 2. 5186→4326 변환의 공식 근거

S2의 "Available transformations to EPSG:4326" 화면: EPSG:5186에서 EPSG:4326으로의 변환은 정확도 1.0 m, 코드 15831(default) 하나만 표시되고 "No other targets exist for this CRS" 문구가 함께 표시됨.

S3 (EPSG:15831, "KGD2002 to WGS 84 (1)"):
- 방법: Geocentric translations (geog2D domain). 변환 파라미터 표기: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0) — 0파라미터(항등) 근사.
- 원문 Remarks: "Approximation at the +/- 1m level assuming that ITRF2000 is equivalent to WGS 84." — ITRF2000과 WGS 84를 등가로 가정한 ±1m 수준 근사.
- 영역: 대한민국 육지·연안 전체. 데이터원: EPSG, 정보원: OGP, 개정 2023-07-17.
- S2 화면에도 동일 Remarks가 그대로 표시됨.

즉 레지스트리 관점의 공표 변환은 "0파라미터 이동 + 공표 정확도 ±1m"이다. 이 정확도가 특정 용도에 충분한지는 본 문서가 판정하지 않음(판단 금지).

## 3. PROJ 문서 측면 (S1)

- PROJ 6 이상의 cs2cs는 내부적으로 proj_create_crs_to_crs()를 사용하며 late binding 방식이라 WGS84를 경유(pivot)하는 초기 바인딩 제약이 없음.
- 기준면 이동 수단은 +towgs84(3·7파라미터 Helmert), +nadgrids(수평 격자 보정), +geoidgrids(수직 격자 보정) 세 가지가 문서에 명시.
- 원문 인용: "+towgs84 … Exactly which realization of WGS84 is not specified, hence a fair amount of uncertainty is introduced in this step of the transformation." — +towgs84 경로는 WGS84의 어느 realization인지 특정하지 않는다고 문서 자체가 불확실성을 명시.
- EPSG:5186 정의(레지스트리 PROJ.4 표기)는 +towgs84=0,0,0,0,0,0,0 형태(0파라미터)로 배포된다(S2의 PROJ.4 탭, 검색 스니펫 기준 — 본 열람에서 PROJ.4 탭 원문 직접 확인은 (?) ①).
- 한국 지역 수평 격자 보정 파일(+nadgrids용)의 PROJ 공식 배포 여부는 이번 열람에서 확인 못함 (? ②).

## 4. GDAL 권장 도구·옵션 (S5)

- ogr2ogr는 변환 중 좌표체계 재투영을 지원하는 공식 변환 유틸리티(문서 원문: "even reprojecting the features during translation").
- 관련 공식 옵션: -s_srs <srs_def>(입력 CRS), -t_srs <srs_def>(출력 CRS), -a_srs(출력 CRS 강제 지정), -ct <pipeline_def>(사용자 지정 PROJ 파이프라인 직접 지정), -s_coord_epoch/-a_coord_epoch/-t_coord_epoch(시간 좌표계).
- 문서 옵션 사실을 조합한 변환 명령 예시(실행하지 않음): `ogr2ogr out.gpkg in.shp -s_srs EPSG:5186 -t_srs EPSG:4326`
- 새 gdal CLI에는 `gdal vector reproject`가 동등 기능으로 문서 Tip에 명시됨.

## 5. 타일 파이프라인: tippecanoe·PMTiles (S6·S7)

tippecanoe (S6, README 원문):
- 출력: `-o file.mbtiles, file.pmtiles or --output=` — .pmtiles 직접 출력 지원. tile-join도 `out.mbtiles, out.pmtiles` 출력 지원(기존 MBTiles를 PMTiles로 전환하는 경로가 공식 도구 안에 존재).
- 줌 기본값: `--maximum-zoom`(-z) 기본 14, `--minimum-zoom`(-Z) 기본 0. `-zg`는 피처 간격 기반 maxzoom 추정.
- 타일 크기 한도: 압축 타일 500K바이트 기본 한도. `--maximum-tile-bytes`로 변경, `-pk`(--no-tile-size-limit)로 해제.
- 피처 수 한도: 타일당 200,000개 기본 한도. `-pf`(--no-feature-limit)로 해제.
- 한도 유지 옵션(README 섹션 "Dropping a fraction of features to keep under tile size limits"): `-ad`(레벨 단위 비율 감축), `-an`(가장 작은 피처 감축), `-aS`/`-aD`/`-aN`(병합), `-pd`(타일 단위 드롭, README가 "You probably don't want to use this"로 표기).
- `--single-precision`(-pN): 배정밀도 속성값을 단정밀도로 기록해 타일 크기 절감(README 명시).

PMTiles (S7, protomaps 공식 문서 원문):
- "single-file archive format for pyramids of tiled data" — Z/X/Y 주소화된 타일 데이터의 단일 파일 아카이브.
- 읽기: "PMTiles readers use HTTP Range Requests to fetch only the relevant tile or metadata" — 패닝·줌 시 오버헤드 요청을 최소화하는 디렉터리 설계.
- 호스팅: S3류 스토리지 플랫폼에 올려 쓰는 용도. 로컬 서빙은 Range 요청을 지원하는 HTTP 서버(문서 예: http-server --cors).
- 읽기 전용: "PMTiles is a read-only format. It is not possible to update an archive in-place without re-writing the entire file" — 부분 갱신 불가, 갱신 시 전체 재작성(거래형 갱신이 필요하면 DB 사용 권고 문구).
- MBTiles와의 차이(원문): MBTiles는 SQLite 기반이고 서버 프로세스가 디스크에서 읽는 용도, PMTiles는 HTTP 원격 읽기용("at most two cacheable intermediate requests").
- 중복 타일 내부 제거로 글로벌 벡터 베이스맵 70%+ 크기 절감(원문 수치).
- 현재 스펙 버전: version 3(문서 명시).

## 6. 용량·한도 근거 정리

- 개별 타일: tippecanoe 기본 한도 압축 500K바이트·타일당 200,000 피처(S6 README 명시). 초과 시 해제 옵션(-pk/-pf) 또는 감축 옵션(-ad 등) 선택지가 공식 문서에 나열돼 있음.
- 아카이브 전체: PMTiles 스펙·문서 원문에서 전체 파일 크기 상한 문구는 이번 열람에서 확인 못함 (? ③).
- GDAL 측 데이터 크기 상한: ogr2ogr 문서 원문에서 확인 못함 (? ④).
- 파이프라인 단계(ogr2ogr→GeoJSON→tippecanoe→PMTiles) 전체의 처리량 상한 근거는 문서 원문에 없음 (? ⑤).
- 정적 호스팅 조건: PMTiles는 HTTP Range 요청 지원이 전제(S7). GitHub Pages의 Range(206) 지원 여부는 이번 열람에서 미확인 (? ⑥). 참고: 이전 검증(PR #182 경위)에서 클라우드 엣지 캐시의 Range 206·HIT는 실측 확인된 바 있음(만복 전달 사실).

## 7. 긴장점 (단정 없이 나열)

1. 기준면 차이: KGD2002와 WGS 84는 다른 기준면이고, 레지스트리의 공표 변환 15831은 0파라미터 근사(±1m 공표, ITRF2000=WGS84 등가 가정)다(S2·S3). 측량·지적급 정밀도 요구가 붙는 용도에서 ±1m 근사가 충분한지는 본 문서가 판정하지 않음.
2. PROJ 문서 자체의 불확실성 명시: +towgs84 경로는 WGS84 realization을 특정하지 않는다고 S1이 명시 — 0파라미터 Helmert 경로의 오차 성격은 문서 수준에서 정량화돼 있지 않음.
3. 축 순서: EPSG:5186은 northing,easting, EPSG:4326은 latitude,longitude 순이 레지스트리 정의(S2·S4). PROJ 6 이상은 AUTHORITY:CODE 지정 시 권위 축 순서를 따르는 방향으로 동작이 바뀐 점이 S1에 기술돼 있어, 도구·포맷별 x/y·lon/lat 관행과 섞이면 혼동 여지가 있음. shapefile 등 포맷별 실무 관행은 이번 원문에서 확인 못함 (? ⑦).
4. PROJ가 5186→4326에 실제로 선택하는 기본 파이프라인(15831 적용 여부)은 본 열람으로 미확인 (? ⑧). 실측은 이번 배정 범위 밖(실행 금지).
5. PMTiles read-only 특성: 데이터가 자주 바뀌면 매번 전체 재작성이 필요(S7 원문). tippecanoe 재실행·재업로드가 갱신 절차에 포함되는 구조.
6. tippecanoe 기본 한도를 해제하면 개별 타일이 커져 브라우저가 Range로 읽는 요청량이 늘어나는 상충(두 문서 사실의 조합, S6·S7).

## 8. (?) 목록
① EPSG:5186 PROJ.4 탭 원문의 +towgs84 표기 직접 확인(본 열람은 검색 스니펫 기준)
② PROJ 공식 한국 수평 격자 보정 파일 배포 여부
③ PMTiles 아카이브 전체 크기 상한
④ GDAL ogr2ogr 데이터 크기 상한
⑤ 파이프라인 전체 처리량 상한 근거
⑥ GitHub Pages 정적 호스팅의 Range(206) 지원
⑦ 포맷별(shapefile 등) 좌표 순서 실무 관행
⑧ PROJ 기본 선택 파이프라인(15831 적용 여부)

## 9. 참고: 이전 P7(1차)과의 관계
- 1차 검토서는 PR #182(2026-11-28, 만복 채택·검증됨). 1차는 ogr2ogr·epsg.io·protomaps 문서 중심이었고 본 2차는 PROJ 공식 문서 원문(S1)·tippecanoe README 원문(S6)·EPSG 레지스트리 변환 상세(15831, S3)·타일 한도 수치(500K/200,000)를 추가로 실측해 보강한 확장본.
