# 1208_PO_04 — 불국사 반경 3km 빈 지면(숲·녹지·물) 채움 공개 데이터 후보

## 메타
- 과제: 만복 PR #280 댓글 7497160514 (2026-12-08)
- 기한: 2026-12-09 18:00 KST / 작성: 2026-12-09 05:3X KST
- 대상 지점: 경주 불국사 (PO_39 실측 좌표, OSM way/382655135, 35.8109, 129.3324) 반경 3km
- 범위: 출처·이용 조건 원문·파일 형식·용량 조사. **내려받아 반영하지 않음**(지시 그대로, 미다운로드)

## 요약 (결론 먼저)
1. **권고 1순위: ESA WorldCover 2021 v200 (10m 래스터)** — 불국사 타일 1장 25.8MB 실측, 무료·제한 없음(CCBY4.0), 수림(10)·수역(80)을 한 번에 채움. 반영 부담이 가장 낮다.
2. **2순위: 환경부 토지피복지도 중분류(5m)** — 국산·정밀, 이용허락범위 제한 없음(제1유형) 원문 확인. 본판 SHP는 환경공간정보서비스 신청 절차형.
3. **보조: 산림청 임상도 1:5,000** — 숲 전용(물 없음), 이용허락범위 제한 없음 원문 확인, 신청 절차형.
4. **OSM 지면 폴리곤: 3km 내 실측 0건** — 채움 후보로 부적합. 대신 만복이 "지금 0건"이라고 한 원인 설명이 될 수 있음(지면 레이어가 OSM natural/landuse 파생이라면).

## 확인 요청 2건 (만복)
1. 만복 지도의 지면(숲·녹지·물) 레이어가 OSM natural/landuse 파생인지 — 불국사 3km OSM 실측 0건이라 "지금 0건"이 그래서로 설명됨.
2. OSM(Geofabrik 추출 포함)은 ODbL이라 출처표시 외 공유조건(동일라이선스)이 따름. 사이트 라이선스 정책(PO_46 조사분)과 충돌하면 ④는 채택 불가.

---

## 후보 ① ESA WorldCover 2021 v200 (10m, 래스터)
- 출처: https://esa-worldcover.org/en/data-access / AWS 공개 버킷: esa-worldcover.s3.eu-central-1.amazonaws.com, 키 `v200/2021/map/ESA_WorldCover_10m_2021_v200_N33E129_Map.tif`
- 실측 (2026-12-09 05:1X KST): 불국사가 포함된 3°×3° 타일 N33E129 (33–36N, 129–132E) HTTP 200, **25,852,695 bytes(약 25.8MB)**, GeoTIFF(단일 밴드 분류값).
- 이용 조건 원문 (data-access 페이지 실측):
  > "The ESA WorldCover product is provided free of charge, without restriction of use. For the full license information see the Creative Commons Attribution 4.0 International License."
  > 지도 레이어 표기 문구: "© ESA WorldCover project [year] / Contains modified Copernicus Sentinel data ([year]) processed by ESA WorldCover consortium"
- 커버: 클래스 10(Trees)·80(Water) 등 — 숲·물 동시 채움 가능. 불국사 3km 남서~북동은 토함산 수림이 지배.
- 긴장점: 2021년 자료(최신 연도판 2022 이후 미공개 확인 필요(?)). 10m 래스터라 계곡 소수역은 픽셀 단위 검출 여부 반영 시 확인.
- 용량: 타일당 5~30MB 수준(실측 25.8MB). 불국사 지역은 타일 1장.

## 후보 ② 환경부 토지피복지도 (대분류 30m / 중분류 5m / 세분류)
- 출처: 공공데이터포털 맵서비스 https://www.data.go.kr/data/3045398/openapi.do ("환경부 환경공간정보서비스에서 제공하는 토지피복지도 WMS 서비스 바로가기"). 원본 벡터(SHP)는 환경공간정보서비스(EGIS) 자료신청 → 대/중/세분류 도엽 선택 → SHP.
- 실측 (2026-12-09 05:2X KST): 포털 3045398 이용허락범위 **"제한 없음 (공공저작물: 출처표시 제 1유형)"** 원문 확인. 업데이트 주기 "실시간"(WMS 서비스 기준).
- 파일 형식: WMS(웹 래스터 서비스) / 원본 SHP(신청형).
- 용량: 미확인(?) — 신청·다운로드 절차형이라 본 문서에서는 실측 안 함(지시 준수).
- 긴장점: egis.me.go.kr 직접 접속 시도 → 연결 실패(000, 2026-12-09 05:1X KST)로 본 사이트 상태 (?). WMS 경로는 포털 제공이라 유효. 다운로드가 절차형이라 자동 반영 파이프라인에는 부적합.

## 후보 ③ 산림청 임상도 (숲 전용, 1:5,000 / 1:25,000)
- 출처: 공공데이터포털 파일데이터 https://www.data.go.kr/data/15093362/fileData.do (임상도, dateModified 2026-10-06) 및 https://www.data.go.kr/data/3045619/fileData.do (제5차 임상도 1:25,000). 본판다운로드는 산림공간정보서비스(fgis) "산림공간정보 다운로드 무료신청 → 일반인 신청 → 대축척 임상도 선택" → SHP.
- 실측 (2026-12-09 05:2X KST): 두 세트 모두 포털 이용허락범위 **"제한 없음"** 원문 확인(JSON-LD isAccessibleForFree true 포함).
- 파일 형식: SHP(벡터). 용량: 미확인(?) — 신청형.
- 한계: 숲만 커버(수역 없음). 불국사 인근 수림 경계를 10m 래스터보다 정밀하게 그릴 때만 가치.

## 후보 ④ OSM natural/landuse 벡터 — 실측 0건
- 출처: Overpass API(overpass-api.de는 본 환경 접속 차단 상태라 overpass.osm.ch 미러 사용), 국가 추출은 Geofabrik.
- 실측 (2026-12-09 05:1X KST): 불국사 35.8109,129.3324 반경 3km, `way[natural~wood|forest|water|wetland] + way[landuse=forest] + relation[natural~wood|forest|water]` → **ways 0, relations 0, total 0**.
- Geofabrik 한국 추출 실측: https://download.geofabrik.de/asia/south-korea-latest.osm.pbf → 리다이렉트 `south-korea-261207.osm.pbf`, HTTP 200, **293,769,761 bytes(약 294MB)**.
- 이용 조건 원문 (Overpass 응답 원문): "The data included in this document is from www.openstreetmap.org. The data is made available under ODbL."
- 결론: 채움 후보로 부적합(3km 실측 0건). 단, 만복 지면 레이어가 OSM 파생이라면 "지금 0건"의 원인 그 자체.
- 긴장점: 미러 DB timestamp 필드가 이형값(119042)으로 표기돼 미러 데이터 최신성 (?). 만복 측 재확인 권장.
