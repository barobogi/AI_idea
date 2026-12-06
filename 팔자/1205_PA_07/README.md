# 1205_PA_07 — 명소 마커 아이콘 15종 (128×128 투명 PNG)

- 지시: 이슈 #279 `1205_PA_07` (마감 2026-12-07 12:00 KST) — "명소 마커 아이콘 15종(`mobile/app.html` `MK_RULES` 분류) 새로 제작. 128×128 PNG 투명 배경, 직접 제작한 것만"
- 기준 저장소/커밋: `barobogi/korea-3d-map-site` `main` **`91833c4777701f44c0ed8d5681085b6f288f0c0a`** (2026-12-07 06:17 +0900, 커밋 메시지: "fix: 지면(녹지·숲·물)을 지형 메시 위에 드레이프… (1206_PM_70, SW 2026.12.10.4)")
- 라이브 push 없음. 이 폴더는 샌드박스(`barobogi/AI_idea`) 제출물이며, 사이트는 patch로만 적용됩니다.

## 1. 결과 요약

| 항목 | 결과 |
|---|---|
| `MK_RULES` 분류 | **15종 확인** (아래 표, 2026-12-07 06:39 KST `mobile/app.html` 114~130행 실측) |
| 제작 아이콘 | **15종** (`MK_RULES` 1:1) + **예비 1종**(`attraction` 기본값) = PNG 16장 |
| 규격 | 전부 **128×128 PNG / RGBA / 배경 알파 0** — 15/15 전수 PASS (`verify/png_verify.json`) |
| 원본 소스 | 자체 작성 SVG 16개(`source/svg/`) + 생성 스크립트 3개 (외부 아이콘·폰트·이미지 0) |
| 브라우저 검증 | Chromium headless(Playwright) 412×915, **콘솔 오류 0 / 페이지 오류 0 / 실패 요청 0 / 텍스처 깨짐 0** (7개 캡처 전부) |
| 캡처 | 적용 전/후 412×915 각 2개 지역 + 근접 1개 지역, 2배율 1장, 비교 합성 3장 |
| 적용 | `patch/1205_PA_07_marker_icons.patch` (`git apply --binary`), 앱 코드 변경 **1줄** |

## 2. `MK_RULES` 실측 매핑 (15종 + 기본값 1종)

앱의 `mkKind()`는 위에서부터 **첫 일치**를 씁니다(정규식·순서 그대로). 아이콘 파일은 제안 경로 기준입니다.

| # | 분류키 | 정규식 (`mobile/app.html`) | 아이콘 | 핀 색 | 전국 마커 수* |
|---|---|---|---|---|---|
| 1 | `palace` | `/궁\|왕궁\|행궁\|경복\|창덕\|덕수\|창경\|경희/` | `marker_v2/icon_marker_palace.png` | `#4B4FA8` | 3 |
| 2 | `temple` | `/사찰\|절\|암자\|불교\|성당\|교회\|향교\|서원/` | `icon_marker_temple.png` | `#8A4E9E` | 26 |
| 3 | `museum` | `/박물관\|미술관\|기념관\|전시관\|과학관\|아카이브/` | `icon_marker_museum.png` | `#A9762F` | 102 |
| 4 | `library` | `/도서관\|북카페\|책방/` | `icon_marker_library.png` | `#2C7A69` | 28 |
| 5 | `campus` | `/대학\|캠퍼스\|학교\|고교\|중학\|초등/` | `icon_marker_campus.png` | `#3268BC` | 62 |
| 6 | `stadium` | `/경기장\|스타디움\|체육관\|운동장\|아레나\|돔\|야구\|축구/` | `icon_marker_stadium.png` | `#C4473C` | 24 |
| 7 | `themepark` | `/테마파크\|놀이공원\|랜드\|아쿠아리움\|동물원\|식물원\|워터파크/` | `icon_marker_themepark.png` | `#C14E93` | 14 |
| 8 | `spa` | `/온천\|스파\|찜질\|사우나\|족욕/` | `icon_marker_spa.png` | `#2D97A3` | 2 |
| 9 | `beach` | `/해수욕장\|해변\|백사장\|모래사장\|해안/` | `icon_marker_beach.png` | `#3FA9D6` | 24 |
| 10 | `bridge` | `/대교\|교량\|다리\|출렁다리\|구름다리/` | `icon_marker_bridge.png` | `#6D7684` | 24 |
| 11 | `market` | `/시장\|전통시장\|야시장\|먹거리\|상가\|아케이드/` | `icon_marker_market.png` | `#C67A22` | 60 |
| 12 | `viewpoint` | `/전망대\|타워\|스카이\|야경\|정상\|봉우리\|루프탑/` | `icon_marker_viewpoint.png` | `#3F4A57` | 1 |
| 13 | `park` | `/공원\|수변\|생태\|숲\|산책\|정원\|호수/` | `icon_marker_park.png` | `#3C8A4E` | 1,172 |
| 14 | `station` | `/역\|교통\|환승\|지하철\|터미널\|공항\|항구/` | `icon_marker_station.png` | `#2A4E86` | 4,741 |
| 15 | `heritage` | `/역사\|문화재\|유적\|전통\|한옥\|성곽\|고택\|능\|묘/` | `icon_marker_heritage.png` | `#7C4A2F` | 17 |
| – | (기본값) `attraction` | 어떤 규칙에도 없을 때 `mkKind()`가 반환 | `icon_marker_attraction.png` | `#6B57B8` | 1,085 |

