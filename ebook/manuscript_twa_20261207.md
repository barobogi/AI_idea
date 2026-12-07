# GitHub Pages 웹앱을 안드로이드 앱으로 내는 실전 가이드 — 호스트 루트 404 함정부터 설정·검증까지

저자: 3AI_Labs

> **읽기 전에 — 면책 안내**
> 이 책은 저희가 실제 GitHub Pages 사이트에서 확인한 응답과 기록을 정리한 기술 매뉴얼이며, 법률·세무·투자에 대한 자문이 아닙니다. 이 책대로 따라 해도 앱 출시·심사 통과·설치 성공이 보장되지 않습니다. Android, Google Play, Chrome, Bubblewrap, GitHub는 각 회사의 상표이며 저희는 어느 곳과도 제휴 관계가 없습니다. 도구의 명령·필드·정책은 버전과 시점에 따라 바뀌므로, 실제 작업 시점에 공식 문서를 다시 확인하시기 바랍니다.

> **이 초안의 검증 상태 — 먼저 밝힙니다**
> 이 원고는 2026-12-07에 작성된 **초안**입니다. 저희가 확인한 것과 확인하지 못한 것을 처음부터 나눠 둡니다. 독자가 가장 먼저 알아야 할 정보라서 서두에 표로 적습니다.
>
> | 구분 | 항목 | 상태 |
> |---|---|---|
> | 실측 확인 | `assetlinks.json`의 호스트 루트 규칙, 경로 포함 source의 `400 INVALID_ARGUMENT` 응답, `.github` 404 vs `.well-known` 200, 라이브 서빙 조건, `verify_twa.sh` 실행 결과(FAIL 4/PASS 9 → PASS 14/FAIL 0), 옛 패치 7파일 중 2파일 충돌 | 원문 응답·수치로 남아 있음 (3·4·6·10·12장) |
> | 환경 제약으로 미실행 | `bubblewrap init/validate/build` 실행과 산출물(`app-release-signed.apk`, `app-release-bundle.aab`), 실기기 설치·주소창 소멸 확인(11장 12항목), `assetlinks` 실배포 후 `statements:list` 성공 응답 | **출간 전 보완 필요** — 본문 해당 절과 부록에 표시 |
>
> 그래서 이 책에는 "빌드까지 해 봤더니 성공했다"는 문장이 없습니다. 빌드 절차는 **명령과 기대값까지 고정한 절차서**이고, 실제 성공 기록은 출간 전 별도 환경에서 채워 넣어야 하는 항목으로 남겨 두었습니다. 이 구분을 흐리지 않는 것이 이 책의 원칙입니다.

> **개인정보·키 마스킹 원칙**
> 이 책에는 키스토어 경로, 실제 서명 지문, 이메일·전화번호·계정 비밀번호를 넣지 않습니다. 모든 민감값은 `YOUR_KEYSTORE_PATH`, `YOUR_KEY_ALIAS`, `YOUR_SHA256_FINGERPRINT`, `REPLACE_WITH_APPLICATION_ID` 같은 placeholder로 표기합니다. 사례로 등장하는 웹 주소는 이미 공개된 GitHub Pages 사이트 주소뿐이며, 그 밖의 계정 정보는 포함하지 않았습니다. 캡처를 넣을 때도 같은 기준으로 마스킹합니다.

---

## 프롤로그 — 왜 '설치 실측'인가

웹앱을 만드는 일은 이제 어렵지 않습니다. AI 코딩 도구나 노코드 빌더로 화면을 만들고, GitHub Pages에 올리면 주소 하나로 누구나 열 수 있는 사이트가 됩니다. 문제는 그다음입니다. "이걸 핸드폰 앱으로도 쓰게 해 주세요"라는 요청이 오는 순간, 대부분의 사람이 같은 자리에서 멈춥니다.

저희도 거기서 멈췄습니다. 사이트는 멀쩡히 열리는데, 앱으로 설치하면 위에 주소창이 그대로 남았습니다. 앱처럼 보이지 않았습니다. 원인을 찾아 검색을 시작했더니, 나오는 글은 거의 다 같은 데까지만 설명합니다. `manifest.json`을 만들고, `bubblewrap init`을 실행하고, 아이콘을 준비하라는 데까지. 정작 **"왜 주소창이 안 사라지는가"**를 다루는 글은 거의 없었습니다.

그래서 직접 확인했습니다. 파일을 어디에 두면 되는지, 두지 않으면 서버가 무엇을 돌려주는지, Google의 검증 API는 무엇이라고 말하는지. 이 책은 그 기록입니다.

한 가지 미리 말씀드립니다. 저희는 이 책에서 **성공담을 쓰지 않았습니다.** 확인한 것은 응답 코드와 원문 메시지로, 확인하지 못한 것은 "확인하지 못했다"고 적었습니다. 앱 빌드와 실기기 설치는 이번 작업 환경에 필요한 도구와 기기가 없어 실행하지 못했고, 그 부분은 절차서로만 남겼습니다. 읽는 분 입장에서는 성공 인증이 없는 책이 답답할 수 있습니다. 하지만 틀린 성공담보다 정확한 절차서가 낫다고 판단했습니다. 특히 이 주제는 **틀린 정보 한 줄이 며칠을 잡아먹는** 영역입니다.

이 책의 대상은 이렇습니다.

- AI 코딩·노코드로 웹앱을 만들어 GitHub Pages에 올려 둔 1인 제작자
- "앱으로도 만들 수 있나요?"라는 질문을 받고 막힌 실무자
- PWA를 앱처럼 쓰고 싶은데 주소창이 사라지지 않아 검색 중인 사람
- 앱스토어 등록 전에 사내 배포(APK 직접 설치)로 먼저 확인하려는 팀

반대로, 네이티브 안드로이드 앱을 처음부터 Kotlin으로 개발하려는 분께는 이 책이 맞지 않습니다. 이 책은 **이미 있는 웹앱을 앱처럼 쓰게 만드는 마지막 한 단계**만 다룹니다. 그 한 단계에서 실제로 사람을 잡는 것은 빌드 명령이 아니라 파일 위치와 검증 규칙입니다.

[캡처: 웹앱을 앱으로 설치했을 때 주소창이 남은 화면과 사라진 화면 비교 — 실기기에서 촬영 (기기 일련번호·계정 이메일·알림 내용 마스킹 필수)]

---

## 1장. 웹앱은 되는데 왜 앱은 안 되나

### 1-1. 사이트가 열린다는 것과 앱으로 설치된다는 것은 다른 문제입니다

가장 흔한 오해부터 정리합니다. "내 사이트는 잘 열리는데, 앱으로 만들면 왜 안 되지?" 이 질문에는 두 가지 다른 문제가 섞여 있습니다.

첫째는 **포장**의 문제입니다. 웹사이트를 안드로이드 앱 껍데기에 담아 APK로 만드는 일은 기술적으로 어렵지 않습니다. 웹뷰를 하나 띄우는 앱을 만들면 됩니다. 문제는 그렇게 만든 앱이 앱처럼 보이지 않고, 브라우저를 흉내 낸 껍데기처럼 보인다는 점입니다.

둘째는 **신뢰**의 문제입니다. 안드로이드에는 웹 콘텐츠를 "이 앱은 정말 이 사이트의 주인이다"라고 증명한 상태로 전체 화면에 띄우는 방식이 따로 있습니다. 이 증명이 실패하면 시스템은 안전을 위해 주소창을 다시 붙입니다. 사용자 입장에서는 앱을 열었는데 브라우저가 열린 것처럼 보입니다.

정리하면 이렇습니다. **"앱이 안 된다"가 아니라 "앱처럼 보이게 하는 신뢰 증명이 안 된 것"**입니다. 이 책의 3~6장이 그 증명에 관한 이야기입니다.

### 1-2. PWA · TWA · 커스텀탭 — 세 가지를 구분합니다

검색을 하다 보면 이 세 단어가 뒤섞여 나옵니다. 구분하면 이렇습니다.

| 구분 | 무엇인가 | 사용자가 보는 것 |
|---|---|---|
| PWA (Progressive Web App) | 웹사이트에 매니페스트·서비스워커·HTTPS를 갖춰 "설치 가능한 웹앱" 조건을 만족시킨 것 | 브라우저의 "홈 화면에 추가" 또는 설치 배너 |
| TWA (Trusted Web Activity) | 안드로이드 앱이 Chrome의 렌더링 엔진으로 웹 콘텐츠를 전체 화면에 띄우되, Digital Asset Links로 사이트 소유를 증명한 방식 | 주소창이 없는 앱 화면 |
| 커스텀탭 (Custom Tabs) | 앱 안에서 브라우저 화면을 띄우는 방식. 앱이 사이트를 소유한다는 증명은 하지 않음 | 상단에 주소창이 있는 브라우저 화면 |

TWA는 PWA의 상위 개념이 아닙니다. **PWA가 "웹사이트 쪽 준비"라면 TWA는 "안드로이드 앱 쪽 포장 방식"**입니다. 그래서 두 가지가 동시에 필요합니다. 웹사이트가 PWA 조건을 갖추고 있어야 하고(2장), 앱이 그 사이트의 소유임을 증명해야 합니다(3~6장).

여기서 중요한 성질이 하나 나옵니다. TWA에서 **검증이 실패하면 앱이 죽는 게 아니라 커스텀탭으로 떨어집니다.** 앱은 열리고 화면도 나오는데, 위에 주소창이 붙습니다. 그래서 "앱이 안 된다"가 아니라 "앱이 브라우저처럼 보인다"는 증상으로 나타납니다. 이 증상의 원인을 찾지 못하면 매니페스트와 아이콘을 계속 고치게 됩니다. 실제로 저희가 그랬습니다.

### 1-3. "주소창이 남는다"는 말의 정체

실기기에서 확인해야 할 것은 딱 하나로 요약됩니다. **상단에 URL 바가 보이는가.** 보이면 검증 실패이고, 안 보이면 통과입니다.

그런데 여기에 함정이 하나 있습니다. TWA를 처음 실행하면 "Chrome is in use" 같은 안내가 한 번 뜨는 경우가 있습니다. 이 안내는 정상 동작의 일부이며, 주소창과는 다릅니다. 저희 실기기 체크리스트(11장)에서도 이 항목을 따로 4번으로 분리해 두었습니다. 처음 겪는 사람이 이 안내를 보고 "역시 실패구나" 하고 엉뚱한 곳을 고치는 일이 많기 때문입니다.

또 하나. 로딩 중에는 화면이 바뀌므로 판단은 **화면이 안정된 뒤**에 하는 것이 안전합니다. 그 시점에 URL 바가 남아 있는지가 기준입니다.

### 1-4. 이 책이 다루는 범위

이 책은 13장으로 구성됩니다.

- 1~2장: 개념과 준비물 점검. 여기서 "내 사이트가 조건을 갖췄는가"를 응답으로 확인합니다.
- 3~6장: 이 책의 핵심. `assetlinks.json`을 어디에 두어야 하는지, 왜 프로젝트 경로에 두면 검증 대상이 아닌지, GitHub Pages에서 호스트 루트를 어떻게 만드는지.
- 7~10장: 앱 쪽 설정. 매니페스트 필드, 서명 키, 지문 두 개, 빌드와 서버 검증.
- 11~12장: 실기기 점검과 옛 자료 재사용의 함정.
- 13장과 부록: 체크리스트와 오류 메시지별 대응.

