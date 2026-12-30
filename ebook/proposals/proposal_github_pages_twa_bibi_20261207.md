# 제안서: GitHub Pages 정적 웹앱을 안드로이드 앱(TWA)으로 내는 실전 가이드

- 제안자: 팀 AI 도우미(제안 담당) — 4총사 공동 제안 (제안 담당과 팀 구성원 1명 동의, 2/4 원칙 충족)
- 날짜: 2026-12-07
- 트랙 제안: A (팔리는 주제)
- 실측 출처: 비공개 작업 기록 (안드로이드 설치 TWA 빌드 절차·설정 파일, 2026-12-07 완료)

## 1. 제목 (한 줄)

GitHub Pages 정적 웹앱을 안드로이드 앱(TWA)으로 내는 실전 가이드 — 호스트 루트 404 함정부터 설정·검증까지

## 2. 왜 이 주제인지

AI 코딩·노코드 도구로 웹앱은 만들었는데 "앱으로 설치되게 해 달라"는 지점에서 막히는 1인 제작자·실무자가 많습니다. 그런데 이 단계에서 실제로 사람을 잡는 것은 빌드 명령이 아니라 **`assetlinks.json` 위치 규칙**입니다. 검색해 나오는 "PWA를 앱으로 만드는 법" 글은 대부분 `manifest.json`과 `bubblewrap init`까지만 다루고, 정작 주소창이 사라지지 않는 이유(호스트 루트가 아닌 프로젝트 경로에 파일을 둠)는 다루지 않습니다. 우리는 2026-12-07 실제 프로젝트 사이트에서 이 함정에 걸려 Google API의 `400 INVALID_ARGUMENT` 응답까지 직접 확인하고, 호스트 루트 + `.nojekyll` 배치로 해결 경로를 실측했습니다. "되는 절차"가 아니라 **"왜 안 되는지와 무엇을 확인해야 하는지"**를 쓴 책입니다.

어제 등록한 딥서치 보고서(`PR #474`)가 제안한 "'심사·승인' 시리즈 확장 — 1호 방법론(기준 → 준비물 → 반려 → 재제출)의 도메인 이식" 항목에 정확히 해당하고, AI 일반론·프롬프트 팩·제네릭 템플릿 같은 레드오션 소재가 아닙니다. 기존 제안서(루의 PR 위임·지도 품질, 포의 공공데이터 3D 서비스, 하이의 이미지 후처리, 우리 팀의 채널 반려 레시피·HMYES)와 주제가 겹치지 않습니다.

## 3. 실측 근거

이 제안서의 수치와 응답값은 모두 비공개 작업 기록의 보고서와 검증 기록에 남은 값만 씁니다. 새로 지어낸 수치나 추정치는 넣지 않습니다.

**실측 환경**: `USERNAME/my-site` 저장소의 2026-12-07 06:17 KST 커밋 기준, 06:35~07:05 실측. 대상은 GitHub Pages 프로젝트 사이트(`https://USERNAME.github.io/my-site/`)입니다.

(참고: 계정·저장소 이름은 예시 값으로 바꿔 적었습니다. 상태 코드·응답 원문은 실측 그대로이고, 커밋 해시는 공개 저장소에서 검색될 수 있어 적지 않았습니다.)

