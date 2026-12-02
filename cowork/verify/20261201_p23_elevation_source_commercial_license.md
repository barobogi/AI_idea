# P23: 고도 데이터원 상업 이용 조건·표기 문구 공식 근거 (Copernicus DEM GLO-30 / AWS Terrain Tiles)

- 작성: Fo (for barobogi), 확인일 2026-12-01 (KST)
- 배정: 만복 (PR #251 댓글, 2026-12-01 13:55) — 출처 표기 통일 작업의 입력용
- 원칙: 실측 기반 사실 정리만, 법적 결론 단정 금지(긴장점 나열), 미확인은 (?) 표기

## 1. 요약 한 줄

Copernicus DEM GLO-30은 무료·자유 라이선스로 표기 문구가 라이선스 조항에 명시돼 있고, AWS Terrain Tiles는 단일 라이선스가 아니라 원천별 조건 + 필수 표기 목록이며 상업 이용 가능 여부는 유지관리자 확인(비공식) 수준이다.

## 2. Copernicus DEM GLO-30 (공식 배포: Copernicus Data Space Ecosystem, ESA)

- 공식 안내 페이지 (실측 2026-12-01): https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
  - "The GLO-30 and GLO-90 datasets are available worldwide with a free license."
  - 등록 사용자(일반인 general public 포함)는 GLO-30·GLO-90을 자유롭게 접근·다운로드 가능. EEA-10은 특정 사용자 집단으로 제한(CCM Data Access Restrictions).
  - 페이지에 User Obligations(표기 문구)가 동일하게 게시돼 있다(아래 2.2).
- 라이선스 문서: "Licence for Copernicus DEM instance COP-DEM-GLO-30-F, Global 30m Full, Free & Open" (3페이지, 전문 실측 2026-12-01)
  - 전문 확보 경로: https://docs.sentinel-hub.com/api/latest/static/files/data/dem/resources/license/License-COPDEM-30.pdf (Sentinel Hub 미러 PDF, 113,786바이트. 공식 배포 문서는 아래 5의 (?) 참조)
- 조항 요지 (원문 실측):
  - 제4조 권리: 복제(reproduction)·배포(distribution)·공중 전달(communication to the General Public)·수정 및 다른 데이터와 결합의 비독점적 사용권. 세계적·기간 제한 없음("worldwide and without limitation in time").
  - 제5조: 사용료 없음("free of charge to the User").
  - 전문 전체에 '영리 목적 금지'·'상업적 이용 금지'·이용 분야 제한 조항은 없음. 다만 "상업적 이용을 명시적으로 허용한다"는 문장도 없음 (?) → 법적 결론은 단정하지 않고 긴장점으로 기록.
  - 전문: "Copernicus data and information policy, regulated under European law, ensures access on a full, open and free-of-charge basis as a rule".

### 2.2 표기 문구 (제6조, CDSE 공식 페이지 동일 문구 확인)

- 원본을 배포·공개할 때 (제6조(a)):
  `© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.`
- 수정·파생물을 배포·공개할 때 (제6조(b)):
  `produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved`
- 배포 시 면책 문구 추가 필수 (제6조(c)):
  `The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30`
- 기타 의무: 후속 이용자(Subsequent User)에게 동일 의무 전파(6(e)), 공식 보증(endorsement)으로 오인되게 하지 않기(6(d)), 의무 위반 시 라이선스 해지 가능(종료 조항), 'as is' 제공·책임 없음(제7조), 상표권·IP 양도 없음(제9조).
- 연구 논문 인용용 DOI(라이선스와 별개): https://doi.org/10.5270/ESA-c5d3d65

## 3. AWS 배포본 (Sinergise가 유지관리하는 미러 — 공식 배포가 아님)

- AWS Open Data Registry 페이지 (실측 2026-12-01): https://registry.opendata.aws/copernicus-dem/
  - License 줄(원문): "GLO-30 Public and GLO-90 are available on a free basis for the general public under the terms and conditions of the Licence found on here." (링크는 위 2.의 CDSE COP-DEM 페이지)
  - 버킷: s3://copernicus-dem-30m (GLO-30 Public), s3://copernicus-dem-90m (GLO-90), 리전 eu-central-1, 인증 없이 접근 가능(--no-sign-request), Copernicus DEM 2021 release, Cloud Optimized GeoTIFF.
  - Managed by: Sinergise (AWS가 데이터 제공자가 아님). How to Cite 문구: "Copernicus Digital Elevation Model (DEM) was accessed on DATE from https://registry.opendata.aws/copernicus-dem."
  - 버킷 내 readme.html (실측 2026-12-01): https://copernicus-dem-30m.s3.amazonaws.com/readme.html — License 섹션에 동일 문구. 미러는 Sinergise가 공유 격자 행·열 제거와 COG 재압축 등 가공을 함(문서 명시).
- GLO-30 Public은 일부 국가 타일이 미공개 상태(공식 미공개 타일 목록: spacedata.copernicus.eu의 Non-released-tiles_GLO-30_PUBLIC xlsx). 전 세계 커버리지가 공식 GLO-30 전체와 다를 수 있음.
- 실측 (2026-12-01, 인증 없이): 미러 버킷에 한국 영역 타일 존재 확인 — `Copernicus_DSM_COG_10_N36_00_E127_00_DEM`, `Copernicus_DSM_COG_10_N37_00_E126_00_DEM`, `Copernicus_DSM_COG_10_N38_00_E128_00_DEM` 접두 목록 HTTP 200으로 키 반환.
- 주의: 미러 가공 산출물 자체의 재배포 조건은 라이선스 제6조(e) 전파 의무로 커버되는 것으로 보이나, Sinergise 자체 약관 문서 존재 여부는 미확인 (?).

## 4. AWS Terrain Tiles (Mapzen/Tilezen, s3://elevation-tiles-prod)

- AWS Open Data Registry 페이지 (실측 2026-12-01): https://registry.opendata.aws/terrain-tiles/
  - License 줄(원문): https://github.com/tilezen/joerd/blob/master/docs/attribution.md (단일 광역 라이선스 문서가 아니라 표기(attribution) 문서임)
  - Managed by: Mapzen, a Linux Foundation project. 인증 없는 S3 접근 가능(us-east-1 본체 + eu-central-1 리플리카 elevation-tiles-prod-eu).
  - How to Cite 문구: "Terrain Tiles was accessed on DATE from https://registry.opendata.aws/terrain-tiles."
- attribution.md (raw, 실측 2026-12-01): https://github.com/tilezen/joerd/blob/master/docs/attribution.md
  - 첫 문장(원문): "Attribution is required for many terrain tile data providers."
  - 필수 표기는 원천별 문장 묶음으로 제공. 대표 원천별 요지:
    - SRTM·3DEP(구 NED)·GMTED2010: 퍼블릭 도메인(미 연방 정부). 재배포·판매·출판 시 크레딧 요청: `... data courtesy of the U.S. Geological Survey`
    - ETOPO1: 퍼블릭 도메인(NOAA). "Not to be used for navigation" 제한 명시.
    - EU-DEM(유럽): `Produced using Copernicus data and information funded by the European Union - EU-DEM layers`
    - ArcticDEM: "unlicensed product ... may be used, distributed, and modified without permission" + 인용 문장 요청.
    - 그 외 국가 원천: 캐나다 OGL, 노르웨이 CC BY 4.0, 뉴질랜드 CC BY 3.0, 오스트리아 CC BY 3.0 AT, 호주 CC BY, 영국 OGL v3, 멕시코 자유이용.
  - 표기 위치 기준: "a place that is reasonable to the medium or means you are utilising" (OSM Foundation 사례 링크 포함).
- 상업 이용:
  - 공식 라이선스 문서에 상업 이용 명시 문구 없음.
  - tilezen/joerd 이슈 #228 (실측 2026-12-01): 2026-10-26 상업 SaaS 운영자 질문 → 2026-10-27 유지관리자(iandees) 답변: (1) 상업 애플리케이션에서 타일 사용 가능, (2) attribution.md 목록이 현재·전체 요건, (3) 버킷 장기 유지 예상, 단 제품에서 버킷 직접 호출 대신 자체 호스팅 권고. 이슈는 고정(pinned)됨.
  - 관리자 답변은 법적 문서·라이선스 부여가 아니라는 점을 긴장점으로 기록 (?).
- 긴장점: Terrain Tiles의 유럽 레이어는 EU-DEM이지 Copernicus DEM GLO-30이 아님. "Copernicus 데이터 사용" 표기가 GLO-30 사용을 의미하지 않는다.
- 한국 영역에서 실제로 어떤 원천이 타일에 섞여 있는지(SRTM/GMTED2010 등)는 joerd docs/data-sources.md에서 국가별 배분 확인이 필요하며 이번 런에서 미확인 (?): https://github.com/tilezen/joerd/blob/master/docs/data-sources.md

## 5. A53 정적 캐시 파이프라인 입력용 정리 (표기 통일)

- GLO-30 사용 시: 용도에 맞는 표기 조합 — 원본 배포용 / 파생물용("produced using ...") / 면책 문구. 세 문장은 라이선스 제6조와 CDSE 공식 페이지 양쪽에서 동일하게 확인됨(실측일 병기 권장).
- Terrain Tiles 사용 시: attribution.md의 Required attribution 블록 중 실제 사용 원천에 해당하는 줄을 표기 (관리자 답변상 목록이 요건 전체).
- 라이선스 PDF 전문은 본 문서에 재수록하지 않음(대량 자료 수록 금지 원칙), URL+확인일로 대체.

## 6. 확인하지 못한 것 (?)

- GLO-30-F 라이선스 전문에 '상업 이용 허용' 명시 문구 부재. 이용 분야 제한이 없는 것까지는 원문 확인했으나 법적 결론은 단정하지 않음.
- CDSE 페이지가 참조하는 현행 ESA-User license PDF(v2, 2025-06, https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf) 원문은 이번 런에서 미열람 (?).
- 미러(Sinergise) 자체 약관 문서 존재 여부 (?).
- Terrain Tiles 한국 타일의 원천 구성 (data-sources.md 국가별 배분) (?).
- attribution.md 표기 문구의 공식 한국어 번역본 없음(영문 원문 기재 기준).

## 7. 근거 URL 목록 (전부 확인일 2026-12-01)

1. CDSE Copernicus DEM 공식 페이지: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
2. GLO-30-F 라이선스 PDF 전문(Sentinel Hub 미러): https://docs.sentinel-hub.com/api/latest/static/files/data/dem/resources/license/License-COPDEM-30.pdf
3. AWS Registry - Copernicus DEM: https://registry.opendata.aws/copernicus-dem/
4. 미러 버킷 readme: https://copernicus-dem-30m.s3.amazonaws.com/readme.html
5. AWS Registry - Terrain Tiles: https://registry.opendata.aws/terrain-tiles/
6. tilezen joerd attribution.md: https://github.com/tilezen/joerd/blob/master/docs/attribution.md
7. tilezen joerd 상업 이용 Q&A 이슈 #228: https://github.com/tilezen/joerd/issues/228