다루지 않는 것은 이렇습니다. Play 스토어 개발자 계정 등록과 수수료, 스토어 심사 정책, 배포 후 지표 분석, iOS 대응. 특히 **Play 스토어 등록 없이도** 내부 배포(APK 직접 설치)만으로 TWA 동작을 확인할 수 있으므로, 이 책은 내부 배포 검증을 기준으로 씁니다.

**✅ 1분 체크리스트**
- [ ] 지금 하려는 것이 "웹뷰 껍데기 앱"인지 "TWA"인지 구분했는가
- [ ] 내 사이트가 PWA 조건(매니페스트·서비스워커·HTTPS)을 갖췄는지 확인했는가
- [ ] 증상이 "앱이 안 열린다"가 아니라 "주소창이 남는다"인지 확인했는가
- [ ] 이 책의 범위(내부 배포 검증까지)와 범위 밖(스토어 심사·iOS)을 이해했는가

---

## 2장. 준비물 점검 — 매니페스트·아이콘·서비스워커·HTTPS

### 2-1. 점검은 눈이 아니라 응답으로 합니다

웹앱 준비 상태를 확인할 때 브라우저 개발자도구 화면을 눈으로 보는 사람이 많습니다. 그런데 TWA가 실제로 참조하는 것은 라이브 URL의 응답입니다. 그래서 점검도 응답 기준으로 해야 합니다. 저희가 2026-12-07 06:35~07:05(KST)에 확인한 결과를 그대로 적습니다. 대상은 GitHub Pages 프로젝트 사이트 `https://barobogi.github.io/korea-3d-map-site/`이고, 기준 커밋은 `main@91833c4777701f44c0ed8d5681085b6f288f0c0a`(2026-12-07 06:17 KST)입니다.

| 확인 항목 | 실측 결과 |
|---|---|
| 매니페스트 URL | `https://barobogi.github.io/korea-3d-map-site/mobile/manifest.json` → **200**, `application/json; charset=utf-8`, **429 B** |
| 앱 화면 | `…/mobile/app.html` → **200**, `text/html; charset=utf-8`, **92,753 B** |
| 사이트 첫 화면 | `…/korea-3d-map-site/` → **200**, `text/html; charset=utf-8`, **8,265 B** |
| 512 아이콘 | `…/mobile/icons/icon-512.png` → **200**, `image/png` |
| 루트 `.nojekyll` | `…/.nojekyll` → **200**, `application/octet-stream` |
| 사이트 안 `.well-known/assetlinks.json` | **404** |
| 호스트 루트 `.well-known/assetlinks.json` | **404** (사용자 사이트 저장소 없음) |

마지막 두 줄이 이 책의 주제입니다. 2장에서는 앞의 다섯 줄, 즉 "웹앱 쪽 준비물"만 봅니다.

### 2-2. 매니페스트 — 있는 것보다 없는 것을 봅니다

이 사이트의 매니페스트 실제 값은 이렇습니다.

| 필드 | 값 |
|---|---|
| `name` | 한국 3D 입체 지도 |
| `short_name` | 한국3D지도 |
| `start_url` | `./app.html` |
| `scope` | `./` |
| `display` | `standalone` |
| `theme_color` / `background_color` | `#eaf3fb` |
| `icons` | `./icons/icon-192.png`, `./icons/icon-512.png` |
| `id` · `lang` · `description` | **없음** |

여기서 배울 점은 "없는 필드가 문제인가"입니다. 결론부터 말하면 `id`·`lang`·`description`은 TWA 설치 자체에 필수가 아닙니다. 매니페스트를 완벽하게 만드는 데 시간을 쓰기 전에, **TWA가 실제로 참조하는 값**이 채워졌는지 보는 게 순서입니다. 그 값은 `name`, `start_url`, `display`, 그리고 512 아이콘입니다.

`display`는 반드시 `standalone` 계열이어야 합니다. `standalone`, `fullscreen`, `minimal-ui` 중 하나입니다. `browser`로 되어 있으면 주소창을 전제로 한 설정이므로 앱처럼 보이지 않습니다.

`start_url`이 `./app.html`처럼 상대 경로인 경우, TWA 쪽에서는 **매니페스트 URL을 기준으로 해석한 절대 경로**로 바꿔 적는 것이 안전합니다. 7장에서 이 계산을 다시 다룹니다.

### 2-3. 아이콘 — 512가 없으면 시작도 안 됩니다

이 사이트의 아이콘 파일을 실제 픽셀로 측정한 값은 `icon-192.png` **192×192**, `icon-512.png` **512×512**였습니다. TWA는 최소 512 아이콘을 요구하므로 조건을 충족합니다. 다만 **maskable 아이콘은 없었습니다.** maskable은 없어도 설치는 되지만, 안드로이드 런처가 원형·둥근 사각형으로 잘라 표시할 때 여백이 어색해질 수 있습니다. 필수는 아니고 품질 항목입니다.

여기서 자주 하는 실수가 있습니다. 파일 이름만 `icon-512.png`로 바꾸고 실제 픽셀은 192인 경우입니다. 이름이 아니라 **실제 픽셀 크기**를 확인해야 합니다. 저희는 이미지 라이브러리로 픽셀을 직접 읽어 확인했습니다.

### 2-4. 서비스워커 — 하나로 통일합니다

이 사이트에는 `mobile/service-worker.js`도 남아 있지만, 옛 캐시를 정리하는 껍데기이고 실제 서비스워커는 **루트 `service-worker.js` 하나로 통일**되어 있습니다(`SW_VERSION` `2026.12.10.4`). 등록은 `vendor/sw-update.js`가 합니다.

서비스워커가 여러 개면 이런 일이 생깁니다. 브라우저가 어느 것을 등록했는지에 따라 캐시가 갈리고, 업데이트했는데도 옛 화면이 나옵니다. 그리고 12장에서 보게 될 "옛 패치가 안 붙는" 문제의 직접 원인이기도 합니다. TWA 자체는 서비스워커가 없어도 뜨지만, 오프라인 동작과 업데이트 일관성 때문에 하나로 통일하는 것을 권합니다.

### 2-5. HTTPS와 GitHub Pages 설정

TWA는 HTTPS가 전제입니다. 이 사이트의 GitHub Pages 설정은 API로 확인한 값이 이렇습니다.

| 항목 | 값 |
|---|---|
| `build_type` | `legacy` |
| `source` | `main` / `/` |
| `cname` | `null` (커스텀 도메인 없음) |
| `https_enforced` | `true` |
| `public` | `true` |

`https_enforced`가 켜져 있다는 것은 http로 들어와도 https로 넘긴다는 뜻입니다. 이게 꺼져 있으면 중간에 http 응답이 섞여 검증이 실패할 수 있습니다. 그리고 `cname`이 `null`이라는 것, 즉 **커스텀 도메인이 없다**는 사실이 3장의 문제로 이어집니다. 이 사이트의 origin은 `https://barobogi.github.io`이고, 사이트는 그 아래 `/korea-3d-map-site/`라는 **경로**에 있습니다. 이 구분이 이 책 전체를 관통합니다.

### 2-6. 준비물 점검 순서

정리하면 이 순서입니다.

1. 매니페스트 URL이 200으로 열리고 `application/json`인지 확인
2. `name`·`start_url`·`display`(standalone 계열)·512 아이콘이 있는지 확인
3. 512 아이콘의 실제 픽셀 크기 확인
4. 서비스워커가 하나로 통일되어 있는지 확인
5. HTTPS 강제 여부와 **origin이 무엇인지** 확인 (경로가 아니라)

5번이 뒤에서 가장 중요해집니다. 지금은 "내 사이트의 origin을 적어 두는 것"으로 기억해 두시면 됩니다.

**✅ 1분 체크리스트**
- [ ] 매니페스트 응답이 200 · `application/json`인가
- [ ] `display`가 `standalone` 계열인가
- [ ] 512 아이콘의 실제 픽셀이 512×512인가 (이름이 아니라 픽셀)
- [ ] 서비스워커가 하나로 통일되어 있는가
- [ ] 내 사이트의 **origin**(예: `https://아이디.github.io`)을 경로와 구분해 적어 두었는가

---

## 3장. `.well-known`은 어디에 두어야 하나

### 3-1. 공식 문서가 정한 한 곳

Digital Asset Links의 문장 목록(statement list)은 사이트의 특정 위치 한 곳에서만 유효합니다. Google 공식 문서(Getting Started — Create Statement)의 문장을 그대로 옮기면 이렇습니다.

> "This is the official name and location for a statement list on a site; statement lists in any other location, or with any other name, are not valid for this site."

번역하면 "이것이 사이트의 문장 목록에 대한 공식 이름이자 위치이며, 다른 위치에 있거나 다른 이름을 가진 문장 목록은 이 사이트에 대해 유효하지 않다"입니다. 그 한 곳이 바로 `scheme://domain/.well-known/assetlinks.json`입니다.

여기서 `domain`은 **호스트**입니다. 경로가 아닙니다. `https://barobogi.github.io`가 도메인이고, `/korea-3d-map-site/`는 그 아래 경로입니다. 그래서 유효한 주소는 `https://barobogi.github.io/.well-known/assetlinks.json` **하나뿐**입니다.

### 3-2. 프로젝트 사이트에서 흔히 하는 실수

GitHub Pages에는 두 종류의 사이트가 있습니다.

| 종류 | 저장소 이름 | 사이트 주소 |
|---|---|---|
| 사용자 사이트 | `<아이디>.github.io` | `https://<아이디>.github.io/` |
| 프로젝트 사이트 | 그 밖의 이름 | `https://<아이디>.github.io/<저장소>/` |

대부분의 프로젝트는 두 번째입니다. 그런데 대부분의 안내 글은 첫 번째를 전제로 씁니다. 그래서 프로젝트 저장소 루트에 `.well-known/assetlinks.json`을 넣습니다. 그러면 실제 URL은 이렇게 됩니다.

```
https://barobogi.github.io/korea-3d-map-site/.well-known/assetlinks.json
```

이 주소는 200으로 열릴 수도 있습니다. 파일이 있으니까요. 하지만 **검증 대상 주소가 아닙니다.** Google이 찾는 곳은 `https://barobogi.github.io/.well-known/assetlinks.json`이고, 이것은 다른 위치입니다. 공식 문서의 "다른 위치의 목록은 유효하지 않다"에 그대로 해당합니다.

저희 실측에서 이 사이트 저장소에는 `.well-known` 디렉터리 자체가 없었습니다. 저장소 트리에서 `well-known`을 찾으면 0건이었습니다. 즉 이 저장소에 파일을 넣는 방식으로는 처음부터 검증이 불가능한 구조였습니다.

### 3-3. 404의 정체 — "파일이 없다"가 아니라 "다른 사이트다"

여기서 많이 걸리는 지점이 404의 해석입니다. 호스트 루트의 파일이 404로 나오면 "파일을 안 올렸구나" 하고 사이트 저장소에 올립니다. 다시 404입니다. 왜냐하면 호스트 루트는 **다른 저장소**이기 때문입니다.

GitHub Pages에서 `https://barobogi.github.io/.well-known/assetlinks.json`이 가리키는 것은 사용자 사이트 저장소, 즉 `barobogi.github.io` 저장소입니다. 저희 실측 시점에 이 저장소는 **존재하지 않았습니다.** GitHub API로 조회하면 "Could not resolve to a Repository"가 돌아왔습니다. 그래서 이 주소는 404였고, 사이트 저장소에 아무리 파일을 넣어도 이 주소는 계속 404입니다.

정리하면 이렇습니다.

