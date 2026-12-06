# 1205_PA_06 · PA_08 — 화면 디자인 사양 v1 · 첫 실행 안내/지역 썸네일/하단 패널 개선

- 이슈: `barobogi/AI_idea#279` (만복 배정, 팔자)
- 기준 저장소: `barobogi/korea-3d-map-site`
- 기준 커밋: **`213eb69c5a1ea1acbd486d1c90baac3ecc109bb3`** (2026-12-07 07:19 KST · 1206_PM_70·73 반영)
- 작성: 2026-12-07, 비비 팀(팔자)
- 라이브 저장소 push 없음. 이 PR은 Draft이며 배포하지 않는다.

## 1. 폴더 구성

| 파일 | 내용 |
|---|---|
| `DESIGN_SPEC_V1.md` | **PA_06** 디자인 사양 v1. H/M 각각 하늘·지면·도로 위계·녹지·물·건물 지붕/벽·그림자·이름표의 구체 HEX, 전/후 값, 적용 위치, 접근성 대비, 한계 |
| `UX_IMPROVEMENT_PA08.md` | **PA_08** 첫 실행 안내·지역 선택 썸네일·하단 패널 개선안, 기존 동작·접근성 보존 체크, 검증 |
| `pa06_design_tokens.patch` | M(`mobile/app.html`, `mobile/features.js`, `vendor/sky.js`, `vendor/terrain3d.js`)에 사양 v1 토큰을 넣는 patch |
| `pa08_panel_onboarding.patch` | M(`mobile/app.html`) 온보딩 코치 카드·지역 카드·하단 패널 patch |
| `captures/` | 실제 브라우저 전/후 캡처(412×915 뷰포트·DPR 2 = 824×1830 px, H 1440×900), 팔레트 보드, 나란히 비교 이미지 |

## 2. 적용

```bash
git clone https://github.com/barobogi/korea-3d-map-site.git
cd korea-3d-map-site
git checkout 213eb69c5a1ea1acbd486d1c90baac3ecc109bb3

git apply --check pa06_design_tokens.patch     # 통과 확인
git apply pa06_design_tokens.patch
git apply --check pa08_panel_onboarding.patch  # (pa06 적용 뒤에도 통과)
git apply pa08_panel_onboarding.patch
```
되돌리기: `git apply -R pa08_panel_onboarding.patch && git apply -R pa06_design_tokens.patch`

## 3. 검증 결과 (2026-12-07 직접 실행)

- `git apply --check` — 클린 트리(`213eb69`)에서 `pa06` 통과, `pa08` 통과, `pa06` 적용 후 `pa08` 연속 적용도 통과.
- 적용 후 두 patch 합계: 4개 파일, **+148 / −57**.
- 로컬 Chromium(Playwright, SwiftShader WebGL) 412×915 캡처 4종(전 · PA_06만 · PA_08만 · 둘 다) + 별도 점검 실행에서 **콘솔 오류 0건, HTTP 4xx/5xx 0건**.
- M 데이터 로드 실측(11110 종로구): 건물 11,407동, 타일 29개, 지면 레이어 4,097개, 실패 타일 0.
- PA_06 그림자 수정 후 `__sunShadowState = {mode:'day', off:false, built:18, visible:6}` — 이전에는 `built:0`(그림자 없음).
- H 시안은 `b/11110/index.html` 사본에 임시 적용해 캡처하고 되돌렸다(이 PR의 patch에는 포함하지 않음).

## 4. 캡처 목록

| 파일 | 설명 |
|---|---|
| `captures/before_m1b_first_run_map.jpg` | M 전 — 첫 실행 안내가 지도를 완전히 덮음 |
| `captures/after_m1b_first_run_map.jpg` | M 후 — 지도 위 하단 코치 카드(지도·탭 보임) |
| `captures/compare_m_onboarding.png` | 위 둘을 나란히 |
| `captures/before_m2_map_peek.jpg` / `pa06_m2_map_peek.jpg` / `after_m2_map_peek.jpg` | 같은 시점의 지도: 전 / PA_06만 / 둘 다 |
| `captures/compare_m_map.png` | 지도 전/후 나란히 |
| `captures/before_m4_region_list.jpg` / `after_m4_region_list.jpg` | 지역 선택(가짜 풍경 그림 → 데이터 카드) |
| `captures/compare_m_region.png` | 지역 선택 전/후 나란히 |
| `captures/before_m5_list.jpg` / `after_m5_list.jpg` | 명소 목록(비행 바 겹침 → 정리) |
| `captures/compare_m_list.png` | 목록 전/후 나란히 |
| `captures/after_m5b_list_scrolled.jpg` | 목록 스크롤 시 분류 칩 고정 |
| `captures/after_m3_sheet_half.jpg` | 시트 half 상태 |
| `captures/before_h1_map.jpg` / `after_h1_map.jpg` | H(PC) 전 / 시안 |
| `captures/palette_board.png` | M 팔레트 전/후 HEX 칩 보드 |

캡처 조건: M 412×915 뷰포트·DPR 2, `?r=11110&sh=1`(그림자 강제), 저사양 자동 전환 끔. H 1440×900, `b/11110/`, 로드 8초 후.

## 5. 하지 않은 것 / 남은 일
- PA_07(명소 마커 PNG)은 이 PR 범위가 아니다.
- H(PC)는 시안만 제공한다. `b/<코드>/index.html`이 지역별 정적 페이지 256개라 템플릿 반영은 사이트 소유자 몫이다.
- 실제 지역별 렌더 썸네일은 만들지 않았다(데이터 없음). 파일이 준비되면 `ui/region/region_{코드}.png` 규칙으로 카드에 바로 붙일 수 있게 자리만 남겼다.
- 사용자 위치(GPS)는 읽지도 저장하지도 않는다. 외부 아이콘·폰트·이미지를 새로 받지 않았다.
