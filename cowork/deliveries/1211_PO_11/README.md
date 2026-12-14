# 1211_PO_11 — privacy.html·404 화면·모바일 앱 '정보' 탭 문구 점검

- **대상**: 라이브 https://barobogi.github.io/korea-3d-map-site/ — `privacy.html`, `404.html`, 모바일 앱(`mobile/app.html`) '정보' 탭
- **기준 커밋**: barobogi/korea-3d-map-site main `523b09b73fd9cfcbc943b00a387b7a747629299e` (2026-12-11 18:13:55 +0900 푸시본, PO_09 청운교 반영 포함)
- **라이브 동기화 실측**: `privacy.html`·`404.html`·`mobile/app.html`·`mobile/m_index.html` 4개 파일, 라이브 본문과 기준 커밋 동일(diff 0)
- **실측 시각**: 2026-12-11 19:35~19:41 KST
- **방법**: PO_07 방식(파일·줄·현재 문장·문제·바꿀 문장). 문구 대상은 기준 커밋 본문, 동작 검증은 저장소 복제본 코드 읽기로 실측. 법적 결론 단정 금지 원칙에 따라 라이선스 '위반' 판정은 하지 않고 표기 원문과의 불일치 사실만 기재.

## 지적 7건

| # | 파일·줄 | 현재 문장 | 문제 | 바꿀 문장 | 등급 |
|---|---|---|---|---|---|
| 1 | privacy.html 31·36·41줄 (meta/og/twitter description) | "수집 항목, 보관 기간, 이용자의 권리를 안내합니다" | 본문 구성은 1수집 현황·2호스팅 로그·3localStorage·4문의 4절뿐, 보관 기간 절과 이용자의 권리 절이 없음. 설명 문구가 본문과 어긋남 | "대한민국 3D 지도 개인정보처리방침 — 수집 항목과 저장 범위, 문의 채널을 안내합니다." (대안: 본문에 보관·파기 절과 권리 절 추가. 초안 단계라 본문 보강 권장) | 상 |
| 2 | privacy.html 74줄 | "체험용 닉네임, 입장 시각 및 서비스 내 방문 설정 기록은 localStorage에만 단독 저장" | 실제 저장 키와 나열이 어긋남. 실측: `HMYS_USER_AUTH_V1`(provider·모의 uidHash·닉네임·role·입장시각 5필드, b/11110/index.html 6022·6044~6070줄)·`HMYS_MY_PINS_V1`(나만의 핀: 장소명·카테고리·메모·좌표)·`k3d_stamps_11110`(스탬프)·`hm_low_power`/`hm_lowpower`(설정). 나만의 핀과 모의 입장 정보가 방침 나열에 없음 | "이용자가 입력한 체험용 닉네임·입장 시각·체험 모의 입장 정보(provider와 모의 ID 해시), 나만의 핀(장소명·카테고리·메모), 서비스 내 방문 설정 기록은 이용자의 기기 내부 웹 브라우저 저장소(localStorage)에만 단독 저장됩니다." | 상 |
| 3 | mobile/app.html 1772줄 | (정보 탭 출처 목록에 지형 고도 원천 없음) | 앱은 `vendor/terrain3d.js`로 지형 메시를 렌더링(파일 머리: 데이터 원천 AWS Mapzen Terrain Tiles SRTM·GMTED2010·ETOPO1, 출처 표기는 ATTRIBUTION.md §2). terms.html#sources 6번 항목·ATTRIBUTION.md §2는 Copernicus DEM GLO-30(ESA)·AWS Terrain Tiles 필수 표기를 규정하는데 정보 탭에는 지형 출처가 아예 없음 | 줄 추가: "지형 고도: Copernicus DEM GLO-30 (ESA) · AWS Mapzen Terrain Tiles — 전문은 출처·라이선스 참조" | 상 |
| 4 | 404.html 49줄 | "순차 오픈 준비 중인 동네이거나 잘못된 경로입니다." | 12/11 19:00~19:28 실측(PO_10)에서 256개 지역 b/<코드>/·block.json 전부 200, regions.json 전부 open. '순차 오픈 준비 중'은 현재 사이트 상태와 어긋남(PO_07 #1과 같은 계열) | "잘못된 경로이거나 페이지가 옮겨졌습니다." | 중 |
| 5 | mobile/app.html 1772줄 | "건축물대장 표제부(공공데이터포털 15134735, 이용허락범위 제한 없음)" | terms.html#sources 4번·ATTRIBUTION.md 47~48줄에는 "국토교통부 건축물대장 표제부 지상층수 기반 추정"으로 국토교통부 명시와 '지상층수 기반 추정' 한정이 있으나 정보 탭에는 둘 다 누락 | "국토교통부 건축물대장 표제부 지상층수 기반 추정(공공데이터포털 오픈API 15134735, 이용허락범위 제한 없음)" | 중 |
| 6 | mobile/app.html 1772줄 | "OpenStreetMap contributors (ODbL 1.0)" ×2 / "주요 도로명·지하철역 이름표: 지하철역 출입구·역명 표지·버스정류장:" | OSMF 저작권 페이지의 표기 요구는 "credit OpenStreetMap and its contributors" 크레딧이며 관행 표기는 "© OpenStreetMap contributors" — © 부호가 없음. 또 두 번째 줄은 라벨 뒤 콜론이 2개 이어져 문장이 어긋남(terms.html에서는 이 둘이 항목 2·3으로 나뉨) | "© OpenStreetMap contributors (ODbL 1.0)" / "주요 도로명·지하철역 이름표 · 지하철역 출입구·역명 표지·버스정류장: © OpenStreetMap contributors (ODbL 1.0)" | 중 |
| 7 | privacy.html 47줄 vs 49줄 | [초안] 배지 "정식 오픈 전 검토를 위한 초안이며, 변경될 수 있습니다" / "기준일자: 2026년 11월 30일 (정식 오픈 대비 정본)" | 초안/정본 표현이 같은 화면에 병기돼 충돌 | "기준일자: 2026년 11월 30일 (정식 오픈 전 검토본)" | 중 |

## 소 1건

| # | 파일 | 현재 | 문제 | 제안 |
|---|---|---|---|---|
| 8 | PRIVACY.md 문의 절 | "[GitHub Issues 공식 문의 채널](https://github.com/barobogi/korea-3d-map-site/issues)" | privacy.html 96줄은 error_report.yml 템플릿 직행 링크. 문서 간 링크·명칭 불일치 | PRIVACY.md도 템플릿 링크로 통일 |

## 참고(점검 범위 밖 1건)

b/<코드>/ 지역 페이지 체험 모달(예: b/11110/index.html 3382줄) "OAuth UID 해시와 닉네임만 보관됩니다" — 실제 코드는 OAuth 연동 없이 랜덤 모의 해시('sha256_'+난수)를 localStorage에만 저장(6044~6070줄). 'OAuth UID 해시'는 실제와 다른 문구이고, '보관됩니다'는 privacy.html의 '원격 서버 저장 없음'과 어긋나 읽힐 수 있음. privacy 문구와 정합화 권장.

## 확인해 정상이었던 것 (실측)

- 추적·광고 스크립트 0건: index.html·mobile/app.html·privacy.html·404.html에서 gtag/analytics/adsense 검색 0건, mobile/app.html 외부 URL은 자기 도메인과 openstreetmap.org/copyright 링크뿐 — privacy 3절 '서드파티 추적 쿠키 없음'과 부합
- 체험 모의 입장: 실제 OAuth 호출 없이 랜덤 해시를 localStorage에만 저장 — privacy 1절 '백엔드 없는 Mock'과 부합
- 404 og:image(home/11140.jpg) 200, 오류 신고 링크의 템플릿 error_report.yml 존재, privacy 푸터 ATTRIBUTION.md 링크 200, terms.html#sources 앵커 존재
- 모바일 정보 탭 링크 ../terms.html#sources·../privacy.html 경로 유효