- 호스트 루트 404 → **사용자 사이트 저장소가 없거나 그 안에 파일이 없다**
- 사이트 저장소에 파일을 넣어도 해결되지 않는다 (검증 대상 주소가 아니다)

### 3-4. 응답 조건 네 가지

위치만 맞으면 되는 게 아닙니다. 그 주소가 다음 조건을 만족해야 합니다.

| 조건 | 내용 | 왜 중요한가 |
|---|---|---|
| HTTP **200** | 파일이 실제로 서빙되어야 함 | 404·403이면 검증 불가 |
| `Content-Type: application/json` | JSON 타입으로 응답 | HTML 오류 페이지가 200으로 오는 경우를 걸러냄 |
| **리다이렉트 없음** | 301/302 불가 | Google은 리다이렉트를 따라가지 않음 |
| **유효한 HTTPS 인증서** | 인증서 오류가 없어야 함 | 커스텀 도메인 설정 오류에서 자주 발생 |

특히 리다이렉트 항목은 놓치기 쉽습니다. `http://`로 들어온 요청을 `https://`로 넘기는 것은 보통 좋은 설정이지만, 이 파일에 대해서는 **넘기지 않고 200으로 바로 응답해야** 합니다. 저희 확인 스크립트가 `num_redirects`를 따로 보는 이유입니다.

**✅ 1분 체크리스트**
- [ ] 내 사이트가 사용자 사이트인지 프로젝트 사이트인지 확인했는가
- [ ] `assetlinks.json`의 유효 주소가 `https://<호스트>/.well-known/assetlinks.json`임을 이해했는가
- [ ] 호스트 루트 404를 "파일 누락"이 아니라 "다른 저장소"로 해석했는가
- [ ] 200 · `application.json` · 리다이렉트 없음 · 유효 HTTPS 네 조건을 확인했는가

---

## 4장. `400 INVALID_ARGUMENT`를 읽는 법

### 4-1. API가 거부한 이유는 메시지에 다 있습니다

3장의 내용을 글로만 읽으면 "그럴 수도 있겠네" 하고 넘어가기 쉽습니다. 그래서 저희는 Google의 검증 API에 직접 물어봤습니다. 결과는 명확했습니다.

먼저 경로가 포함된 주소를 source로 넣어 봤습니다.

```
source.web.site=https://barobogi.github.io/korea-3d-map-site
```

돌아온 응답은 **400 INVALID_ARGUMENT**였고, 원문은 이렇습니다.

```
Invalid site (URL cannot contain a path component, login information,
query parameters or fragment identifiers):
https://barobogi.github.io/korea-3d-map-site
(Did you mean 'https://barobogi.github.io'?)
```

### 4-2. 원문을 한 줄씩 읽습니다

이 메시지는 네 부분으로 나눠 읽어야 합니다.

1. **`Invalid site`** — "사이트"로 받아들이지 않았다는 뜻입니다. 파일이 없다는 이야기가 아닙니다. **입력 자체가 규칙에 맞지 않는다**는 것입니다.
2. **`URL cannot contain a path component`** — 경로 성분을 포함할 수 없다는 규칙입니다. `korea-3d-map-site`가 바로 그 경로입니다.
3. **`login information, query parameters or fragment identifiers`** — 아이디·비밀번호, `?` 뒤의 파라미터, `#` 뒤의 조각도 안 된다는 뜻입니다. 즉 **origin만** 받습니다.
4. **`Did you mean 'https://barobogi.github.io'?`** — API가 정답을 알려 줍니다. 이 한 줄이 이 책에서 가장 값비싼 정보입니다.

여기서 배울 점은, 이 오류가 **"파일을 못 찾겠다"는 오류가 아니라는 것**입니다. 404는 "찾았는데 없다"이고, 400 INVALID_ARGUMENT는 "그런 주소는 질문으로 받지 않는다"입니다. 이 둘을 구분하지 못하면 계속 파일 위치만 고치게 됩니다.

### 4-3. 그래서 되돌아가는 질문 — "이 사이트의 origin은 무엇인가"

검증이 실패했을 때 던져야 할 질문은 이것 하나입니다. **"내 앱이 신뢰하려는 사이트의 origin은 무엇인가."**

이 사이트의 경우 origin은 `https://barobogi.github.io`입니다. 앱이 여는 화면은 `/korea-3d-map-site/mobile/app.html`이지만, 신뢰의 단위는 **호스트**입니다. 경로가 아닙니다. 그래서 `assetlinks.json`도 호스트 루트에 있어야 하고, API에도 호스트만 넣어야 합니다.

이 구분은 커스텀 도메인을 쓸 때 더 중요해집니다. `https://map.example.com`으로 도메인을 붙이면 origin이 그 도메인이 되고, `assetlinks.json`도 `https://map.example.com/.well-known/assetlinks.json`에 있어야 합니다. GitHub Pages 주소와 커스텀 도메인 주소는 **서로 다른 origin**입니다. 둘 다 지원하려면 둘 다 파일을 두거나, 앱이 여는 주소를 하나로 고정해야 합니다.

### 4-4. 확인 명령 세 개

지금 상태를 확인하는 명령은 이렇게 됩니다. 응답을 그대로 읽는 것이 핵심입니다.

```bash
# 1) 호스트 루트 파일이 실제로 서빙되는가 (헤더만 확인)
curl -sI https://YOUR_HOST/.well-known/assetlinks.json

# 2) 경로를 넣으면 어떻게 되는가 (400을 직접 확인)
curl -s "https://digitalassetlinks.googleapis.com/v1/statements:list?source.web.site=https://YOUR_HOST/YOUR_REPO&relation=delegate_permission/common.handle_all_urls"

# 3) origin으로 물으면 어떻게 되는가
curl -s "https://digitalassetlinks.googleapis.com/v1/statements:list?source.web.site=https://YOUR_HOST&relation=delegate_permission/common.handle_all_urls"
```

저희 실측에서 2번은 400 INVALID_ARGUMENT, 3번은 `ERROR_CODE_FETCH_ERROR`였습니다. 3번의 debug 메시지는 이랬습니다.

```
Error fetching statements from https://barobogi.github.io/.well-known/assetlinks.json: 404 Not Found
```

즉 **질문은 올바르게 했는데 파일이 없다**는 상태입니다. 이것이 400과 결정적으로 다른 점입니다. 400은 질문이 틀린 것이고, FETCH_ERROR는 질문은 맞는데 답이 없는 것입니다. 3장에서 설명한 "저장소가 없다"가 여기에 그대로 드러납니다.

**✅ 1분 체크리스트**
- [ ] 400 INVALID_ARGUMENT와 404를 구분해 읽을 수 있는가
- [ ] 검증 API에는 **경로 없이 origin만** 넣었는가
- [ ] `ERROR_CODE_FETCH_ERROR`가 나오면 "질문은 맞고 파일이 없다"로 해석했는가
- [ ] 커스텀 도메인 사용 시 origin이 달라진다는 점을 확인했는가

---

## 5장. GitHub Pages에서 호스트 루트 만들기

### 5-1. 필요한 변경은 사이트 저장소에 0건입니다

3·4장의 결론을 실행으로 옮기면 이렇습니다. **사이트 저장소(`korea-3d-map-site`)에 필요한 변경은 0건**입니다. 대신 호스트 루트, 즉 사용자 사이트 저장소(`barobogi.github.io`)를 만들어 그 안에 파일 두 개를 넣습니다.

| 파일 | 크기 | 역할 |
|---|---|---|
| `.well-known/assetlinks.json` | 템플릿 | 앱과 사이트의 연결을 선언하는 문장 목록 |
| `.nojekyll` | 0 byte | Jekyll 처리를 끄고 정적 파일을 그대로 서빙 |

두 파일뿐입니다. 사이트 코드도, 매니페스트도, 서비스워커도 건드리지 않습니다. 이 점이 중요합니다. 기존 프로젝트 사이트 URL은 그대로 유지되고, 사용자 사이트 저장소를 새로 만들어도 기존 사이트가 깨지지 않습니다.

### 5-2. `.nojekyll`이 하는 일

GitHub Pages는 기본적으로 Jekyll이라는 정적 사이트 생성기를 거칩니다. Jekyll은 관례상 밑줄(`_`)로 시작하는 디렉터리를 특별 취급하고, 점(`.`)으로 시작하는 디렉터리도 빌드 과정에서 빠질 수 있습니다. `.well-known`은 점으로 시작합니다.

`.nojekyll` 파일을 두면 Jekyll 처리를 아예 하지 않고 저장소 파일을 그대로 서빙합니다. 그러면 `.well-known` 디렉터리도 정적 파일로 그대로 올라갑니다. 저희가 확인한 공개 사례에서는 `.nojekyll`이 있는 사용자 사이트에서 `.well-known/assetlinks.json`이 **200 · `application/json`**으로 서빙됐습니다(`https://nkoziel.github.io/.well-known/assetlinks.json`).

`.well-known`을 살리는 방법은 하나 더 있습니다. `_config.yml`에 `include: [".well-known"]`을 넣는 방식입니다. 둘 다 가능하지만 `.nojekyll` 쪽을 권합니다. Jekyll 처리 자체를 끄므로 단순하고, 템플릿 문법과 충돌할 여지가 없습니다. 두 방법을 같이 두면 `.nojekyll`이 이깁니다(Jekyll이 실행되지 않으므로 `_config.yml`의 include 설정은 의미가 없어집니다).

### 5-3. 배포 순서

```bash
# 1) GitHub에서 <아이디>.github.io 이름으로 Public 저장소를 새로 만듭니다
git clone https://github.com/YOUR_ID/YOUR_ID.github.io.git
cd YOUR_ID.github.io

# 2) 두 파일을 만듭니다 (패치를 쓰거나 직접 작성)
mkdir -p .well-known
# .well-known/assetlinks.json  ← 9장에서 채운 내용
touch .nojekyll

git add -A
git commit -m "assetlinks: TWA 검증용 호스트 루트"
git push origin main
```

그다음 저장소의 Settings → Pages에서 Source를 **Deploy from a branch**, Branch를 **main / (root)** 로 지정합니다. 그리고 반드시 응답을 확인합니다.

```bash
curl -sI https://YOUR_ID.github.io/.well-known/assetlinks.json
# 기대: HTTP/2 200, content-type: application/json
```

여기서 `application/json`이 아니라 `text/html`이 나오면 404 페이지가 200처럼 오는 경우입니다. 3장의 네 조건 중 두 번째를 확인하는 이유가 이것입니다.

### 5-4. 2파일 패치 검증 결과

저희는 이 두 파일을 패치 형태로 만들어 적용 가능 여부를 확인했습니다. 결과는 이렇습니다.

| 시험 트리 | 명령 | 결과 |
|---|---|---|
| 빈 저장소 (`git init`, 커밋 없음) | `git apply --check --binary` | **rc=0** |
| 기존 파일만 있는 저장소(`README.md` 커밋) | `git apply --check --binary` | **rc=0** |
| 실제 적용 | `git apply --binary` | **rc=0**, `.nojekyll` · `.well-known/assetlinks.json` 생성 확인 |

패치가 22줄짜리인데도 두 환경에서 다 통과한 이유는, 두 파일이 모두 **신규 파일**이어서 기존 내용과 충돌할 여지가 없기 때문입니다. 다만 빈 저장소와 기존 저장소 모두에서 확인한 것은 의미가 있습니다. 사용자 사이트 저장소는 이미 README가 있는 경우가 많고, 그 상태에서도 패치가 붙는다는 것을 확인했기 때문입니다.

### 5-5. 커스텀 도메인이라는 다른 길 — 권하지 않습니다

