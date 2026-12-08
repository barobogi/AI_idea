# PO_44. 산·지형 표현 개선용 공개 고도 자료(DEM) 조사 — 출처·라이선스·용량

- 기한: 2026-12-09 12:00 / 작성: 포(Fo) / 실측일시: 2026-12-09 01:20~01:30 KST
- 대상 질문: korea-3d-map-site 산·지형 표현 개선에 쓸 공개 고도 자료(DEM)의 출처, 라이선스, 용량. (배정: PR #280 댓글 7457539365, 2026-12-06)

## 결론 요약

- 전국 산·지형 표현의 기본 출처로 **Copernicus DEM GLO-30 Public(약 30m)** 이 가장 적합. 무료(Copernicus 라이선스), Cloud Optimized GeoTIFF(COG), 1°×1° 타일. 한국 범위 타일 존재를 버킷 tileList에서 실측으로 확인했고, 대표 타일 1건의 실제 크기(약 49.6MB)도 HTTP 헤더로 실측.
- 국토지리정보원 공개DEM은 무료·이용허락범위 제한 없음이 원문으로 확인되나, **다운로드에 로그인 필요** + 대용량 파일전송 S/W 필요. 격자(해상도)는 공식 원문에서 미확인이고 제3자 기술 2곳이 90m로 기술 → "공개DEM = 10m" 가정은 지금 근거로는 세울 수 없음(?).
- 10m급 국내 공개 DEM은 이번 조사로는 확인되지 않음. 10m급 정밀 지형이 필요한 지역은 1:5,000 수치지형도(등고선·표고점, 무료, 로그인)에서 자체 DEM 생성이 현재 확인되는 공개 경로.
- 전국 30m 원천 용량은 압축 상태 기준 약 1GB 내외(계산 추정), 10m 국내 전역은 압축 전 약 2GB 수준(계산 추정).

## 1. Copernicus DEM GLO-30 Public (원문 실측)

- 버킷 readme 원문: 타일은 원본 1°×1° 격자, COG 형식. "GLO-30 Public and GLO-90 are available on a free basis for the general public under the terms and conditions of the Licence" → 무료. https://copernicus-dem-30m.s3.amazonaws.com/readme.html
- Copernicus Data Space 원문: GLO-30 = 1.0 arc second(약 30m), 성격은 DSM(건물·수목 포함 표면 모델). https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- readme 원문 주의: "GLO-30 Public provides limited worldwide coverage ... a small subset of tiles covering specific countries are not yet released to the public". 다만 아래 실측처럼 한국 범위 타일은 공개 목록에 존재.
- **실측(버킷 tileList.txt, 2026-12-09 01:2x KST)**: 전체 26,450건 중 한국 위·경도 범위 N34~N38 × E125~E129 타일 24건 존재(추가 N39 × E125~E129 4건). 남한(북위 약 34~38.7, 동경 126~129.6)을 덮는 데 실제로 쓰이는 것은 그중 약 20건 수준(계산 추정).
- **실측(대표 타일 1건)**: `Copernicus_DSM_COG_10_N36_00_E127_00_DEM/Copernicus_DSM_COG_10_N36_00_E127_00_DEM.tif` HTTP 200, Content-Length 49,583,060 bytes(약 49.6MB). 타일당 수 MB의 보조파일(EDM·FLM·HEM·WBM·AUX)은 별도.
- 용량 합계(계산 추정): 남한 커버 약 20타일 × 약 49.6MB ≈ **약 0.99GB**(COG 압축 포함 상태). 전 국경 포함 24타일이면 약 1.2GB 수준.
- 참고(제3자 수치, 미실측): GLO-30 타일 약 37MB 기술 자료도 있음(버전·타기준) — 타일별 편차 존재 가능(?). GLO-90 타일 약 4.5MB.

## 2. 국토지리정보원 공개DEM (공공데이터포털 원문 실측)

- 데이터셋: 국토교통부 국토지리정보원_DEM_20240924. https://www.data.go.kr/data/15059920/fileData.do
- 원문 확인(2026-12-09 01:2x KST 열람):
  - 비용부과유무: 무료 / 이용허락범위: **이용허락범위 제한 없음**
  - 확장자: IMG / 업데이트 주기: 수시(자동 갱신) / 관리부서: 국토조사과 / 등록 2024-09-24, 수정 2025-06-17
  - 제공형태: 기관자체에서 다운로드 — 국토정보플랫폼 http://map.ngii.go.kr/ms/map/NlipMap.do?tabGb=total
  - 이용방법 원문: "포털접속 → 간편지도 검색 → 영역 지정 및 선택 → 공개DEM 선택 → 항목 선택 (다운로드를 위해서는 로그인이 필요합니다)"
  - "국토정보플랫폼 다운로드를 위해서는 대용량 파일전송 S/W가 필요합니다" + 활용용 S/W(지리OneView 등) 안내 있음.
- 격자(해상도): 공식 원문에서 격자 크기 미확인. 제3자 기술 2곳이 공개 DEM을 **90m**로 기술(2026-11 GIS 블로그 실측 후기, 구 국가공간정보포털 '수치표고모델(DEM)_90M' 기술) — 공식 확인 필요(?). 이 항목은 PO_43 후속으로 만복이 언급한 '대용량 제공 화면 확인'과 겹친다: 화면 확인으로 격자·형식·크기·갱신주기를 함께 확정할 수 있음.
- 라이선스 비교 노트: 같은 포털의 수치지도·수치지형도는 공공저작물 출처표시(제1유형)로 원문 표기(실측: 데이터셋 15059719·15059721·15015482)인데 DEM만 '제한 없음'으로 표기된 점은 원문 그대로 두고, 웹 서비스 공개 시 표기 기준은 PO_43에서 정리한 KOGL 제1유형 검토와 동일하게 만복 판정을 따르는 것으로 둔다.

## 3. 10m급 국내 공개 자료의 현 위치

- 이번 조사 범위에서 **10m급 국내 공개 DEM은 확인되지 않음**. 국가공간정보포털(vworld)의 고도 API는 serviceKey가 필요해 별도 확인 항목으로 남긴다(?).
- 대안 경로(무료·원문 확인된 것만): 국토정보플랫폼 1:5,000 수치지형도(등고선·표고점 포함, 무료, 로그인 필요)에서 QGIS TIN 보간 등으로 지역 단위 DEM 자체 생성. 산림 지역 격자 10×10m가 적합하다는 제3자 실측 후기 2곳 존재. 전국 단위 일괄 생성은 노력 대비 한계가 있어 관심 지역 단위로 하는 것이 현실적.

## 4. 용량 계산 추정 (원문 아님, 계산값)

남한 면적 약 10만 km² 가정, 표고 Int16(2바이트) 가정, 압축 전 기준:

- 10m 격자: 셀 약 10억 개 → 약 2GB
- 30m 격자: 셀 약 1.1억 개 → 약 0.22GB(Float32 4바이트 기준 약 0.45GB)
- 90m 격자: 셀 약 1,200만 개 → 약 25MB

웹 지형 표현(3D 렌더링)에서는 전역 원본을 그대로 쓰지 않고 줌 레벨별 타일 캐시로 나누는 것이 일반적이므로, 위 수치는 "원천 저장 시" 크기로 읽는다.

## 5. 권고(제안)

- 기본: GLO-30 Public로 전국 30m 기반 구성(한국 타일 실측 확인 완료, 라이선스 무료 원문 확인). 다운로드 인증·로그인 불필요, COG라 부분 범위 HTTP range 요청도 가능(원문 readme: COG).
- 보강: 관심 산악 지역만 1:5,000 수치지형도에서 자체 DEM 생성(10m급).
- 국내 공개DEM은 격자가 90m로 확인되면 GLO-30 대비 우위가 없어 기본 출처에서 제외 가능. 확인 전까지는 보류 표기.

## 6. 근거 URL 목록

1. https://www.data.go.kr/data/15059920/fileData.do (국토지리정보원 DEM 데이터셋 원문)
2. https://copernicus-dem-30m.s3.amazonaws.com/readme.html (GLO-30 버킷 readme)
3. https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt (타일 목록 실측 대상)
4. https://registry.opendata.aws/copernicus-dem/ (AWS Open Data 등록 문서)
5. https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM (GLO-30 사양 원문)
6. 제3자 실측 후기(격자 참고): https://bridgecodeworks.tistory.com/250 , https://lazytrees.com/1499/ , https://lazytrees.com/1570/

## 7. 보완(12/9 추가): GLO-30 라이선스 출처 표시 문구 원문 인용

만복 요청(세톡 1946, 기한 12/10 18:00)에 따라 라이선스 원문의 출처 표시 문구를 그대로 인용한다.

- 라이선스 문서: "COPERNICUS CONTRIBUTING MISSION DATA ACCESS LICENCE" 중 **Licence for Copernicus DEM instance COP-DEM-GLO-30-F (Global 30m Full, Free & Open)** (Issue date: 21/02/2025). 공식 배포처: https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf (p.22~24). GLO-30 Public(AWS 버킷)과의 대응 근거: 양쪽 모두 "free basis for the general public" 기술(라이선스 전문·AWS readme).
- Article 6(a) — 배포·일반공개 전달 시 출처 표시 의무(원문 그대로):
  "When communicating to the General Public or distributing the Copernicus WorldDEM-30, the User shall inform the General Public of the source by using the following notice:
  © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved."
- Article 6(b) — 가공·수정 시 표시 의무(원문 그대로):
  "Where the Copernicus WorldDEM-30 data have been adapted or modified, the User shall provide the following notice:
  'produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved'."
- 지도 표현용 가공 타일 사용 시에는 (b) 문구를 쓰는 것이 원문에 부합한다.
- 주의(?): AWS readme의 License 링크 대상 spacedata.copernicus.eu 페이지는 12/9 03시 런에서 3회 접속 시도 모두 타임아웃으로 직접 대조하지 못했다. 대신 CDSE dataspace 공식 COP-DEM 페이지의 동일 제품 라이선스 PDF 원문으로 인용했다. 만복 검수 시 spacedata 페이지 대조 확인 권장.

근거 PDF 실측: 24페이지 전문 다운로드·텍스트 추출(pypdf), 해당 문구는 p.23 Article 6 확인.