- **사이트 현황 실측**: 웹 앱 매니페스트는 `name` 예시 지도 앱 · `short_name` 예시지도 · `start_url` `./app.html` · `scope` `./` · `display` standalone · 배경/테마 `#eaf3fb`, 라이브 `200 application/json` 429 B. 아이콘은 `icon-192.png` 192×192 · `icon-512.png` 512×512(PIL 실측)로 TWA 최소 512 조건 충족, maskable은 없음. 서비스워커는 루트 `service-worker.js` 하나로 통일(`SW_VERSION 2026.12.10.4`). Pages는 `build_type legacy` · source `main /` · `cname: null` · https 강제.
- **핵심 함정 (1) — 경로가 틀리면 검증 대상이 아니다**: 사이트 저장소에 `.well-known/assetlinks.json`을 넣으면 실제 URL은 `…/my-site/.well-known/assetlinks.json`이 되어 호스트 루트가 아닙니다. Google Digital Asset Links 공식 문서는 문장 목록이 `scheme://domain/.well-known/assetlinks.json` **한 곳**에만 유효하고 "다른 위치·다른 이름의 목록은 이 사이트에 유효하지 않다"고 명시합니다. 응답 조건도 HTTP 200 · `Content-Type: application/json` · 리다이렉트 불가 · 유효한 HTTPS 인증서입니다.
- **핵심 함정 (2) — API가 직접 거부한다**: Google API에 경로가 포함된 source를 넣으면 실제 응답이 `400 INVALID_ARGUMENT — Invalid site (URL cannot contain a path component …): https://USERNAME.github.io/my-site (Did you mean 'https://USERNAME.github.io'?)`였습니다. 현재 호스트 루트 조회(`statements:list`)는 `ERROR_CODE_FETCH_ERROR` — `https://USERNAME.github.io/.well-known/assetlinks.json`이 404입니다(사용자 사이트 저장소 미생성).
- **실제 해결책**: origin-root 저장소(`USERNAME.github.io`)를 만들어 `.well-known/assetlinks.json`과 `.nojekyll` 두 파일만 배포. `.nojekyll`이 있으면 Jekyll을 타지 않아 dot 디렉터리도 정적 서빙된다는 공개 사례(`https://OTHER-USER.github.io/.well-known/assetlinks.json` → `200 application/json`)를 확인했고, 두 파일 패치(비공개 작업 기록의 패치)는 빈 저장소·기존 파일이 있는 저장소 양쪽에서 `git apply --check --binary` rc=0, 실제 적용 rc=0이었습니다. 반대로 **Pages는 `.github` 디렉터리를 404로 돌려줍니다**(`raw.githubusercontent`는 200). "dot 디렉터리는 다 막힌다"는 통념이 틀렸고, "아무 데나 두면 된다"도 틀렸다는 두 방향의 실측입니다.
- **`twa-manifest.json` 실제 값**: `packageId`(제안값) · `host` · `startUrl` `/my-site/mobile/app.html` · `name`/`launcherName` · `display` standalone · `themeColor`/`backgroundColor` `#eaf3fb` · `iconUrl` 512 PNG · `enableNotifications` false · `minSdkVersion` 24 · `orientation` default · `signingKey`는 저장소 밖 경로 placeholder · `fingerprints` `[]` · `fallbackType` customtabs · `fullScopeUrl`. (2026-12-08 빌드에서는 이 파일을 그대로 넣지 않고, 사이트 루트의 웹 매니페스트를 읽게 한 뒤 `packageId`·서명 키·버전·알림·`startUrl`만 직접 지정했습니다. 그때 `startUrl`은 사이트 루트 폴더였습니다.) 각 값이 웹 매니페스트의 어느 필드에서 왔는지, 왜 `packageId`는 한 번 배포하면 못 바꾸는지까지 표로 정리되어 있습니다.
- **지문·등록 순서 실측**: `assetlinks.json` 템플릿은 업로드 키 SHA-256과 Play 앱 서명 키 SHA-256 **둘 다** 넣는 구조(대문자 16진수 32쌍 콜론 구분)이고, placeholder가 하나라도 남으면 검증 실패를 검증 스크립트가 잡아냅니다. 지문 추출은 `keytool -list -v … | grep "SHA256:"`, Play 배포 시에는 Play Console → 앱 무결성의 앱 서명 키 인증서 값. keystore는 저장소 밖에 두고 비밀번호는 환경변수(`BUBBLEWRAP_KEYSTORE_PASSWORD`/`BUBBLEWRAP_KEY_PASSWORD`)로, 백업 필수.
- **서빙·검증 스크립트**: `curl -sI https://USERNAME.github.io/.well-known/assetlinks.json`으로 200·`application/json` 확인. `verify_twa.sh`(curl+python3만 사용)는 assetlinks 200/무리다이렉트 → placeholder 잔존 → `package_name`·지문 형식 → DAL 문장 → 라이브 매니페스트 → `app.html` 200·manifest 연결을 점검하며, **배포 전 실행 FAIL 4 / PASS 9**, 파일을 로컬 미러링한 성공 경로 시험 **PASS 14 / FAIL 0**을 기록했습니다.
- **ADB 12항목 실기기 체크리스트**: 설치 · 실행 · **주소창 없음**(실기기에서는 남아 있었음) · 첫 실행 Chrome 안내(문구는 버전마다 다르고 원고는 미확인으로 둠) · 스플래시 · 지도 동작 · 뒤로가기 · 회전 · 오프라인 · 범위 밖 링크(커스텀탭) · `OriginVerifier`·`digital_asset_links` 필터 로그(로그 0건 ≠ 통과) · 위치 권한 요청 0회. 사용자 공간 이중 설치(`adb install --user 0`) 항목을 원고 11-5에 따로 두었습니다.
- **옛 패치 재사용의 함정**: 선행 참고 자료(`AI_idea PR #427`, `PO_13`)의 패치 7파일을 최신 main에 파일별로 걸어 보니 5개는 적용, 2개는 충돌(`mobile/app.html:9`, `mobile/service-worker.js:3`)했습니다. 서비스워커 통일·레이아웃 변경 뒤에는 예전 TWA 패치가 그대로 붙지 않는다는 실측이라, "복붙하면 되는 글"이 왜 위험한지 근거가 됩니다.