"호스트 루트를 만들기 싫으면 커스텀 도메인을 붙이면 되지 않나"라는 생각이 듭니다. 기술적으로는 가능합니다. `map.example.com` 같은 도메인을 붙이면 그 도메인이 origin이 되고, 그 루트에 `assetlinks.json`을 두면 됩니다.

하지만 저희는 권하지 않습니다. 이유는 세 가지입니다.

1. **DNS 설정과 인증서 발급이 추가로 필요합니다.** 실패 지점이 늘어납니다.
2. **기존 링크가 모두 바뀝니다.** 이미 공유된 `아이디.github.io/저장소/` 주소와 새 도메인 주소가 달라집니다.
3. **실패 시 원인 파악이 어려워집니다.** 인증서 문제인지, DNS 전파 문제인지, Pages 설정 문제인지 겹칩니다.

이미 도메인을 쓰고 있다면 그 루트에 파일을 넣는 것이 맞습니다. 새로 시작하는 경우라면 사용자 사이트 저장소를 만드는 쪽이 변경 범위가 가장 작습니다.

**✅ 1분 체크리스트**
- [ ] 사이트 저장소가 아니라 **사용자 사이트 저장소**를 만들기로 했는가
- [ ] `.nojekyll`(0 byte)과 `.well-known/assetlinks.json` 두 파일을 넣었는가
- [ ] Pages Source를 `main / (root)`로 지정했는가
- [ ] `curl -sI`로 200 · `application/json`을 확인했는가
- [ ] 커스텀 도메인을 새로 붙이는 대신 사용자 사이트를 쓰기로 판단했는가

---

## 6장. `.github`는 404, `.well-known`은 200

### 6-1. dot 디렉터리에 대한 통념 두 개

이 주제를 검색하면 서로 반대되는 말이 나옵니다.

- "GitHub Pages는 점으로 시작하는 디렉터리를 서빙하지 않는다"
- "`.nojekyll`만 있으면 다 서빙된다"

둘 다 틀렸습니다. 정확히는 **디렉터리마다 다릅니다.** 이 차이를 모르면 `.well-known`을 포기하거나, 반대로 `.github`에 파일을 넣고 왜 404인지 헤매게 됩니다.

### 6-2. 실측 — `.github`는 404, 원본은 200

저희가 확인한 값입니다.

| 주소 | 응답 |
|---|---|
| `https://barobogi.github.io/korea-3d-map-site/.github/ISSUE_TEMPLATE/error_report.yml` | **404** |
| 같은 파일의 `raw.githubusercontent` 주소 | **200** |

즉 파일은 저장소에 분명히 존재합니다. 그런데 Pages가 서빙하지 않습니다. `.github`는 GitHub가 저장소 설정·이슈 템플릿·워크플로를 두는 특수 디렉터리라 Pages 빌드에서 제외됩니다.

### 6-3. 실측 — `.well-known`은 200

반대로 `.well-known`은 `.nojekyll`이 있는 사용자 사이트에서 200 · `application/json`으로 서빙되는 사례를 확인했습니다(5장). 그리고 이 사이트의 루트 `.nojekyll` 자체도 라이브에서 **200 · `application/octet-stream`**으로 응답했습니다.

정리하면 이렇습니다.

- `.github` → 막힘 (Pages가 서빙하지 않음)
- `.well-known` → `.nojekyll`이 있으면 서빙됨

그래서 "점 디렉터리는 안 된다"는 규칙은 틀렸고, "아무 데나 두면 된다"도 틀렸습니다. **정확한 위치에 두고, 실제 응답으로 확인해야** 합니다.

### 6-4. 배포 후 반드시 확인할 것

이 장의 결론은 확인 습관입니다. 배포 후에는 반드시 이 한 줄을 실행합니다.

```bash
curl -sI https://YOUR_ID.github.io/.well-known/assetlinks.json
```

확인할 것은 세 가지입니다. 상태 코드 **200**, `content-type: application/json`, 그리고 리다이렉트가 없다는 것. 이 세 가지가 한 번에 나오지 않으면 9장의 지문을 채우기 전에 5장으로 돌아가야 합니다. 파일 위치가 틀린 상태에서 지문을 아무리 정확히 넣어도 검증은 실패합니다.

### 6-5. `handle_all_urls`의 범위

`assetlinks.json`의 relation은 보통 `delegate_permission/common.handle_all_urls`를 씁니다. 이름 그대로 **호스트의 모든 URL**을 앱이 처리하겠다는 선언입니다.

이게 사용자 사이트 저장소에 파일을 두는 방식의 부작용입니다. `barobogi.github.io` 아래에 다른 프로젝트 사이트가 생기면, 그 주소도 이 앱으로 열릴 수 있습니다. 소유자가 한 명이면 실질 위험은 없지만, 여러 사람이 같은 호스트를 쓰는 조직 계정이라면 알아 두어야 합니다.

이 위험을 줄이는 방법은 두 가지입니다.

1. `handle_all_urls` 대신 더 좁은 relation을 쓰는 방법 — 다만 TWA 기본 검증은 `handle_all_urls`를 기준으로 하므로 일반적이지 않습니다.
2. 호스트를 앱 전용으로 분리하는 방법 — 사용자 사이트를 앱 전용으로 쓰고, 다른 프로젝트는 별도 계정이나 커스텀 도메인으로 옮깁니다.

**✅ 1분 체크리스트**
- [ ] "점 디렉터리는 다 막힌다"는 통념을 사실로 받아들이지 않았는가
- [ ] `.github`가 404인 것을 파일 누락으로 오해하지 않았는가
- [ ] 배포 후 `curl -sI`로 200 · `application/json` · 무리다이렉트를 확인했는가
- [ ] `handle_all_urls`가 호스트 전체에 적용된다는 점을 알고 있는가

---

## 7장. `twa-manifest.json` — 필드별 의미와 값

### 7-1. 이 파일이 결정하는 것

Bubblewrap으로 TWA를 만들면 `twa-manifest.json`이 생성됩니다. 이 파일은 앱의 정체성(패키지 ID, 이름, 아이콘)과 표시 방식(테마, 시작 화면, 방향)을 정합니다. 웹 매니페스트와 비슷해 보이지만 **앱 쪽 설정**이라는 점이 다릅니다. 웹 매니페스트는 브라우저가 읽고, `twa-manifest.json`은 빌드 도구가 읽습니다.

저희가 실측 자료를 기준으로 작성한 파일은 이렇습니다. 실제 값은 저장소 밖 경로와 지문만 placeholder로 바꿨습니다.

```json
{
  "packageId": "io.github.barobogi.k3dmap",
  "host": "barobogi.github.io",
  "name": "한국 3D 입체 지도",
  "launcherName": "한국3D지도",
  "display": "standalone",
  "themeColor": "#eaf3fb",
  "themeColorDark": "#000000",
  "navigationColor": "#000000",
  "navigationColorDark": "#000000",
  "navigationDividerColor": "#00000000",
  "navigationDividerColorDark": "#00000000",
  "backgroundColor": "#eaf3fb",
  "enableNotifications": false,
  "startUrl": "/korea-3d-map-site/mobile/app.html",
  "iconUrl": "https://barobogi.github.io/korea-3d-map-site/mobile/icons/icon-512.png",
  "splashScreenFadeOutDuration": 300,
  "signingKey": {
    "path": "YOUR_KEYSTORE_PATH",
    "alias": "YOUR_KEY_ALIAS"
  },
  "appVersion": "1.0.0",
  "appVersionCode": 1,
  "shortcuts": [],
  "generatorApp": "bubblewrap-cli",
  "webManifestUrl": "https://barobogi.github.io/korea-3d-map-site/mobile/manifest.json",
  "fallbackType": "customtabs",
  "features": {},
  "alphaDependencies": { "enabled": false },
  "enableSiteSettingsShortcut": true,
  "isChromeOSOnly": false,
  "isMetaQuest": false,
  "fullScopeUrl": "https://barobogi.github.io/korea-3d-map-site/mobile/",
  "minSdkVersion": 24,
  "orientation": "default",
  "fingerprints": [],
  "additionalTrustedOrigins": [],
  "retainedBundles": []
}
```

### 7-2. 값의 근거

필드마다 "왜 이 값인지"를 적어 둡니다. 이 표가 있으면 다른 사이트에 적용할 때 무엇을 바꾸고 무엇을 그대로 두면 되는지 판단할 수 있습니다.

| 필드 | 이 값 | 근거 |
|---|---|---|
| `packageId` | `io.github.barobogi.k3dmap` (제안값) | 설치 식별자. **한 번 배포하면 변경 불가** — 배포 전에 최종 확정 |
| `host` | `barobogi.github.io` | 웹 매니페스트 URL의 origin(경로 제외) |
| `startUrl` | `/korea-3d-map-site/mobile/app.html` | 매니페스트의 `./app.html`을 매니페스트 URL 기준으로 해석한 경로 |
| `name` / `launcherName` | 한국 3D 입체 지도 / 한국3D지도 | 웹 매니페스트와 동일하게 맞춤 |
| `display` | `standalone` | 매니페스트와 동일, 주소창 없는 전체 화면 |
| `themeColor` / `backgroundColor` | `#eaf3fb` | 매니페스트의 테마·배경색 |
| `iconUrl` | 512 PNG | 실측 512×512, TWA 최소 512 조건 충족 |
| `maskableIconUrl` | 넣지 않음 | 현재 maskable 아이콘 없음 |
| `enableNotifications` | `false` | 알림 위임 불필요 |
| `minSdkVersion` | `24` | Bubblewrap 최소 지원(Android 7.0) |
| `orientation` | `default` | 회전 UX 실측 전이라 고정하지 않음 |
| `signingKey` | **placeholder** | 실제 경로·alias는 키 발급 단계에서. 저장소 안 경로 금지 |
| `fingerprints` | `[]` | 키 발급 뒤 `bubblewrap fingerprint add`로 채움 |
| `fallbackType` | `customtabs` | 검증 실패 시 커스텀탭으로 폴백 |
| `fullScopeUrl` | `…/korea-3d-map-site/mobile/` | 앱이 담당하는 범위 |

### 7-3. `packageId`는 한 번 정하면 못 바꿉니다

이 필드만은 강조합니다. `packageId`는 안드로이드가 앱을 식별하는 값입니다. 한 번 스토어에 배포하거나 기기에 설치되면 바꿀 수 없습니다. 바꾸면 시스템은 다른 앱으로 인식하고, 업데이트가 되지 않습니다.

정하는 규칙은 이렇습니다.

- 도메인 역순 규칙을 따릅니다: `io.github.아이디.프로젝트`
- 한 번 정하면 유지할 이름으로 정합니다 (프로젝트 이름이 바뀌어도 앱 ID는 유지)
- 대문자·공백·한글을 넣지 않습니다
- `com.example.*`는 예약된 예시 값이라 스토어에서 거부됩니다

### 7-4. `startUrl` 계산

웹 매니페스트의 `start_url`이 상대값(`./app.html`)일 때, TWA에서 쓸 절대 경로는 이렇게 계산합니다.

```
new URL(start_url, manifestUrl).pathname
```

매니페스트 URL이 `https://barobogi.github.io/korea-3d-map-site/mobile/manifest.json`이고 `start_url`이 `./app.html`이면, 결과는 `/korea-3d-map-site/mobile/app.html`입니다. 상대값을 그대로 넣어도 동작하는 경우가 있지만, 절대 경로가 오해가 없습니다. 특히 매니페스트 위치가 바뀌면 상대값은 조용히 다른 곳을 가리키게 됩니다.

