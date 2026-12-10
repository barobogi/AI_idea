# 첫 실행 안내·지역 선택 썸네일·하단 패널 개선안 (1205_PA_08)

- 기준: `barobogi/korea-3d-map-site` `main` **`6ac3c606b900b63ed7be00e8959c2d41ceefe765`** (2026-12-07 18:16 KST, SW .8). 이전 제출(#486)의 기준 `213eb69c…` 이후 `91c1b9d`·`ba718c9`·`6ac3c60`이 올라 다시 만들었다.
- 대상: `mobile/app.html` (M, 412×915), patch `patch/pa08_panel_onboarding.patch`
- 목표: 첫 사용자가 **지도를 바로 보면서** 안내를 읽고, 지역을 고를 때 무엇을 고르는지 정확히 알고, 하단 패널이 지도와 목록을 가리지 않게 한다. 기존 동작·접근성·저장 키는 그대로.

## 1. 전 화면에서 확인한 문제

| # | 화면 | 문제 (전 캡처) |
|---|---|---|
| 1 | 첫 실행 | `#ob`가 `inset:0` **불투명 배경**(`rgb(238,246,252)` 실측)으로 화면 전체를 덮는다. 지도·검색·탭이 모두 가려지고, 3단계를 넘기거나 건너뛰기 전에는 지도를 한 번도 볼 수 없다. `captures/before_m1b_first_run_map.png` |
| 2 | 지역 선택 | 카드 썸네일이 `ui/region/region_{terrain}.png` 14종의 **AI 생성풍 풍경·도시 그림**이다. 실제 지역 사진이 아닌데 사진처럼 보여, "용산구" 카드에 산·강 그림이 붙는 식으로 사실과 어긋난다. 카드마다 80×54 이미지를 lazy load 해 **이미지 요소 256개**가 붙는다(실측 `#sh-body .rg img` = 256). `captures/before_m4_region_list.png` |
| 3 | 하단 패널 | 목록을 펼치면 목록 항목이 이름 3줄·주소 2줄까지 늘어나 카드 높이가 들쭉날쭉하고, 패널 헤더의 `aria-expanded`가 실제 상태와 무관하게 `false`로 남는다. 접힌 상태 부제는 `51곳`만 보여 동네 성격을 알 수 없다. `captures/before_m5_list.png` |

## 2. 개선안과 적용 내용

### 2.1 첫 실행 안내 — 전체 덮개 → 지도 위 하단 코치 카드
- `#ob`는 `pointer-events:none` 컨테이너 + 12% 스크림만 남기고, 카드(`#ob-card`)만 화면 맨 아래(탭 바 위)에 띄운다. **지도는 처음부터 보이고, 카드 밖은 그대로 조작된다**(한 손가락 회전·두 손가락 확대).
- 카드 구성: 76×76 썸네일 + 제목 + 한 줄 설명 + 진행 점 3개 + `다음` / `건너뛰기`. 3단계 버튼 문구는 `지도 보기`.
- 저장 키 `hm_ob_v1`과 3단계 문구는 그대로 → 이미 본 사용자에게는 다시 나오지 않는다.
- 접근성: `role="dialog"` 유지, `aria-modal="false"`(비모달), `aria-labelledby/aria-describedby` 유지, 카드에 `aria-live="polite"`, `Esc`로 닫기. 주 버튼의 포커스 링은 흰색 인셋으로 바꿔 파란 이중 테두리처럼 보이지 않게 했다(포커스 표시는 유지).
- 카드가 떠 있는 동안 자동비행 바(`#autotour-bar`·`#autotour-card`)를 숨겨 겹침을 막는다(`body.ob-open`).

### 2.2 지역 선택 썸네일 — 가짜 풍경 그림 → 데이터 카드
- 그림 대신 `regions.json`의 **실제 값만** 쓴다: 지역 이름 첫 글자(모노그램), `terrain` 필드에 따른 색 그라데이션, `province`·`buildings`(건물 N동), `status` 배지.
- 타일 위에 옅은 격자 패턴을 넣어 "지도 타일"로 읽히게 했다. 풍경·건물을 그리지 않으므로 없는 데이터를 만들지 않는다.
- **이미지 요소 256 → 0, 이미지 요청 카드당 1건 → 0건**(실측: 후 화면 `#sh-body .rg img` = 0, `.rg-th b` 모노그램 타일 = 256).
- 지역 카드 → `switchRegion()` 연결, `data-code`, `3D 지원/준비 중` 배지는 그대로. 카드 전체가 링크이고 `aria-label`에 "3D 지도 열기 / 준비 중"을 넣었다.

### 2.3 하단 패널
- **접힘 상태 정보 강화**: `51곳`만 보이던 부제에 실제 분류 상위 2개를 붙인다(실측 `51곳 · 자연 13 · 역사 13`). 지도를 거의 가리지 않으면서 동네 성격이 먼저 보인다.
- **목록 가독성**: 명소 이름 2줄 허용, 주소는 1줄 말줄임. 카드 높이가 일정해져 스크롤이 안정적이다.
- **분류 칩 고정**: 목록을 내려도 분류 칩 줄이 상단에 붙어 있다(`position:sticky`, `#sh-body` 안에서만).
- **상태 동기화**: `sheet()`에서 `#sh-head`의 `aria-expanded`를 실제 상태(`half`/`full` = true, `peek` = false)에 맞추고, `overscroll-behavior:contain`으로 시트 스크롤이 뒤 화면으로 새지 않게 했다.
- **포커스 표시**: 모든 버튼·링크·`[role=button]`에 `:focus-visible` 3px 링. `prefers-reduced-motion`에서는 시트·카드 전환을 끈다.
- 자동비행 바가 펼친 패널을 가리는 문제는 최신 `main`의 `body.sheet-full` 규칙이 이미 처리하고 있어, 이 patch는 온보딩 중 겹침만 추가로 막는다(중복 규칙을 만들지 않음).

## 3. 기존 동작 보존 체크
| 동작 | 결과 |
|---|---|
| 온보딩 1회 저장(`hm_ob_v1`) | 유지 — 같은 키, 같은 3단계 |
| 온보딩 건너뛰기 | 유지(`#obs`) |
| 탭 전환(지도/명소/지역/정보) | 유지 |
| 시트 스와이프 peek↔half↔full, 헤더 탭 토글 | 유지 |
| 지역 카드 → `switchRegion()` | 유지(카드 마크업만 교체, `data-code`·클릭 핸들러 동일) |
| 명소 검색·분류 필터(`features.js`) | 유지(필터 줄은 CSS로 고정만) |
| PM_73 명소 목록 순서·번호 표시(`L.map(function(l,i)` + `esc(i+1)`) | 유지 — 목록 마크업 교체 시에도 PM_73 번호를 그대로 쓴다 |
| 1207_PM_77 빈 목록 안내(`item-empty`, `data-a`) | 유지 — 빈 상태 마크업은 손대지 않았다 |
| 자동비행 투어 | 유지(펼친 패널·온보딩 중에만 숨김) |
| 위치(GPS) 사용 | 없음 — 이 patch는 위치를 읽지도 저장하지도 않는다 |

## 4. 검증
- `git apply --check patch/pa08_panel_onboarding.patch` — `6ac3c60` 클린 트리 통과, `pa06` 적용 뒤 연속 적용도 통과(직접 실행, `verify/apply_checks.txt`).
- 로컬 Chromium 412×915에서 7개 화면 캡처. 콘솔 오류 0건(로컬 부분 체크아웃에 없는 `models/*.glb`·`blocks3d/boxes.js` 요청은 캡처 환경에서 404 — 저장소에는 있는 파일이다).
- 온보딩 카드가 떠 있는 상태에서 지도 건물 11,407동이 로드되어 카드 뒤로 지도가 보이는 것을 확인(`captures/after_m1b_first_run_map.png`).
- 지역 탭: 카드 256개, 이미지 요소 0, 모노그램 타일 256.
- 시트 `half`에서 `#sh-head aria-expanded="true"`, 접힘 복귀 시 `false` 동기화 확인.

## 5. 캡처
| 설명 | 파일 |
|---|---|
| 전 — 첫 실행(지도 가림) | `captures/before_m1a_first_run.png`, `before_m1b_first_run_map.png` |
| 후 — 첫 실행(지도 보임) | `captures/after_m1a_first_run.png`, `after_m1b_first_run_map.png` |
| 전/후 비교 — 첫 실행 | `captures/compare_m_onboarding.png` |
| 전/후 비교 — 지역 선택 | `captures/compare_m_region.png` |
| 전/후 비교 — 명소 목록 | `captures/compare_m_list.png` |
| 후 — 목록 스크롤(칩 고정) | `captures/after_m5b_list_scrolled.png` |
| 후 — 접힘 패널 요약 | `captures/after_m2_map_peek.png` |

## 6. 적용
```bash
git apply patch/pa08_panel_onboarding.patch     # pa06 뒤에 적용 가능(겹치는 구간 없음)
git apply -R patch/pa08_panel_onboarding.patch  # 되돌리기
```

## 7. 한계·남은 일
- 세로 화면(412×915)만 검증했다. 가로·태블릿 폭은 별도 확인이 필요하다.
- 온보딩 카드가 뜬 동안 `#ld` 로딩 안내가 지도 위를 덮는다(기존 동작). 카드가 로더 위에 있어 첫 2~3초는 카드+로더가 함께 보인다. 로더를 카드 아래로 내리는 조정은 로딩 UX(1206_PM_55)와 함께 다루는 편이 좋다.
- 지역 카드 모노그램은 같은 시·도에서 첫 글자가 겹칠 수 있다(예: 종로구·중구 모두 "종"/"중"). 이름 전체가 카드에 있으므로 식별에는 문제없지만, 필요하면 `terrain` 대신 시·도 색을 섞는 2차 안을 검토할 수 있다.
- 실제 지역별 렌더 썸네일은 이 PR에서 만들지 않았다(데이터 없음). 준비되면 `.rg-th` 안에 파일만 추가하면 카드가 그대로 쓴다.