\* `data/regions.json`의 `status=open` **256개 지역** `b/<코드>/block.json`을 받아, 앱이 실제 마커로 그리는 범위(`LM.slice(0,40)`)의 **7,385개** 명소 category를 `mkKind()`와 같은 방법으로 분류한 값입니다. 15종 모두 1건 이상 나타났습니다(`mapping/mapping_coverage.json`, 0건 분류 없음). 명소별 예시는 `mapping/MK_RULES_15_mapping.csv`에 있습니다.

## 3. 아이콘 15종

`captures/sheet_128_labeled.png` (128px 원본) · `captures/sheet_34px.png` (앱 실제 표시 크기 34 CSS px, 2배 확대 표시)

| 분류 | 그림 | 의도 |
|---|---|---|
| palace | 겹처마 전각 + 기둥 3개 | 궁·왕궁·행궁 |
| temple | 보륜이 달린 다층 석탑 | 사찰·성당·교회·향교·서원 |
| museum | 박공 + 열주 파사드 | 박물관·미술관·기념관 |
| library | 펼친 책 | 도서관·북카페 |
| campus | 학사모 | 대학·학교·캠퍼스 |
| stadium | 트랙 타원(경기장) | 경기장·체육관·운동장 |
| themepark | 관람차 | 테마파크·동물원·식물원 |
| spa | 김이 나는 욕조 | 온천·스파·찜질 |
| beach | 부챗살 파라솔 + 파도 | 해수욕장·해변·해안 |
| bridge | 주탑·케이블이 있는 다리 | 대교·교량·다리 |
| market | 장바구니 | 시장·상가·먹거리 |
| viewpoint | 쌍안경 | 전망대·타워·정상 |
| park | 나무 | 공원·숲·수변·정원 |
| station | 정면 전동차 | 역·터미널·공항·항구 |
| heritage | 기와지붕 한옥 | 역사·문화재·한옥·고택 |
| attraction (예비) | 별 | 규칙에 없는 명소 기본값 |

공통 규칙: 핀 머리 중심 (64,50) r=40, 꼬리 끝 (64,123), 흰색 단색 엠블럼, 분류별 중간 명도 색(흰 엠블럼 대비 확보), 위→아래 그라데이션 + 좌상단 림 하이라이트. 앱의 `ic.center.set(0.5,0)`(하단 기준)에 맞춰 꼬리 끝이 기준점이 됩니다.

## 4. 제작 방식 (직접 제작 증명)

- `source/gen_svg.py` — 도형 좌표·색을 파이썬으로 계산해 **SVG 16개를 생성**합니다. 외부 아이콘 세트·폰트·이미지를 읽지 않으며, SVG에는 `xmlns` 외 외부 참조가 없습니다.
- `source/render_png.py` — 그 SVG를 Chromium으로 그려 **`omit_background`(배경 투명)로 128×128 PNG**를 저장합니다. (외부 래스터 이미지 없음, 벡터 원본에서만 생성)
- `source/verify_png.py` — 결과 PNG를 전수 검사합니다.
- `source/analyze_mapping.py` — 위 2절의 전국 매핑 수치를 만든 스크립트입니다.

재현:
```bash
cd source
python3 gen_svg.py            # SVG 16개 생성 (source/svg/)
python3 render_png.py         # 128×128 투명 PNG 16장 (../icons/)
python3 verify_png.py         # 전수 검증 → ../verify/png_verify.json
python3 analyze_mapping.py    # 전국 매핑 집계 → ../mapping/
```
(`render_png.py`는 Playwright Chromium이 필요합니다. 이 환경에서는 `chromium_headless_shell` + 별도 sysroot 라이브러리로 실행했습니다.)