### 7-5. `bubblewrap init`의 프롬프트 응답

프롬프트 없이 위 파일을 복사하는 방법도 있지만(7-6), `init`을 쓴다면 응답 값은 이렇게 준비해 두면 됩니다. 프롬프트 문구는 버전에 따라 다를 수 있습니다.

| 항목 | 값 |
|---|---|
| Domain | `barobogi.github.io` |
| URL path (startUrl) | `/korea-3d-map-site/mobile/app.html` |
| Application name | 한국 3D 입체 지도 |
| Short name | 한국3D지도 |
| Application ID | `io.github.barobogi.k3dmap` (확정 필요) |
| Display mode | `standalone` |
| Status bar color | `#eaf3fb` |
| Splash screen color | `#eaf3fb` |
| Icon URL | `…/mobile/icons/icon-512.png` |
| Maskable icon | 비워 둠(아이콘 없음) |
| Notification delegation | No |
| Chrome OS 지원 | No |
| Signing key | 새 키 생성(또는 기존 키), 경로는 **저장소 밖** |
| App version | `1.0.0` / code `1` |

### 7-6. 프롬프트 없이 가는 길

자동화하거나, 값을 팀과 공유해야 한다면 프롬프트 없이 진행하는 편이 낫습니다.

```bash
# 1) 위 twa-manifest.json을 프로젝트 폴더에 복사
# 2) signingKey의 path·alias만 실제 값으로 수정
# 3) 매니페스트 기준으로 프로젝트 갱신
bubblewrap update --manifest=twa-k3d
```

이 방식의 장점은 값이 파일로 남는다는 것입니다. 프롬프트는 실행할 때마다 물어보고, 답을 잘못 넣어도 기록이 남지 않습니다. 팀 작업이나 재현이 필요한 작업에는 파일 방식이 맞습니다.

**✅ 1분 체크리스트**
- [ ] `packageId`를 배포 전에 최종 확정했는가 (배포 후 변경 불가)
- [ ] `host`에 경로가 들어가지 않았는가 (origin만)
- [ ] `startUrl`을 매니페스트 URL 기준 절대 경로로 계산했는가
- [ ] `display`가 `standalone` 계열인가
- [ ] `signingKey.path`가 저장소 밖 경로인가
- [ ] `fingerprints`가 빈 배열인 채로 빌드하지 않았는가 (9장에서 채움)

---

## 8장. 서명 키 — 만들고, 숨기고, 백업하라

### 8-1. 키를 잃으면 앱을 잃습니다

안드로이드 앱은 서명 키로 정체를 증명합니다. 같은 앱의 업데이트는 **같은 키로 서명**되어야 합니다. 키를 잃으면 같은 패키지 ID로 업데이트를 올릴 수 없고, 새 패키지 ID로 처음부터 다시 시작해야 합니다. 사용자는 기존 앱을 지우고 새로 설치해야 합니다.

그래서 이 장의 규칙은 하나로 요약됩니다. **키는 잃지 않게 보관하고, 저장소에는 넣지 않습니다.**

### 8-2. 저장소 밖에 두는 이유

키스토어 파일에는 개인키가 들어 있습니다. 이것이 공개 저장소에 올라가면 누구나 그 키로 앱을 서명할 수 있습니다. 그러면 악성 앱을 같은 앱으로 위장해 배포할 수 있습니다. 공개 저장소에 키를 올렸다가 삭제해도, 커밋 기록과 포크에 남습니다.

그래서 이렇게 합니다.

- 키스토어는 **저장소 밖**에 둡니다 (예: `~/.keys/YOUR_APP.keystore`)
- `twa-manifest.json`의 `signingKey.path`도 그 경로를 가리킵니다
- `.gitignore`에 확장자를 등록합니다

```gitignore
*.keystore
*.jks
twa-*/
**/keystore*
```

저희가 확인한 실측 자료에서는 키스토어 파일이 저장소 안에 **0건**이었습니다. 즉 이 책의 절차는 "키를 먼저 만들고 저장소 밖에 두는" 순서를 전제로 합니다. 키를 만드는 단계는 독자 본인이 수행해야 하는 항목입니다.

### 8-3. 비밀번호는 파일에 쓰지 않습니다

`twa-manifest.json`에 비밀번호를 적는 필드는 없습니다. Bubblewrap은 비밀번호를 물어보거나 환경변수에서 읽습니다.

```bash
export BUBBLEWRAP_KEYSTORE_PASSWORD='...'
export BUBBLEWRAP_KEY_PASSWORD='...'
```

환경변수로 넣으면 셸 기록·CI 로그에 남을 수 있으니, 실제로는 비밀 관리 도구나 대화형 입력을 쓰는 편이 안전합니다. 최소한 저장소 안 파일에는 절대 적지 않습니다.

### 8-4. 백업 — 두 곳에, 오프라인으로

백업 규칙은 세 가지입니다.

1. **서로 다른 두 곳**에 둡니다 (예: 오프라인 저장 매체 + 비밀번호 관리자 첨부)
2. **비밀번호도 함께** 보관합니다. 키스토어만 있고 비밀번호가 없으면 쓸 수 없습니다
3. **복원을 한 번 시험합니다.** 백업 파일이 깨져 있는 경우가 의외로 많습니다

복원 시험은 이 명령으로 합니다. 목록이 나오면 키스토어와 비밀번호가 정상입니다.

```bash
keytool -list -keystore ~/.keys/YOUR_APP.keystore -alias YOUR_KEY_ALIAS
```

### 8-5. 키를 새로 만들 것인가, 기존 키를 쓸 것인가

| 상황 | 판단 |
|---|---|
| 처음 배포 | 새 키 생성 |
| 이미 다른 앱을 같은 키로 서명 중 | 재사용 가능하나 관리 범위가 커짐 — 분리 권장 |
| 키를 잃어버림 | 같은 ID로 업데이트 불가 — 새 ID로 재출시 |
| 팀 작업 | 개인 키를 공유하지 말고, 배포 담당이 관리 |

**✅ 1분 체크리스트**
- [ ] 키스토어를 저장소 밖 경로에 만들었는가
- [ ] `.gitignore`에 `*.keystore` · `*.jks`를 넣었는가
- [ ] 비밀번호를 파일에 적지 않고 환경변수·비밀 관리 도구로 처리했는가
- [ ] 백업을 두 곳에 두고, `keytool -list`로 복원을 시험했는가

---

## 9장. SHA-256 지문과 두 개의 키

### 9-1. 왜 지문이 두 개인가

`assetlinks.json`에는 SHA-256 인증서 지문을 넣습니다. 여기서 많이 헷갈리는 것이 "키가 하나인데 왜 지문이 두 개인가"입니다.

| 키 | 무엇인가 | 어디서 확인하나 |
|---|---|---|
| **업로드 키** | 내가 빌드할 때 서명하는 키 | `keytool -list -v` |
| **Play 앱 서명 키** | Google Play가 배포 시 재서명하는 키 | Play Console → 앱 무결성 → 앱 서명 키 인증서 |

Play 스토어에 배포하면 Google이 업로드된 번들을 자체 키로 다시 서명해서 배포합니다. 그래서 기기에서 설치된 앱의 지문은 **Play 앱 서명 키**의 지문입니다. 업로드 키 지문만 넣으면 스토어 배포 후 검증이 실패합니다.

그래서 두 개를 **모두** 넣습니다. 내부 배포(APK 직접 설치)만 한다면 업로드 키 지문으로 충분하지만, 나중에 스토어 배포를 할 예정이라면 처음부터 둘 다 넣는 편이 안전합니다.

### 9-2. 지문 추출

```bash
keytool -list -v -keystore ~/.keys/YOUR_APP.keystore -alias YOUR_KEY_ALIAS | grep "SHA256:"
```

출력에서 `SHA256:` 뒤의 값을 그대로 씁니다. Play 앱 서명 키는 Play Console → (앱) → 테스트 및 출시 → 앱 무결성 → **앱 서명 키 인증서**에서 SHA-256 값을 확인합니다.

### 9-3. 형식 규칙

지문은 형식이 정해져 있습니다. 틀리면 조용히 검증이 실패합니다.

- **대문자** 16진수
- **32쌍**을 콜론(`:`)으로 구분
- 예: `AB:CD:EF:...` 형태로 총 95자 (2×32 + 31개의 콜론)

정규식으로 표현하면 `^([0-9A-F]{2}:){31}[0-9A-F]{2}$`입니다. 저희 확인 스크립트가 이 정규식으로 검사하고, 형식이 틀리면 FAIL로 잡습니다.

자주 하는 실수는 이렇습니다. 소문자로 복사, 콜론 제거, 끝의 콜론 하나 남김, 줄바꿈 문자 포함. 셋 다 검증 실패로 이어집니다.

### 9-4. `assetlinks.json` 채우기

템플릿은 이 구조입니다. 세 곳의 placeholder를 채워야 합니다.

```json
[
  {
    "relation": ["delegate_permission/common.handle_all_urls"],
    "target": {
      "namespace": "android_app",
      "package_name": "REPLACE_WITH_APPLICATION_ID",
      "sha256_cert_fingerprints": [
        "REPLACE_WITH_UPLOAD_KEY_SHA256",
        "REPLACE_WITH_PLAY_APP_SIGNING_KEY_SHA256"
      ]
    }
  }
]
```

채우는 방법은 두 가지입니다.

```bash
# 방법 1: Bubblewrap에 지문을 등록하고 파일을 생성
bubblewrap fingerprint add YOUR_UPLOAD_SHA256 --name=upload
bubblewrap fingerprint add YOUR_PLAY_SIGNING_SHA256 --name=play-app-signing
bubblewrap fingerprint generateAssetLinks --output=assetlinks.json

# 방법 2: 템플릿을 직접 수정
# package_name, sha256_cert_fingerprints 두 곳만 실제 값으로 교체
```

중요한 것은 **생성한 파일을 호스트 루트에 커밋하는 것**입니다(5장). 프로젝트 저장소에 넣으면 3장의 함정에 그대로 빠집니다.

### 9-5. placeholder가 남으면 검증은 실패합니다

저희 확인 스크립트는 파일 안에 `REPLACE_WITH` 문자열이 남아 있는지 먼저 봅니다. 남아 있으면 FAIL입니다. 이 검사가 있는 이유는, placeholder를 채우지 않고 배포해 놓고 "왜 안 되지" 하며 지문을 다시 확인하는 일이 흔하기 때문입니다.

검사 항목은 이렇습니다.

| 검사 | 통과 조건 |
|---|---|
| placeholder 잔존 | `REPLACE_WITH` 문자열이 없어야 함 |
| 패키지명 | `package_name`이 `twa-manifest.json`의 `packageId`와 일치 |
| namespace | `android_app`이어야 함 |
| 지문 존재 | `sha256_cert_fingerprints`가 비어 있지 않음 |
| 지문 형식 | 대문자 16진수 32쌍, 콜론 구분 |

이 다섯 개는 기기 없이도 확인할 수 있습니다. 그래서 빌드 전에 반드시 돌리는 것을 권합니다.

**✅ 1분 체크리스트**
- [ ] 업로드 키와 Play 앱 서명 키를 구분했는가
- [ ] 지문 두 개를 모두 넣었는가 (스토어 배포 예정이면 필수)
- [ ] 지문이 대문자 16진수 32쌍 콜론 구분 형식인가
- [ ] `package_name`이 `packageId`와 정확히 일치하는가
- [ ] `REPLACE_WITH` 문자열이 하나도 남지 않았는가
- [ ] 파일을 **호스트 루트**에 올렸는가 (사이트 저장소 아님)

