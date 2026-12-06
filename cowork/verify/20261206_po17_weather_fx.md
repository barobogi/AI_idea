# PO_17 — 기상청 현재 날씨 → 지도 비·눈·흐림 효과 (표본값) 실측·보완 문서

- 기준: korea-3d-map-site 라이브 main `683fca72eeb8181688585184090d11726968b27d` (2026-12-06T06:26:58Z)
- 조사 시점: 2026-12-06 17:15 KST
- patch: `cowork/patches/1206_PO_17.patch` (3파일, +73/−3, 클린 체크아웃 `git apply --check` 통과)

## 1. 기존 상태 실측

- `weather.json` 존재 지역: repo tree(45,528 blob) 전수 중 **3개** — `b/11110`, `b/11170`, `b/11215`.
  - 11110 종로: `condition: partly_cloudy`, wmo_code 2, as_of 2026-11-30T12:00
  - 11170 용산: `condition: clear`, wmo_code 1, as_of 2026-11-22T19:30
  - 11215 성동: `condition: partly_cloudy`, wmo_code 2, as_of 2026-11-30T12:00
  - 공통 형식: `data_type: "static_snapshot"`, `source: 기상청 단기예보 오픈데이터포털 (data.go.kr)`, `license: 공공누리 제1유형`
- `b/11110/index.html` (종로, 322KB): 효과 구현 **존재** (라인 2209~2235). `WX` Points 파티클 2,500개(비 vel 38 / 눈 vel 7), 안개 tint lerp, `?weather=` URL 파라미터 우선 → 없으면 `weather.json` fetch. 해당 코드의 유입 커밋은 11/29~30 기상 스냅샷 배포 번들(`5f604e308` 날씨 스냅샷 MH-0016, `8ee3f85cc` 기상청 교체 MH-0023)로 추정 — 정확 커밋 대조는 (?) 표기.
- `b/11170/index.html` (용산, 52KB)·`b/11215/index.html` (성동, 50KB): 기상 효과 코드 **부재** — `applyWeather`/`loadWeather` 0건 실측. `weather.json`은 있으나 어디서도 읽지 않음.
- `mobile/app.html` (포털, 90,664B): 기상 관련 참조 0건.

## 2. 갭 (이번 patch에서 해소)

1. **tint 맵에 `partly_cloudy` 없음** — 11110의 tint 맵이 `{clear, cloudy, rain, snow}`뿐이라, 실제 표본값인 `partly_cloudy`(11110·11215)가 어떤 효과도 타지 않음 (tint=0, 파티클 없음).
2. **11170·11215 효과 자체가 없음** — 표본은 있는데 화면 반영 경로가 없음.
3. **프레임 예산 가드 없음** — 탭 숨김 갱신 스킵, 저사기 파티클 반감, reduced-motion 대응이 없음.

## 3. patch 내용 (`1206_PO_17.patch`)

- `b/11110/index.html` (+8/−3): tint 맵 확장(`partly_cloudy:0.2`, `overcast:0.45`, `mist:0.5`), 매 프레임 갱신에 `document.hidden` 스킵, 저사기(deviceMemory≤2 또는 hardwareConcurrency≤2) 파티클 1,200개로 반감, `prefers-reduced-motion` 시 파티클 off(tint는 유지).
- `b/11170/index.html`·`b/11215/index.html` (각 +34): 11110과 같은 규격의 자체완결 기상 모듈 신설. `weather.json` fetch → `applyWeather`(안개 tint + rain/snow/drizzle Points), `?weather=` URL 우선, animate 첫 프레임 1회 로드. 두 페이지는 11110과 다른 빌드(fog 1600~8800, 세계 스케일 소)라 파티클 범위·속도를 소 규모로 조정(vel 비 22 / 눈 6, 랩 2000).
- 파티클은 흐림 강수 조건에서만 생성, 맑음에서는 0비용(오브젝트 없음).

## 4. 기상청 "현재 날씨" API 규격·파서 (표본 → 실시간 전환 경로, 키 환경변수 자리만)

- 서비스: 기상청 단기예보 (오픈데이터포털 API 15084084), **초단기실황** `getUltraSrtNcst`.
  - GET `https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtNcst`
  - 파라미터: `serviceKey`(환경변수 자리 — 저장소·로그 금지), `pageNo=1`, `numOfRows=20`, `dataType=JSON`, `base_date=YYYYMMDD`, `base_time=HHMM`(정시), `nx`/`ny`=LCC 격자 좌표
  - 응답 `response.body.items.item[].category`: `T1H` 기온, `REH` 습도, `PTY` 강수형태, `SKY` 하늘상태, `RN1` 1시간 강수량, `WSD` 풍속
- 효과 매핑 표:

| 소스 값 | condition | 지도 효과 |
|---|---|---|
| PTY 1(비)/4(소나기) | rain | 파티클(비) + tint 0.5 |
| PTY 2(진눈깨비)/5(빗방울) | drizzle | 파티클(비, 약) + tint 0.5 |
| PTY 3(눈)/6(눈날림)/7(소낙눈) | snow | 파티클(눈) + tint 0.4 |
| PTY 0 + SKY 4(흐림) | overcast | tint 0.45, 파티클 없음 |
| PTY 0 + SKY 3(구름많음) | partly_cloudy | tint 0.2, 파티클 없음 |
| PTY 0 + SKY 1(맑음) | clear | 효과 없음 |
- 파서 의사코드: items에서 category별로 최신 baseTime 항목 선택 → PTY 우선, 0이면 SKY → condition 산출 → `applyWeather(cond)`. `temp_c`·`relative_humidity_pct`는 weather.json 표본 필드와 동일 슬롯에 기록.
- (?) 격자 좌표 변환(위·경도 → nx/ny DFS 격자) 유틸의 기존 스크립트 존재 여부는 이 저장소에서 미확인.
- (?) 실시간 전환 주체: 클라이언트에서 직접 호출하면 키 노출 문제 → 프록시 권장. 현재 저장소 구조(정적 GitHub Pages)상 만복 측 파이프라인이 표본 스냅샷을 갱신하는 방식이 자연스러움 — 확인 요청.

## 5. 폰 프레임 저하 5% 이내

- 설계상 비용: 효과 표시 시 Points 드로우콜 1회 + 매 프레임 Float32 30KB 버퍼 업로드 + 2,500회 JS 루프(수 ms 미만). 맑음·숨김·reduced-motion에서는 갱신/오브젝트 모두 0.
- 가드: 탭 숨김 시 갱신 스킵, 저사기 자동 반감, `prefers-reduced-motion` 파티클 off.
- 실측 방법 제안: rAF delta 30초 평균을 효과 on/off 각각 측정해 (on−off)/off % 비교. 실기기(폰) 측정은 이 환경에서 불가 — 만복·사용자 기기 확인 요청 (?).

## 6. 확인 요청

1. 라이브 반영 시 `b/11170`·`b/11215` index.html 삽입 지점(animate 함수 앞) 적용 가능 여부.
2. 표본 `weather.json` 3지역 → 전 지역 확장 여부(스냅샷 갱신 주기 포함).
3. 실시간 API 전환 주체(만복 측 파이프라인 vs 클라이언트 프록시).
4. 프레임 실측 담당 기기.