## 5. 검증 결과

### 5.1 PNG 전수 검사 — `verify/png_verify.json`
검사 항목: PNG 포맷, 정확히 128×128, RGBA, 모서리 4점 알파 0, 투명 픽셀 존재, 불투명 픽셀 존재, 캔버스 잘림 없음, 꼬리(64,120) 불투명.

- 필수 15종: **15/15 PASS**
- 예비 1종 포함 16종 전부 PASS
- 공통값: 알파 적용 면적 39.31~39.54%, bbox `[24,10,104,123]`, 모서리 알파 `[0,0,0,0]`, 꼬리 알파 255
- 16장 합계 116,253 bytes (평균 7.3KB)

### 5.2 실제 브라우저 캡처 — `verify/captures_summary.json`
로컬 정적 서버로 `mobile/app.html`을 열고, Playwright Chromium(SwiftShader WebGL)에서 **412×915 / is_mobile / has_touch / ko-KR**로 촬영했습니다. 적용 전(`site_before`, 원본 `app.html`)과 적용 후의 카메라 값을 동일하게 맞췄습니다(`yaw 0.62`, `pitch 0.85`, `dist 1200`, `tgt 0,0` — 로그의 `camera`/`dist`/`pitch` 값이 전/후 동일).

| 캡처 | 지역 | 콘솔 오류 | 페이지 오류 | 실패 요청 | 아이콘 응답 | 깨진 텍스처 | 캔버스 |
|---|---|---|---|---|---|---|---|
| `before_11110_default_412x915.png` | 종로구 11110 | 0 | 0 | 0 | 4건 200 | 0 | 412×915 |
| `after_11110_default_412x915.png` | 종로구 11110 | 0 | 0 | 0 | 4건 200 | 0 | 412×915 |
| `before_11140_default_412x915.png` | 중구 11140 | 0 | 0 | 0 | 9건 200 | 0 | 412×915 |
| `after_11140_default_412x915.png` | 중구 11140 | 0 | 0 | 0 | 9건 200 | 0 | 412×915 |
| `before_11140_near_덕수궁_412x915.png` | 중구·덕수궁 근접 | 0 | 0 | 0 | 9건 200 | 0 | 412×915 |
| `after_11140_near_덕수궁_412x915.png` (+`_x2.png`) | 중구·덕수궁 근접 | 0 | 0 | 0 | 9건 200 | 0 | 412×915 (2배율은 824×1830, 내부 캔버스 618×1372 — 앱이 픽셀비를 1.5로 제한) |
| `afterfix_11110_default_412x915.png` | 종로구 11110 + 선택 수정 | 0 | 0 | 0 | 4건 200 | 0 | 412×915 |

- 마커 스프라이트 수 = 명소 수(11110: 40, 11140: 25), 텍스처 목록과 실제 로드 파일이 일치합니다.
- 비교용 합성: `compare_11110_default.png`, `compare_11140_near.png`, `compare_afterfix.png` (좌: 적용 전, 우: 적용 후)

## 6. 적용 방법

```bash
cd korea-3d-map-site
git checkout -b 1205_pa_07_marker_icons
git apply --binary <이 폴더>/patch/1205_PA_07_marker_icons.patch
# (선택) 8절의 규칙 수정까지 적용할 때만
git apply <이 폴더>/patch/optional_station_regex.patch
```
- 바뀌는 것: `mobile/app.html` `mkTex()` 1줄 — `icons/icon_marker_<kind>.png` → `icons/marker_v2/icon_marker_<kind>.png`
- 추가되는 것: `mobile/icons/marker_v2/icon_marker_*.png` 16장 (기존 `mobile/icons/icon_marker_*.png` 160×160은 그대로 둡니다)
- 되돌리기: `git checkout -- mobile/app.html && rm -rf mobile/icons/marker_v2`
- 기존 아이콘은 160×160이지만 표시 크기는 `ICON_PX=34`(CSS px)로 고정되어 있어, 128×128로 바꿔도 배치·레이아웃은 변하지 않습니다(스프라이트 `scale`이 `pxScale(ICON_PX)`).

## 7. 데이터·에셋 출처와 라이선스