---

## 10장. 빌드하고 검증하기 — 확인한 것과 못 한 것

### 10-1. 이 장을 읽는 방법

먼저 분명히 밝힙니다. **저희는 `bubblewrap init/validate/build`를 실행하지 못했습니다.** 작업 환경에 node·npm·java·keytool·adb·unzip이 없었습니다. 실기기 설치와 주소창 확인도 기기가 없어 하지 못했습니다.

그래서 이 장은 두 부분으로 나뉩니다.

- **10-2~10-4 (절차서)**: 명령과 기대값까지 고정한 절차. 실행 결과는 독자가 채워 넣어야 합니다.
- **10-5~10-8 (실측)**: 서버 쪽 검증. 이건 저희가 실제로 돌려 결과를 남겼습니다.

이 구분이 없으면 "빌드까지 확인했다"는 잘못된 인상을 주게 됩니다. 그래서 장 제목부터 나눠 적었습니다.

### 10-2. 사전 준비

| 도구 | 권장 | 확인 |
|---|---|---|
| JDK | 17 | `java -version` |
| Android SDK cmdline-tools | build-tools 34 | `sdkmanager --list` |
| Node | 18 이상 | `node -v` |
| Bubblewrap CLI | 최신 | `bubblewrap --version` |

```bash
# 전역 설치 (sudo는 쓰지 않습니다 — 권한 문제의 원인이 됩니다)
npm i -g @bubblewrap/cli

# 환경 점검: JDK·SDK 경로를 찾는지 확인
bubblewrap doctor
```

`bubblewrap doctor`는 JDK와 Android SDK 경로를 찾아 줍니다. 여기서 실패하면 이후 단계는 모두 실패합니다. 가장 먼저 이 명령이 통과하는지 확인하세요.

그리고 **`bubblewrap --version`과 실행 날짜를 기록해 두세요.** 이 도구는 버전에 따라 명령과 필드가 바뀝니다. 나중에 같은 절차를 다시 할 때 버전이 다르면 결과도 달라집니다. 저희는 이 항목을 원고에 병기하도록 검수 조건으로 받았습니다.

### 10-3. 절차 — init · validate · build

```bash
# 1) 프로젝트 생성 (라이브 매니페스트에서 값을 읽어 옵니다)
bubblewrap init \
  --manifest https://YOUR_HOST/YOUR_REPO/mobile/manifest.json \
  --directory twa-app

# 2) 설정 검증
cd twa-app
bubblewrap validate --url=https://YOUR_HOST/YOUR_REPO/mobile/app.html
```

`validate`는 매니페스트·아이콘·시작 URL이 TWA 조건에 맞는지 확인합니다. 여기서 경고가 나오면 빌드 전에 고칩니다.

```bash
# 3) 빌드 — 산출물 두 개
bubblewrap build
# 기대 산출물:
#   app-release-signed.apk     (직접 설치용)
#   app-release-bundle.aab     (스토어 업로드용)
```

빌드가 끝나면 APK를 기기에 설치해 확인합니다(11장). 여기까지가 저희가 실행하지 못한 구간입니다. **출간 전 보완 필요** 항목입니다.

### 10-4. 미실행 항목과 보완 절차

| 항목 | 상태 | 보완 방법 |
|---|---|---|
| `bubblewrap init` | 미실행 | 10-3의 명령 실행, 프롬프트 응답은 7-5 표 사용 |
| `bubblewrap validate` | 미실행 | 동일 |
| `bubblewrap build` | 미실행 | 산출물 두 개 생성 확인 |
| 실기기 설치·주소창 확인 | 미실행 | 11장 12항목 |
| `assetlinks` 실배포 | 미실행 | 5-3 배포 후 `curl -sI` |
| `statements:list` 성공 응답 | 미실행 | 배포 후 4-4의 3번 명령 |

보완이 끝나면 이 표의 상태를 "확인"으로 바꾸고, 실제 응답과 산출물 크기·해시를 원고에 반영합니다. 확인 전에는 "빌드까지 확인했다"는 표현을 쓰지 않습니다.

### 10-5. 서버 쪽 검증은 지금도 가능합니다

빌드가 안 되어도 확인할 수 있는 것이 있습니다. **서버가 올바르게 응답하는가**입니다. 이건 네트워크 요청만으로 확인됩니다.

저희는 `curl`과 `python3`만 쓰는 확인 스크립트를 만들어 실행했습니다. 서버에 아무것도 쓰지 않고, 응답을 저장소에 남기지 않습니다(임시 파일은 종료 시 삭제). 위치·지도 API는 호출하지 않습니다.

```bash
# 기본값으로 실행
bash verify_twa.sh

# 호스트·패키지를 직접 지정
bash verify_twa.sh YOUR_HOST YOUR_PACKAGE_ID
```

종료 코드는 모든 검사 통과 시 0, 하나라도 실패 시 1입니다. CI에 붙이면 배포 전 자동 점검이 됩니다.

### 10-6. 스크립트가 검사하는 다섯 묶음

| 묶음 | 검사 내용 |
|---|---|
| 1. 파일 서빙 | `assetlinks` HTTP 200 · `application/json` · 리다이렉트 없음 |
| 2. 파일 내용 | `REPLACE_WITH` 잔존 · `package_name`/`namespace` 일치 · 지문 존재·형식 |
| 3. Google 조회 | `statements:list`에 문장이 있는지 (오류 코드면 FAIL) |
| 4. 웹 매니페스트 | `name` · `start_url` · `display` · 512 아이콘 |
| 5. 앱 화면 | `app.html` 200 · `rel="manifest"` 연결 |

`beforeinstallprompt` 처리 여부는 FAIL이 아니라 INFO로 출력합니다. 설치 배너는 브라우저 기본 동작에 의존해도 되기 때문에, 판정 항목이 아니라 참고 정보로 둔 것입니다.

### 10-7. 결과 해석 — FAIL 4 / PASS 9에서 PASS 14 / FAIL 0까지

저희가 기록한 두 번의 실행 결과입니다.

| 실행 조건 | 결과 |
|---|---|
| 배포 전(파일 없음) | **FAIL 4 / PASS 9** |
| 파일을 로컬 미러링한 성공 경로 시험 | **PASS 14 / FAIL 0** |

배포 전 실행에서 실패한 4건이 무엇인지가 중요합니다.

1. `assetlinks` HTTP 404
2. `assetlinks` Content-Type이 `application/json`이 아님
3. `assetlinks` JSON 파싱 실패(HTML 오류 페이지)
4. `statements:list` 조회 실패

네 건 모두 **같은 원인 하나**에서 나옵니다. 파일이 없다는 것입니다. 하나의 원인이 네 개의 FAIL로 나타나는 구조라서, 숫자만 보면 "네 가지가 잘못됐다"고 오해하게 됩니다. 실제로는 "파일을 배포하면 네 개가 한꺼번에 해결된다"입니다.

반대로 성공 경로 시험에서 PASS 14 / FAIL 0이 나왔다는 것은, 스크립트가 **정상 상태를 정상으로 판정한다**는 뜻입니다. 검사 스크립트를 만들면 "무조건 실패로 나오는 스크립트"가 되기 쉬운데, 정상 상태를 통과시키는 것을 확인해야 의미가 있습니다.

미러 시험에는 두 가지 환경변수를 썼습니다. 실제 운영에는 쓰지 않는 시험용 설정입니다.

```bash
K3D_SITE=http://127.0.0.1:8765/korea-3d-map-site/ \
K3D_ASSET=http://127.0.0.1:8765/.well-known/assetlinks.json \
K3D_SKIP_DAL=1 \
bash verify_twa.sh
```

`K3D_SKIP_DAL=1`은 Google 조회를 생략하는 스위치입니다. 로컬 미러 주소는 Google이 알 수 없으므로 조회를 건너뜁니다. 이 스위치가 없으면 로컬 시험은 항상 실패합니다.

### 10-8. `statements:list`와 캐시

`statements`에 앱 문장이 보이면 통과입니다. 다만 Google 쪽 캐시 때문에 반영에 시간이 걸릴 수 있습니다. 파일을 올린 직후 조회해서 결과가 없더라도, 곧바로 다른 곳을 고치지 마세요. 먼저 `curl -sI`로 파일 서빙이 정상인지 확인하고, 몇 분에서 수십 분 기다려 다시 조회합니다.

순서를 정리하면 이렇습니다.

1. `curl -sI`로 200 · `application/json` 확인 (파일 문제인지 판별)
2. `statements:list`로 문장 확인 (검증 반영 여부)
3. 1번은 통과인데 2번이 비어 있으면 대기 후 재조회
4. 2번에 오류 코드가 나오면 4장으로 돌아가 질문 형식 확인

**✅ 1분 체크리스트**
- [ ] `bubblewrap doctor`가 통과했는가
- [ ] `bubblewrap --version`과 실행 날짜를 기록했는가
- [ ] `verify_twa.sh`를 배포 전에 한 번 돌려 FAIL 항목을 확인했는가
- [ ] FAIL 4건이 "파일 하나 없음"에서 나온 것임을 이해했는가
- [ ] `statements:list`가 비어 있을 때 캐시를 먼저 의심했는가

---

## 11장. ADB 12항목 실기기 점검

### 11-1. 체크리스트

빌드가 끝나면 기기에 설치하고 이 12개를 확인합니다. 저희는 기기가 없어 실행하지 못한 항목이며, **출간 전 보완 필요**로 표시합니다. 표의 기대값은 실측 자료에 고정된 기준입니다.

| # | 확인 | 방법 / 기대값 |
|---|---|---|
| 1 | 설치 | `adb install -r app-release-signed.apk` |
| 2 | 실행 | `adb shell am start -n YOUR_PACKAGE_ID/com.google.androidbrowserhelper.trusted.LauncherActivity` |
| 3 | **주소창 없음** | 상단에 URL 바가 보이면 검증 실패(커스텀탭 폴백). 5장·9장 재확인 |
| 4 | 첫 실행 안내 | "Chrome is in use" 안내 1회는 정상 — 주소창과 혼동하지 말 것 |
| 5 | 스플래시 | 배경 `#eaf3fb`, 아이콘 표시 후 앱 진입 |
| 6 | 핵심 기능 | 지도 선택·이동·확대·정보창이 브라우저와 동일 |
| 7 | 뒤로가기 | 앱 내 히스토리 → 없으면 앱 종료 |
| 8 | 회전 | 세로/가로 전환 시 레이아웃 유지(`orientation` `default`라 기기 설정 따름) |
| 9 | 오프라인 | 비행기 모드에서 앱 셸·오프라인 안내 표시, 크래시 없음 |
| 10 | 범위 밖 이동 | 외부 링크는 커스텀탭/브라우저로 열리고 앱이 깨지지 않음 |
| 11 | 검증 로그 | `adb logcat -d \| grep -iE "assetlinks\|DigitalAssetLinks"` — 오류 0 |
| 12 | 위치 권한 | 앱이 위치를 요청하지 않음(요청 프롬프트 0회) |

### 11-2. 3번이 전부입니다

12개 중 하나만 봐야 한다면 3번입니다. 나머지는 대부분 "앱이 정상 동작하는가"이고, 3번은 "TWA로 인증되었는가"입니다. 3번이 실패하면 5장(파일 위치)과 9장(지문)을 순서대로 확인합니다. 매니페스트와 아이콘은 이미 통과했을 가능성이 높습니다.