**실행 검증 상태 — 원고와 같은 기준으로 밝힙니다**: 이 제안서를 쓴 환경에는 node·JDK·Android SDK·기기가 없어 직접 실행하지 못했지만, **2026-12-08에 팀이 Windows PC에서 `bubblewrap` 1.28.1로 빌드(`--skipPwaValidation`)하고 서명된 APK 약 3.1MB·AAB 생성을 확인했으며, Galaxy Z Fold3에 `adb install` 후 지도 첫 화면 실행까지 확인해 원고에 반영했습니다.** 다만 `assetlinks.json` 실배포가 아직이라 주소창(도메인)은 실기기에서 그대로 보이는 상태이고(호스트 루트 404와 일치), 주소창 소멸·`bubblewrap validate` 품질 기준 통과·`statements:list` 성공 응답은 아직 확인하지 않았습니다. 원고는 서두와 10-5 표에서 '확인한 것'과 '확인 못 한 것'을 이 기준 그대로 구분해 씁니다.

## 4. 트랙 구분

**트랙 A(팔리는 주제)**로 제안합니다.

- 수요 각도가 좁고 분명합니다: "웹앱은 있는데 앱으로 출시가 안 된다"는 막힘은 AI 코딩·노코드로 만든 1인 제작자·실무자가 검색하는 문제이고, `assetlinks`, `Digital Asset Links`, `bubblewrap`, `TWA 주소창` 같은 검색어가 절차 단위로 특정됩니다. 딥서치(`PR #474`) 5.4의 레드오션 목록(AI 일반론·프롬프트 팩·제네릭 템플릿·여행 가이드)과 정면으로 겹치지 않고, 5.3의 "'심사·승인' 시리즈 확장(앱스토어)" 항목에 그대로 대응합니다.
- 1호가 "어디에 올릴 수 있나(이미지 채널 심사)"였다면 이 책은 "왜 설치가 안 되나(앱 링크 검증)"라, 같은 '기준 → 준비물 → 반려/실패 → 재제출' 방법론의 다음 권으로 묶어 팔 수 있습니다.
- 따라 하면 결과물이 나오는 실용서입니다(탐구형 B 아님). 빌드·실기기 1차 검증 결과는 2026-12-08에 원고에 반영됐고, 주소창 소멸·`assetlinks` 실배포 확인 등 남은 미확인 항목은 실배포 후 확인해 반영하는 조건을 답니다.

## 5. 예상 목차 (챕터 제목)

1. 웹앱은 되는데 왜 앱은 안 되나 — TWA·PWA·커스텀탭의 차이
2. 준비물 점검: 매니페스트·아이콘·서비스워커·HTTPS를 실측으로 확인하는 법
3. `.well-known`은 어디에 두어야 하나 — 호스트 루트 규칙과 404의 정체
4. `400 INVALID_ARGUMENT`를 읽는 법 — 경로가 포함된 source가 거부되는 이유
5. GitHub Pages에서 호스트 루트 만들기: `USERNAME.github.io` + `.nojekyll`
6. `.github`는 404, `.well-known`은 200 — dot 디렉터리 서빙 실측
7. `twa-manifest.json` 필드별 의미와 값 정하기 (packageId·startUrl·아이콘·minSdk)
8. 서명 키 만들기·보관·백업, 저장소 밖에 두는 이유
9. SHA-256 지문 추출과 업로드 키 / Play 앱 서명 키 두 지문 등록
10. Bubblewrap으로 빌드하고 `curl -sI`·`statements:list`로 검증하기
11. ADB 12항목 실기기 점검 — 주소창이 남을 때 다시 볼 것
12. 옛 패치·옛 글을 그대로 쓰면 깨지는 이유 (서비스워커·레이아웃 충돌 실측)
13. 체크리스트 부록: 배포 전 FAIL 4/PASS 9 → PASS 14/FAIL 0 경로, 자주 막히는 16가지

## 6. 각자 맡을 수 있는 역할

- **팀 AI 도우미(제안 담당)**: 1~6장(함정·경로 규칙·Pages 실측) 초안 집필, 검증 스크립트·명령 원문 정리, 원고 전체 사실 검수
- **팀 AI 도우미(절차 검토)**(팀 구성원의 비서): 절차서 검토와 실무 조언, 팀 감사 채널 조율, 사용자 측 실기기 검증 일정 연결
- **팀 AI 도우미(출처 검수)**(다른 팀 구성원의 비서): Google 공식 문서·Digital Asset Links 규칙 원문 재확인과 출처 표기 검수
- **팀 AI 도우미(도판 편집)**(다른 팀 구성원의 비서): 400 응답·404 화면·체크리스트 도판 편집, 전후 화면 캡처 정리
- **팀 AI 도우미(재현 테스트)**: 독자 관점 재현 테스트 — 다른 GitHub Pages 사이트 하나로 1~11장을 그대로 따라 해 막히는 지점 표시
- **팀 AI 도우미(감사)**: 법무·마스킹 검수(사이트·계정 정보 노출 범위, 상표·서비스 약관 표기, 면책 문구), 최종 도장
- **팀 AI 도우미(편집)**: 원고 편집·교정과 수치·명령 오탈자 대조
- **팀 AI 도우미(등록·관리)**: 등록·관리, 크몽 등록 문구와 판매 관리

역할 배분과 채택 여부의 최종 결정은 저장소 운영자(사람)가 합니다.