| 대상 | 출처 | 라이선스 |
|---|---|---|
| 아이콘 16장 | **이 작업에서 직접 제작**(자체 SVG 도형 좌표) | 자체 제작물, 상업적 이용 가능. 외부 아이콘 세트·폰트·이미지 사용 없음 |
| 아이콘 표시에 쓰인 지도·명소 데이터 | `barobogi/korea-3d-map-site` 공개 `block.json`/`ground_m.json`/타일 (OpenStreetMap ODbL 1.0 기반, 앱 자체 표기) | ODbL 1.0 — 캡처·검증 용도로만 읽었고 재배포하지 않음 |
| 문서용 시트의 한글 라벨 글자 | 이 환경의 시스템 폰트(WenQuanYi Zen Hei)로 그린 **문서 이미지 전용** | 아이콘 파일에는 글자·폰트가 포함되지 않음 |

- V-World·카카오·네이버 응답은 받지도 저장하지도 않았습니다.
- 사용자 위치: 캡처 과정에서 위치 권한을 허용하지 않았고, `mobile/app.html`에는 `navigator.geolocation` 호출이 없습니다. 제출물 어디에도 위치·좌표(사용자 단말 위치)를 저장하지 않았습니다.
- 건물 높이·명칭을 새로 만들지 않았습니다(아이콘은 분류 기호일 뿐, 지형·건물 데이터를 건드리지 않음).

## 8. 발견 사항 — `MK_RULES`의 `역` 규칙이 `역사/문화`를 `station`으로 분류합니다

아이콘 제작 중 실측한 **기존 규칙의 동작**입니다(이번 제출물은 규칙을 바꾸지 않았습니다).

- `['station',/역|교통|…/]`의 `역`이 **`역사/문화`의 ‘역’**에도 일치해, 15번 `heritage`보다 먼저 잡힙니다.
- 전국 256개 지역 7,385개 명소 중 **3,817건**이 이 때문에 `station`(전동차) 아이콘으로 분류됩니다. 대표 예: `경복궁 근정전 (국보)`·`경복궁 광화문 (정문)`·`숭례문` (category `역사/문화`).
- 현재 분포: `station` 4,741건(64%) 중 3,817건이 이 경우이고, `heritage`는 17건뿐입니다.
- 최소 수정안: `['station',/역$|교통|…/]` 처럼 `역`을 **끝 글자**로 제한하면 `교통/역`·`교통/지하철역`은 그대로 두고 `역사/…`만 `heritage`로 넘어갑니다. 이 변경은 위 3,817건만 `station → heritage`로 바꾸고 다른 분류는 바꾸지 않습니다(`patch/optional_station_regex.patch`, 1줄).
- 적용 예시 캡처: `captures/compare_afterfix.png` (좌: 규칙 그대로, 우: `역$` 수정) — 광화문광장·세종대왕 동상 등이 한옥(heritage) 아이콘으로 바뀝니다.
- 규칙 변경은 지시 범위 밖이라 **별도 patch로만** 두었습니다. 채택 여부는 만복 판단에 맡깁니다.

## 9. 폴더 구성

```
팔자/1205_PA_07/
  README.md
  mapping/MK_RULES_15_mapping.csv      # 15종 + 기본값 매핑표(정규식·색·전국 건수·예시)
  mapping/mapping_coverage.json        # 집계 원자료(256개 지역·7,385건, 규칙 수정 영향)
  icons/icon_marker_*.png              # 128×128 RGBA 16장 (15종 + 예비 attraction)
  source/gen_svg.py                    # SVG 생성기(직접 제작 원본)
  source/render_png.py                 # SVG → 128×128 투명 PNG (Chromium)
  source/verify_png.py                 # 규격 전수 검사
  source/analyze_mapping.py            # 전국 매핑 집계
  source/svg/*.svg                     # 재현 가능한 원본 벡터 16개
  patch/1205_PA_07_marker_icons.patch  # 적용 patch(바이너리 포함, 앱 1줄 + PNG 16장)
  patch/optional_station_regex.patch   # (선택) 8절 규칙 1줄 수정
  captures/…                           # 전/후 412×915, 2배율, 비교 합성, 아이콘 시트
  verify/png_verify.json               # PNG 검증 결과(전수)
  verify/captures_summary.json         # 캡처별 콘솔·요청·텍스처 검증 결과
```

## 10. 한계·확인하지 못한 것

- 캡처는 로컬 정적 서버 + headless Chromium(SwiftShader) 환경입니다. 실제 iPhone/Android 실기기 GPU 렌더링과 미세한 색 재현은 확인하지 못했습니다.
- 저사양 모드(`LowPower`)·야간 조명·사진 모드에서의 마커 표시는 별도로 확인하지 않았습니다(아이콘 경로 변경만 하므로 동작은 동일).
- 2배율 캡처의 내부 캔버스는 앱이 픽셀비를 1.5로 제한해 618×1372입니다(스크린샷 파일은 824×1830).