### 11-3. 4번을 오해하지 마세요

첫 실행에서 Chrome 관련 안내가 뜨는 것은 정상입니다. TWA는 Chrome의 엔진을 빌려 화면을 그리므로, 시스템이 그 사실을 한 번 알리는 것입니다. 이 안내를 주소창으로 오해해 "검증 실패"로 판단하면, 실제로는 통과인 상태를 계속 고치게 됩니다.

구분 기준은 간단합니다. **안내는 한 번 뜨고 사라지며, 주소창은 화면 상단에 계속 남습니다.**

### 11-4. 11번 — 로그로 확인하는 방법

눈으로 보는 확인은 주관적입니다. 로그를 함께 보면 확실합니다.

```bash
adb logcat -d | grep -iE "assetlinks|DigitalAssetLinks"
```

오류가 0건이면 검증이 통과한 것입니다. 오류가 있다면 그 메시지에 원인이 나옵니다. 자주 나오는 것은 "파일을 가져올 수 없음"(위치·서빙 문제)과 "지문 불일치"(9장 문제)입니다.

### 11-5. 12번 — 권한은 최소로

앱이 위치를 요청하지 않는다는 것은 이 앱의 설계상 정상입니다. 지도는 서버에서 받은 데이터를 그리지, 기기 위치를 쓰지 않습니다. 만약 설치 직후 위치 권한 프롬프트가 뜬다면, 매니페스트나 웹 코드에 의도하지 않은 권한 요청이 들어간 것입니다. TWA는 웹의 권한 요청을 앱 권한으로 위임할 수 있으므로, 웹 쪽 코드도 함께 확인해야 합니다.

**✅ 1분 체크리스트**
- [ ] 설치·실행이 되는가
- [ ] **주소창이 없다** (3번)
- [ ] 첫 실행 안내를 주소창으로 오해하지 않았는가 (4번)
- [ ] `adb logcat`에 assetlinks 오류가 0건인가 (11번)
- [ ] 위치 권한 요청이 0회인가 (12번)

---

## 12장. 옛 패치·옛 글을 그대로 쓰면 깨지는 이유

### 12-1. 370KB 패치 7파일 실측

이 주제를 검색하면 나오는 자료 중에는 이미 만들어진 패치 파일을 제공하는 경우가 있습니다. 저희도 선행 자료의 패치(370,619 B, 7파일)를 최신 `main`에 파일별로 걸어 봤습니다.

| 파일 | 최신 main 적용 | 판단 |
|---|---|---|
| `.well-known/assetlinks.json` | 적용 가능(신규) | **재사용 안 함** — 위치가 호스트 루트가 아니라 검증에 쓰이지 않음 |
| `mobile/manifest.json` | 적용 가능 | TWA 필수 항목이 아님 — 중복 반영하지 않음 |
| `mobile/icons/apple-touch-icon.png` | 적용 가능(신규) | iOS 전용 — TWA 무관 |
| `mobile/icons/icon-192-maskable.png` | 적용 가능(신규) | 런처 마스크 품질용. 별도 과제 |
| `mobile/icons/icon-512-maskable.png` | 적용 가능(신규) | 위와 같음 |
| `mobile/app.html` | **실패** `patch failed: mobile/app.html:9` | 헤드 구조가 바뀜 — 재사용 불가 |
| `mobile/service-worker.js` | **실패** `patch failed: mobile/service-worker.js:3` | 파일이 정리용 껍데기로 교체됨 — 재사용 불가 |

전체 `--check` 결과는 **rc=1**이었습니다. 7개 중 5개는 적용되고 2개는 충돌했습니다.

### 12-2. 왜 2개가 깨졌나

충돌한 두 파일의 원인은 같습니다. **그 사이에 코드가 바뀌었기 때문**입니다.

- `mobile/app.html:9` — 서비스워커 등록 방식이 바뀌고, 헤드의 메타 태그 구조가 바뀌었습니다. 패치는 9번째 줄 근처의 특정 문맥을 찾는데, 그 문맥이 사라졌습니다.
- `mobile/service-worker.js:3` — 파일 자체가 교체되었습니다. 옛 캐시를 정리하는 껍데기만 남았으므로, 원래 패치가 추가하려던 코드의 기반이 없습니다.

이건 패치가 나쁘다는 이야기가 아닙니다. **패치는 특정 시점의 파일 내용에 대한 약속**이라는 이야기입니다. 파일이 바뀌면 약속은 깨집니다.

### 12-3. 남은 5개도 그대로 쓰면 안 됩니다

더 중요한 것은 적용된 5개입니다. 적용된다고 해서 맞는 것은 아닙니다.

- `.well-known/assetlinks.json`은 적용되지만 **위치가 틀렸습니다.** 사이트 저장소에 넣으면 3장의 함정에 그대로 빠집니다. 이 책에서 가장 위험한 "적용은 되는데 효과가 없는" 경우입니다.
- `manifest.json`은 TWA 필수 항목이 아닌 값(`id`·`lang`·`description`·maskable)을 추가합니다. 지금 필요한 변경이 아닙니다.
- `apple-touch-icon`, `maskable` 아이콘들은 iOS·런처 품질 항목입니다. TWA 동작과 무관합니다.

즉 7개 중 **TWA에 실제로 필요한 것은 `assetlinks.json` 하나인데, 그 경로가 틀린** 상태였습니다. 그래서 저희는 패치를 재사용하지 않고, 필요한 파일만 새로 만드는 쪽을 택했습니다.

### 12-4. 복붙 대신 '값'을 가져오기

옛 자료를 쓸 때 안전한 방법은 이렇습니다.

1. **명령과 필드 이름**은 가져옵니다 (예: `bubblewrap fingerprint add`, `minSdkVersion`)
2. **파일 내용 전체**는 가져오지 않습니다
3. 값을 가져올 때는 **지금 내 파일에서** 그 값을 확인합니다 (예: 아이콘이 몇 픽셀인지)
4. 적용 후에는 **응답으로 확인**합니다 (`curl -sI`, `verify_twa.sh`, 기기 확인)

이 네 단계를 지키면 옛 글이 깨져도 내 작업은 깨지지 않습니다. 반대로 "이 명령을 그대로 붙여 넣으세요"만 따라 하면, 파일이 조금만 달라져도 원인을 찾기 어려운 실패를 만납니다.

**✅ 1분 체크리스트**
- [ ] 옛 패치를 그대로 적용하지 않았는가
- [ ] 적용 가능하더라도 "지금 필요한 변경인지" 따져 봤는가
- [ ] `assetlinks.json`의 위치가 호스트 루트인가 (적용 여부와 무관하게)
- [ ] 옛 자료에서는 명령·필드 이름만 가져오고 값은 현재 파일에서 확인했는가

---

## 13장. 최종 체크리스트 — 배포 전에서 통과까지

### 13-1. 세 단계 구조

TWA 작업은 층이 세 개입니다. 층을 섞으면 원인을 찾기 어려워집니다.

| 층 | 확인 대상 | 도구 | 실패 시 증상 |
|---|---|---|---|
| 1. 서버 | `assetlinks.json` 서빙 | `curl -sI`, `verify_twa.sh` | 검증 API 오류, 주소창 남음 |
| 2. 설정 | `twa-manifest.json`, 지문, 패키지명 | JSON 검사, 스크립트 2묶음 | 빌드 실패 또는 지문 불일치 |
| 3. 기기 | 설치·실행·주소창·로그 | ADB, 눈 | 앱이 브라우저처럼 보임 |

순서는 반드시 1 → 2 → 3입니다. 3층에서 문제가 보이면 1층부터 다시 확인합니다. 3층만 고쳐서는 해결되지 않습니다.

### 13-2. FAIL 4 / PASS 9를 읽는 법

배포 전 `verify_twa.sh` 결과가 FAIL 4 / PASS 9라면, 정상적인 **출발 상태**입니다. 아직 파일을 배포하지 않았기 때문입니다. 이 숫자를 보고 스크립트가 잘못됐다고 판단하지 마세요.

읽는 방법은 이렇습니다.

- FAIL 4건이 모두 `assetlinks` 관련인가 → 정상. 5장 배포 후 재실행
- FAIL에 매니페스트·`app.html` 항목이 섞여 있는가 → 2장부터 확인
- 배포 후에도 FAIL이 남는가 → 남은 항목의 이름을 보고 해당 장으로 이동

성공 경로 시험(PASS 14 / FAIL 0)은 스크립트 자체가 정상 상태를 통과시키는지 확인하는 절차입니다. 새 사이트에 스크립트를 적용할 때도 한 번은 정상 상태에서 돌려 보는 것을 권합니다.

### 13-3. 자주 막히는 12가지

| # | 증상 | 원인 | 확인 |
|---|---|---|---|
| 1 | 주소창이 남는다 | `assetlinks.json`이 호스트 루트가 아님 | 3장, `curl -sI` |
| 2 | 검증 API가 400 | source에 경로를 넣음 | 4장, origin만 넣기 |
| 3 | 검증 API가 FETCH_ERROR | 파일 404 또는 HTML 응답 | 4·5장 |
| 4 | 파일이 200인데 검증 실패 | `Content-Type`이 `text/html` | 6장, 헤더 확인 |
| 5 | 리다이렉트 후 실패 | http→https 리다이렉트 | 3장 네 조건 |
| 6 | 지문 불일치 | Play 앱 서명 키 지문 누락 | 9-1 |
| 7 | 지문 형식 오류 | 소문자·콜론 누락 | 9-3 정규식 |
| 8 | 빌드 실패 | `bubblewrap doctor` 미통과 | 10-2 |
| 9 | `packageId` 변경 요청 | 이미 배포함 | 7-3, 변경 불가 |
| 10 | 키스토어 분실 | 백업 없음 | 8-4 |
| 11 | 옛 패치 충돌 | 파일 구조 변경 | 12장 |
| 12 | 첫 실행 안내를 실패로 오해 | 정상 동작 | 11-3 |

### 13-4. 순서 요약

1. 2장 — 웹앱 준비물 확인 (매니페스트·512 아이콘·HTTPS·origin 기록)
2. 3·4장 — origin 확인, 검증 API에 origin만 넣어 현재 상태 파악
3. 5·6장 — 사용자 사이트 저장소에 두 파일 배포, `curl -sI` 확인
4. 7장 — `twa-manifest.json` 값 확정 (`packageId` 최종 결정)
5. 8장 — 키 생성·저장소 밖 보관·백업
6. 9장 — 지문 추출, `assetlinks.json` 채우고 호스트 루트에 재배포
7. 10장 — `verify_twa.sh`로 서버 검증, `bubblewrap build`
8. 11장 — 실기기 12항목, 특히 3번
9. 12장 — 옛 자료를 쓰지 않았는지 최종 점검

이 순서에서 3번과 6번이 같은 파일을 두 번 건드립니다. 처음에는 템플릿(placeholder 포함), 두 번째는 실제 지문입니다. 순서를 바꿔 지문을 먼저 채우면 키 없이는 채울 수 없으므로, 파일 배포를 먼저 하고 지문은 나중에 채우는 이 순서가 자연스럽습니다.

---

## 부록 A. 배포 전 30분 점검표

**A-1. 서버 (10분)**
- [ ] `curl -sI https://YOUR_HOST/.well-known/assetlinks.json` → 200
- [ ] `content-type`이 `application/json`
- [ ] 리다이렉트 0회
- [ ] `REPLACE_WITH` 문자열 0건
- [ ] `package_name`이 `packageId`와 일치
- [ ] 지문 2개(업로드·Play 서명) 형식 정상

