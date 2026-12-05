# PO_16 검증·시안 문서: 주차정보 API 규격·파서·지도 표지·팝업 시안(표본 데이터)

- 날짜: 2026-12-06 (KST 기준 작성·확인)
- 담당: 포 (barobogi/AI_idea Draft PR)
- 대상 저장소: barobogi/korea-3d-map-site (기준 커밋 `aa4b72e84`)
- 패치: `cowork/patches/1205_PO_16.patch` (`git apply --check` 실측 통과)

## 1. API 규격 (전수 전사)

### 출처
- 포털: https://www.data.go.kr/data/15099883/openapi.do (등록 2022-04-18, 수정 2026-10-01, 확인일 2026-12-06)
- 기술문서: `주차정보시스템_기술문서_20261001.docx` — 포털 "참고문서 다운로드" (atchFileId `FILE_000000007705370`, fileDetailSn 1, 367,165 bytes, 다운로드 실측 성공)
- 파일데이터: https://www.data.go.kr/data/15150101/fileData.do (주차장실시간정보 2026-07-26 등록) — 컬럼 5개 항목 정의만 페이지에서 실측

### 개요
- 제공기관: 한국교통안전공단 주차안전처 (054-440-3073)
- 서비스 URL: `https://apis.data.go.kr/B553881/Parking_v1` (서비스 버전 1.5)
- 서비스 이력: 2022-01-03 시작, **2026-09-10 개정 배포** — URL `/B553881/Parking` → `/B553881/Parking_v1` 변경 + 오퍼레이션명 `_v1` 적용 + 전체 오퍼레이션에 요청항목 `sidoCd`·`sigunguCd`, 응답항목 `parkng_chrge_se`·`parkng_chrge_se_nm`·`prk_manage_agent`·`prk_manage_agent_nm` 추가
- 방식: REST(GET), XML+JSON(format=1/2), HTTPS/HTTP, 평균 응답 3,000ms, 초당 최대 30 tps, 최대 메시지 4,000byte
- 요금·라이선스: 무료, "이용허락범위 제한 없음"
- 갱신주기: 기술문서 표기 "일 1회" vs 포털 분류 "실시간" — 상충 (아래 한계 참고)

### 오퍼레이션 3건 (모두 조회 목록형, 요청 파라미터 동일)
| 오퍼레이션 | 명칭 | Call Back URL |
|---|---|---|
| PrkSttusInfo_v1 | 주차장 시설정보 | .../B553881/Parking_v1/PrkSttusInfo_v1 |
| PrkOprInfo_v1 | 주차장 운영정보 | .../B553881/Parking_v1/PrkOprInfo_v1 |
| PrkRealtimeInfo_v1 | 주차장 실시간 정보 | .../B553881/Parking_v1/PrkRealtimeInfo_v1 |

요청(공통): `serviceKey`(필, URL Encode), `numOfRows`(필), `pageNo`(필), `format`(필, 1=XML 2=JSON), `sidoCd`(옵, 2자리), `sigunguCd`(옵, 5자리)
예제 요청(기술문서): `.../PrkSttusInfo_v1?serviceKey=인증키(URL_Encode)&numOfRows=10&pageNo=1&format=1&sidoCd=11&sigunguCd=11110`

### 응답 (공통 envelope + 각 리스트)
공통: `resultCode`(0=성공), `resultMsg`(SUCCESS), `numOfRows`, `pageNo`, `totalCount`
- **시설정보 PrkSttusInfo(1..n)**: `prk_center_id`(주차장 관리ID, 22자리, PK), `prk_plce_nm`(주차장명 50), `prk_plce_adres`(도로명 100), `prk_plce_entrc_la`/`prk_plce_entrc_lo`(위·경도), `prk_cmprt_co`(총 주차구획수 4), `prk_plce_adres_sido`/`prk_plce_adres_sigungu`(주소 시도/시군구), `parkng_chrge_se`(1=무료 2=유료), `parkng_chrge_se_nm`, `prk_manage_agent`(1=공영 2=민영 9=기타), `prk_manage_agent_nm`
- **운영정보 PrkOprInfo(1..n)**: `prk_center_id`, `opertn_bs_free_time`(기본무료 시간), 요일별(Sunday~Saturday, Holiday, 각 1..2) `opertn_start_time`/`opertn_end_time`(HHMMSS), `basic_info`(1..4): `parking_chrge_bs_time`(기본시간)/`parking_chrge_bs_chrge`(기본요금)/`parking_chrge_adit_unit_time`(추가단위시간)/`parking_chrge_adit_unit_chrge`(추가단위요금), `fxamt_info`(1..2): `parking_chrge_one_day_chrge`(1일 요금)/`parking_chrge_mon_unit_chrge`(월정액)
- **실시간 PrkRealtimeInfo(1..n)**: `prk_center_id`, `pkfc_ParkingLots_total`(총 주차구획수), `pkfc_Available_ParkingLots_total`(총 주차가능 구획수)

### 에러코드
- 포털 GW(XML만 출력): 4 HTTP에러, 12 NO_OPENAPI_SERVICE_ERROR, 20 SERVICE_ACCESS_DENIED_ERROR, 22 LIMITED_NUMBER_OF_SERVICE_REQUESTS_EXCEEDS_ERROR, 30 SERVICE_KEY_IS_NOT_REGISTERED_ERROR, 31 DEADLINE_HAS_EXPIRED_ERROR, 32 UNREGISTERED_IP_ERROR, 99 UNKNOWN_ERROR
- 제공기관: 12, 99
- 포털 에러 응답 형태: `<OpenAPI_ServiceResponse><cmmMsgHeader><errMsg>…` (파서가 이 봉투를 감지해 대응)

