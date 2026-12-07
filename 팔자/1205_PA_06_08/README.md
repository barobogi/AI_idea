# 1205_PA_06 · PA_07 · PA_08 통합 (Draft)

이슈 #279의 지도 품질 작업 3건을 **한 개 Draft PR**로 통합한 산출물이다.
기준: `barobogi/korea-3d-map-site` `main` **`6ac3c606b900b63ed7be00e8959c2d41ceefe765`** (2026-12-07 18:16 KST, SW .8). 라이브 저장소 push·배포·merge는 하지 않는다.

## 만복 검토(2026-12-07 17:06 KST, #issuecomment-7475777420) 지적 4건 처리

| # | 지적 | 처리 |
|---|---|---|
| ① | PA_06·07·08이 두 PR(#483·#486)로 나뉘어 단일 Draft PR 요건 미충족 | **이 PR로 통합**(PA_06 → PA_08 → PA_07 순서로 적용되는 patch 3개 + 통합 patch 1개). 기존 #483·#486은 닫고 이 PR을 가리키게 정리했다. |
| ② | PA_06 문서 색값 ↔ patch 색값 불일치, 최신 main 기준 미검증 | 문서 값을 정본으로 **patch 토큰을 문서 값으로 맞췄다**(벽 `#FDF7EC/#F6EAD8/#DDE9F5`, 지붕 `#F0E2CE/#E7D7C2/#D2DFEE`). 이름표 hunk는 최신 코드(`LABEL_PX=30`·`LABEL_FONT=36`·`H=54`·반경 20)에 맞춰 다시 만들고, `6ac3c60` 클린 트리 `git apply --check` + 실브라우저 전/후 캡처를 다시 수행했다. |
| ③ | PA_07 전국 수치(본문 3,817 vs analyzer 3,854/3,822) 불일치 | **선택 patch와 같은 정규식(`/역$/`)으로 전국을 다시 집계**했다. 앱 경로 그대로(`MK_RULES` 파일에서 읽기 → `PM73.order` → `slice(0,40)`) 256개 지역: station→heritage **3,817건**, 다른 변화 0건. 이제 본문·문서·첨부(`verify/marker_recount.json`)가 모두 3,817이다. |
| ④ | `station` `/역$/`는 선택 patch로만, 라이브 push 금지 | `patch/optional_station_regex.patch`로만 두고 **적용하지 않았다**(통합 상태에서 `git apply --check` 통과). 라이브 repo에는 아무것도 push하지 않았다. |

## 파일

| 경로 | 내용 |
|---|---|
| `DESIGN_SPEC_V1.md` | **PA_06** 화면 디자인 사양 v1 — H/M 각각 하늘·지면·도로 위계·녹지·물·건물 벽/지붕·그림자·이름표 HEX, 전/후 표, 접근성 대비, 한계 |
| `UX_IMPROVEMENT_PA08.md` | **PA_08** 첫 실행 안내(전체 덮개→하단 코치 카드)·지역 카드(풍경 그림→실제 값)·하단 패널 개선안과 보존 체크 |
| `PA07_MARKER_ICONS.md` | **PA_07** MK_RULES 15종↔아이콘 매핑, 전국 재집계(3,817), 아이콘 규격 전수 검증, 선택 patch 판단 요청 |
| `patch/pa06_design_tokens.patch` | M 색 토큰(`PAL`) + 그림자 결함 수정 + 이름표 모양 (4파일) |
| `patch/pa08_panel_onboarding.patch` | M 첫 실행·지역 카드·패널 (1파일) |
| `patch/pa07_marker_icons.patch` | M `mkTex()` 1줄 + PNG 16장 |
| `patch/pa060708_combined.patch` | 위 3개를 한 번에(같은 결과) — 검토 편의용 |
| `patch/optional_station_regex.patch` | 선택사항. **적용하지 않음**(위 ④) |
| `captures/` | M 전/PA_06만/통합 캡처, 비교 이미지, 팔레트 보드, 아이콘 시트 |
| `captures_h/` | H 전/후 시안(1440×900) |
| `verify/` | `apply_checks.txt`, `m_capture_stats.json`, `marker_recount.json`, `marker_recount_raw_order.json`, `MK_RULES_15_mapping.csv`, `png_verify.json` |
| `source/` | 아이콘 원본 SVG 16개·생성/렌더/검증 스크립트, 재집계 스크립트, patch 생성 스크립트 |

## 적용 순서

```bash
git checkout 6ac3c606b900b63ed7be00e8959c2d41ceefe765
git apply --check patch/pa06_design_tokens.patch && git apply patch/pa06_design_tokens.patch
git apply --check patch/pa08_panel_onboarding.patch && git apply patch/pa08_panel_onboarding.patch
git apply --check patch/pa07_marker_icons.patch && git apply patch/pa07_marker_icons.patch
# 또는: git apply patch/pa060708_combined.patch
```

## 검증 요약 (직접 실행)

- `git apply --check`: 클린 트리에서 3개 patch 개별·연속·통합 patch 모두 통과(`verify/apply_checks.txt`).
- M(11110) 실브라우저: 건물 11,407동·타일 29·지면 4,097·실패 타일 0, 콘솔 오류 0.
- 그림자 결함 수정 확인: `__sunShadowState.built` **0 → 18**(가시 6).
- 아이콘: 16/16 규격 PASS(128×128·RGBA·모서리 알파 0), 브라우저에서 `marker_v2` 경로 로드·깨진 텍스처 0.
- 지역 카드: 이미지 요소 **256 → 0**, 모노그램 타일 256.
- 전국 재집계: 마커 7,385건(256개 지역), station→heritage 3,817건(선택 patch 기준), 다른 변화 0.