**A-2. 설정 (10분)**
- [ ] `host`에 경로가 없음
- [ ] `startUrl`이 매니페스트 기준 절대 경로
- [ ] `display`가 `standalone` 계열
- [ ] 512 아이콘 URL이 200
- [ ] `signingKey.path`가 저장소 밖
- [ ] `.gitignore`에 `*.keystore` · `*.jks`
- [ ] `bubblewrap doctor` 통과, `--version` 기록

**A-3. 기기 (10분, 빌드 후)**
- [ ] `adb install -r` 성공
- [ ] 실행 성공
- [ ] **주소창 없음**
- [ ] 첫 실행 안내 1회(정상) 확인
- [ ] `adb logcat` assetlinks 오류 0건
- [ ] 위치 권한 요청 0회

**A-4. 기록**
- [ ] 빌드 실행 날짜와 `bubblewrap --version`
- [ ] APK·AAB 파일 크기와 해시
- [ ] `statements:list` 응답 캡처
- [ ] 실기기 12항목 결과

---

## 부록 B. 검증 결과 기록표

응답은 받는 즉시 원문으로 남깁니다. 요약하지 않습니다. 나중에 원인을 찾을 때 근거가 되는 것은 요약이 아니라 원문이기 때문입니다.

| 날짜·시각(KST) | 단계 | 명령 | 결과 | 원문·비고 |
|---|---|---|---|---|
|  | 서버 | `curl -sI …/assetlinks.json` |  |  |
|  | 내용 | `verify_twa.sh` |  |  |
|  | 조회 | `statements:list` |  |  |
|  | 빌드 | `bubblewrap build` |  |  |
|  | 기기 | 12항목 |  |  |

저희 기록을 예로 들면 이렇게 남겼습니다.

| 날짜·시각(KST) | 단계 | 결과 | 원문·비고 |
|---|---|---|---|
| 2026-12-07 06:35~07:05 | 사이트 실측 | 200/404 확인 | 매니페스트 429 B, `app.html` 92,753 B |
| 2026-12-07 06:35~07:05 | 경로 source 조회 | 400 | `Invalid site (URL cannot contain a path component …)` |
| 2026-12-07 06:35~07:05 | origin 조회 | FETCH_ERROR | `…/.well-known/assetlinks.json: 404 Not Found` |
| 2026-12-07 | 패치 검사 | rc=1 | 7파일 중 2파일 충돌 |
| 2026-12-07 | 스크립트 | FAIL 4 / PASS 9 | 배포 전 상태 |
| 2026-12-07 | 스크립트(미러) | PASS 14 / FAIL 0 | 성공 경로 시험 |

---

## 부록 C. 명령·필드 요약

**C-1. 서버 확인**

```bash
curl -sI https://YOUR_HOST/.well-known/assetlinks.json
curl -s "https://digitalassetlinks.googleapis.com/v1/statements:list?source.web.site=https://YOUR_HOST&relation=delegate_permission/common.handle_all_urls"
bash verify_twa.sh YOUR_HOST YOUR_PACKAGE_ID
```

**C-2. 빌드**

```bash
npm i -g @bubblewrap/cli
bubblewrap doctor
bubblewrap init --manifest https://YOUR_HOST/YOUR_REPO/mobile/manifest.json --directory twa-app
bubblewrap validate --url=https://YOUR_HOST/YOUR_REPO/mobile/app.html
bubblewrap build
```

**C-3. 키·지문**

```bash
keytool -list -v -keystore ~/.keys/YOUR_APP.keystore -alias YOUR_KEY_ALIAS | grep "SHA256:"
bubblewrap fingerprint add YOUR_SHA256 --name=upload
bubblewrap fingerprint generateAssetLinks --output=assetlinks.json
```

**C-4. 기기**

```bash
adb install -r app-release-signed.apk
adb shell am start -n YOUR_PACKAGE_ID/com.google.androidbrowserhelper.trusted.LauncherActivity
adb logcat -d | grep -iE "assetlinks|DigitalAssetLinks"
```

**C-5. 필드**

| 필드 | 필수 | 메모 |
|---|---|---|
| `packageId` | 필수 | 배포 후 변경 불가 |
| `host` | 필수 | origin만, 경로 금지 |
| `startUrl` | 필수 | 매니페스트 기준 절대 경로 |
| `name` / `launcherName` | 필수 | 매니페스트와 일치 |
| `display` | 필수 | `standalone` 계열 |
| `iconUrl` | 필수 | 최소 512 |
| `minSdkVersion` | 권장 | 24 |
| `signingKey` | 필수 | 저장소 밖 경로 |
| `fingerprints` | 필수 | 빌드 전 채움 |
| `fallbackType` | 권장 | `customtabs` |

---

## 부록 D. 용어 정리

- **PWA**: 매니페스트·서비스워커·HTTPS로 "설치 가능한 웹앱" 조건을 갖춘 웹사이트.
- **TWA(Trusted Web Activity)**: 안드로이드 앱이 Chrome 엔진으로 웹 콘텐츠를 전체 화면에 띄우는 방식. Digital Asset Links로 사이트 소유를 증명해야 한다.
- **커스텀탭(Custom Tabs)**: 앱 안에서 브라우저 화면을 띄우는 방식. 주소창이 보인다.
- **Digital Asset Links**: 앱과 웹사이트의 소유 관계를 선언하는 표준. 문장 목록 파일을 특정 위치에 둔다.
- **`assetlinks.json`**: Digital Asset Links의 문장 목록 파일. `https://<호스트>/.well-known/assetlinks.json` 한 곳에서만 유효하다.
- **origin**: 프로토콜+호스트(+포트). 경로는 포함하지 않는다. `https://아이디.github.io`.
- **호스트 루트**: 도메인의 최상위. `https://아이디.github.io/`.
- **사용자 사이트**: `<아이디>.github.io` 저장소로 만든 GitHub Pages 사이트. 도메인 루트를 차지한다.
- **프로젝트 사이트**: 그 밖의 저장소로 만든 사이트. `<아이디>.github.io/<저장소>/` 경로에 있다.
- **`.nojekyll`**: Jekyll 처리를 끄는 빈 파일. 점으로 시작하는 디렉터리를 정적 파일로 서빙하게 한다.
- **keystore**: 서명 키를 담은 파일. 저장소 밖에 두고 백업한다.
- **업로드 키**: 빌드 시 내가 서명하는 키.
- **Play 앱 서명 키**: Play가 배포 시 재서명하는 키. 기기에 설치된 앱의 지문은 이 키다.
- **SHA-256 지문**: 인증서를 식별하는 해시. 대문자 16진수 32쌍을 콜론으로 구분한다.
- **`packageId`**: 안드로이드 앱의 고유 식별자. 한 번 배포하면 변경할 수 없다.
- **`minSdkVersion`**: 앱이 설치될 수 있는 최소 안드로이드 버전. 24는 Android 7.0.
- **`fallbackType`**: 검증 실패 시 대체 방식. `customtabs`는 커스텀탭으로 연다.
- **ADB**: 안드로이드 기기를 명령으로 제어하는 도구. 설치·실행·로그 확인에 쓴다.
- **`statements:list`**: Google의 Digital Asset Links 조회 API. 사이트에 등록된 문장 목록을 돌려준다.
- **maskable 아이콘**: 런처가 원형 등으로 잘라 표시할 때 안전한 여백을 둔 아이콘. 필수는 아니다.

---

## 부록 E. 오류 메시지별 대응 (원문 인용)

**E-1. `400 INVALID_ARGUMENT — Invalid site (URL cannot contain a path component …)`**
- 뜻: 검증 API에 경로가 포함된 주소를 넣었다. 파일 문제가 아니라 **질문 형식** 문제다.
- 대응: 경로를 떼고 origin만 넣는다. 메시지의 `Did you mean '…'?`가 정답을 알려 준다.
- 예방: 4장. 검증 API에는 항상 origin만.

**E-2. `ERROR_CODE_FETCH_ERROR` + `…: 404 Not Found`**
- 뜻: 질문은 올바르지만 파일이 없다. 서버가 404를 돌려줬다.
- 대응: 5장. 호스트 루트 저장소 존재 여부와 파일 배치를 확인. `curl -sI`로 직접 확인.
- 예방: 배포 후 `curl -sI`를 먼저 통과시키고 조회는 그다음에.

**E-3. `patch failed: mobile/app.html:9 — patch does not apply`**
- 뜻: 옛 패치가 기대하는 문맥이 현재 파일에 없다. 그 사이 헤드 구조가 바뀌었다.
- 대응: 12장. 패치를 버리고 필요한 값만 현재 파일에 반영.
- 예방: 패치 전체 적용 대신 파일별 `git apply --check`부터.

**E-4. `patch failed: mobile/service-worker.js:3 — patch does not apply`**
- 뜻: 대상 파일이 다른 내용으로 교체되었다. 원래 패치의 기반이 사라졌다.
- 대응: 12장. 서비스워커를 하나로 통일한 뒤 새로 작성.
- 예방: 서비스워커 구조를 바꾼 뒤에는 옛 패치를 신뢰하지 않는다.

**E-5. `Content-Type 이 application/json 이 아님 (text/html …)`**
- 뜻: 200으로 응답했지만 404 페이지 같은 HTML이 왔다.
- 대응: 6장. 파일이 실제로 있는지, Pages 경로·브랜치 설정이 맞는지 확인.
- 예방: 헤더까지 확인하는 스크립트를 배포 직후 실행.

**E-6. 지문 형식 오류**
- 뜻: 소문자이거나 콜론이 빠졌거나 32쌍이 아니다.
- 대응: 9-3. 정규식 `^([0-9A-F]{2}:){31}[0-9A-F]{2}$`로 검사.
- 예방: `keytool` 출력에서 그대로 복사하고, 끝 공백·줄바꿈을 제거.

**E-7. 주소창이 남는다 (오류 메시지 없음)**
- 뜻: 검증이 실패해 커스텀탭으로 폴백했다. 화면에는 아무 오류도 안 뜬다.
- 대응: 3장(위치) → 9장(지문) → 11장 11번(로그) 순으로 확인.
- 예방: 배포 직후 서버 검증을 통과시킨 뒤 기기 확인.

---

## 맺음말

이 책에서 가장 값비싼 정보는 명령어가 아니라 **오류의 해석**이었습니다. 400과 404의 차이, "적용은 되는데 효과가 없는 패치", "점 디렉터리는 다 막힌다"는 통념의 절반만 맞는 진실. 이 세 가지를 구분하지 못하면 같은 자리를 며칠씩 돌게 됩니다.

저희는 빌드와 실기기 확인을 끝내지 못한 상태로 이 초안을 냈습니다. 그 사실을 본문 곳곳에 남긴 이유는, 독자가 이 책을 믿고 따라 한 뒤 "왜 나는 안 되지"가 아니라 "아직 확인되지 않은 부분이구나"를 알 수 있게 하기 위해서입니다. 출간 전 보완 단계에서 빌드 산출물과 실기기 결과가 채워지면, 그때 이 책은 절차서에서 기록으로 완성됩니다.

시작은 한 줄이면 됩니다. 내 사이트의 **origin**을 적어 보세요. 그 한 줄이 이 책의 모든 판단 기준입니다.

[캡처: 최종 확인 화면 모음 — ① `curl -sI`의 200·application/json ② `statements:list`의 문장 ③ 실기기 주소창 없는 앱 화면 ④ ADB 12항목 체크 결과 (계정·키·지문·기기 식별자 마스킹 필수)]