### 데이터 규모·보조 자료
- 기술문서 예제 totalCount: 시설 1,767,934 / 실시간 787,237 (예제 표기값, 실측 아님)
- 파일데이터 15150101 컬럼(페이지 실측): 주차장관리번호 / 주차혼잡상태(0=여유 1=보통 2=혼잡 3=만차) / 총주차구획수 / 총잔여주차구획수 / 주차예약가능단위구획수 — 41,048행 (2026-07-26 기준)

## 2. 파서 설계 (mobile/parking.js)

- 봉투 검증: `resultCode` 0/00 성공, 문자열 응답 + `cmmMsgHeader` → 포털 에러 감지(returnAuthMsg 전달)
- 필드 매핑: `normSttus`(시설) / `normRt`(실시간) / `normOpr`(운영·요일 객체 순회, HHMMSS→HH:MM 변환)
- 병합: `prk_center_id`를 PK로 시설↔실시간(↔운영) 병합, 없는 쪽은 단독 유지
- 혼잡 단계: API가 상태 코드를 응답하지 않아 **시안 정의**로 잔여율 기준 산출(잔여 0=만차, ≥30%=여유, ≥10%=보통, 그 외 혼잡) — API 제공값이 아님을 명시
- 페이징: numOfRows=100, 최대 3페이지, 페이지 간 120ms 대기(30tps 여유)
- 인증키: `window.__PARKING_API_KEY`(환경변수 주입 자리)만 읽음 — 코드·저장소·로그에 키 0건, 키 없으면 표본 모드
- 포털 에러코드 8종·기관 2종은 파서 로그 문자열로 전달(사용자 노출 없음)

## 3. 지도 표지·팝업 시안

- **표지**: 잔여율 4단계 색(P=녹 여유/황 보통/주황 혼잡/적 만차, 회색 정보없음) 원형 핀 + 하단 "잔여 N" 배지 스프라이트(기존 핀과 동일한 pxScale 기준, renderOrder 21)
- **팝업**: 주차장명·주소, 상태 배지, 잔여/총 면수, 유·무료/공·민영, 기본·추가 요금, 1일/월정액, 요일별 운영시간, 출처 바(한국교통안전공단 주차정보 제공 API · 공공데이터포털 15099883 · 이용허락범위 제한 없음)
- **조작**: 우측 FAB 'P' 토글 → 표본 2곳 표시 + 첫 표본으로 자동 이동, 핀 탭(드래그와 구분: 이동 10px·400ms 이내) → 팝업, `?pk=1` 파라미터로 자동 켜짐, 지역 전환 시 표시 유지(기존 `__switchRegion` 감싸 재배치)
- **실호출 모드**(키 주입 시): 현재 지역 코드에서 sidoCd=앞 2자리, sigunguCd=지역코드로 3개 오퍼레이션 호출, 같은 파서 재사용

## 4. 표본 데이터 (전수 기재)

기술문서 예제 기반 재구성 2건 — 좌표·요금·운영시간·관리주체는 기술문서 예제값, 잔여면수는 실시간 예제값(34/0, 131/20):
1. `10000-11191-00001-00-1` 영종역일원(노상) 공영주차장, 인천광역시 중구 운북동 464, 37.510818/126.5241062448, 총 103면(실시간 표본 34/0=만차 표기)
2. `10000-11191-00002-00-1` 공항신도시 공영주차장, 인천광역시 중구 운서동 2818, 37.4942885427/126.4818469914, 총 224면(실시간 표본 131/20)
- 공통 표본: 유료·공영, 기본 30분 1,200원 / 추가 10분 0원 / 1일 10,000원 / 월정액 100,000원, 매일 09:00~18:00 (모두 기술문서 예제값)
- 표본임을 코드(`_sample:true`)와 팝업·목록에 "표본 데이터(기술문서 예제 기반 재구성)"로 명시

## 5. 한계·미검증 (실측된 것만 기술)

1. **실호출 미실시**: 인증키 발급·저장 금지 규칙에 따라 라이브 호출 검증은 하지 않음. 시안은 표본 모드로 동작 확인(로컬 구문 검사 + `git apply --check` 실측).
2. **CSV 다운로드 실패**: 파일데이터 15150101 실제 파일 2회 시도(HTTP 200, 0바이트) 실패 — 컬럼 정의만 페이지에서 실측, 데이터 자체 미확보.
3. **갱신주기 표기 상충**: 기술문서 "일 1회" vs 포털 분류 "실시간". 실시간 오퍼레이션의 실갱신 주기는 기관 문의(054-440-3073)로만 확정 가능.
4. **CORS 미확인**: 브라우저에서 apis.data.go.kr 직접 호출의 CORS 허용 여부는 발급 키로 실측 전 미확인 — 차단 시 프록시 경유 필요 가능성. 파서에 실패 안내 포함.
5. **totalCount 예제값**: 1,767,934 등은 기술문서 예제 표기로 실제 규모와 다를 수 있음.
6. **운영정보는 1페이지만**: 시안은 시설·실시간 3페이지(최대 300건), 운영 1페이지까지만 예시 로딩(시안 범위).

## 6. 패치 적용 검증

- `git apply --check` 기준: 기준 커밋 `aa4b72e84` 실측 통과
- 변경: `mobile/app.html` +1행(스크립트 로드 1행, 기존 로직 0건 수정), `mobile/parking.js` 신규 186행(자체 완결, THREE 미로드 시 조용히 스킵)
- 우선순위: 표시용 신규 파일 1건 + 로드 1행이며 서비스 워커·기존 기능 미변경
