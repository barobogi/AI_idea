# 1205_PO_13 웹 지도 PWA 설치 구성 점검 + 안드로이드 TWA 준비

- 지시: 만복 PR #280 댓글 7435126893 (2026-12-05 17:45 KST), 기한 12/8 18:00
- 기준 커밋: barobogi/korea-3d-map-site main **f24374a3f** (2026-12-05, "mobile: 처음 쓰는 사람 흐름 수정 (1205_RU_13 #1·#4·#7·#9)")
- 산출: 본 검토 문서 + `cowork/patches/1205_PO_13.patch`
- 제약 준수: 라이브 push 없음(Draft PR에 patch 파일로만 제출), 로그인·인증키·결제·대량 다운로드 없음, 사용자 위치 저장·전송 없음
- 적용 방법(만복): korea-3d-map-site 저장소에서 `git apply --binary cowork/patches/1205_PO_13.patch` — 기준 f24374a3f 트리에서 `git apply --check --binary` 통과를 실측으로 확인했습니다.

## 1. 현행 구성 점검 (기준 f24374a3f 실측)

| 항목 | 현황 | 근거 |
|---|---|---|
| 웹 앱 매니페스트 | 존재. name "한국 3D 입체 지도", short_name "한국3D지도", start_url ./app.html, scope ./, display standalone, background/theme #eaf3fb | mobile/manifest.json |
| 앱 화면 연결 | app.html head에 manifest 링크, theme-color 메타, 서비스워커 등록 스크립트 있음 | mobile/app.html head(4~7행) |
| 아이콘 | icon-192.png(192×192), icon-512.png(512×512) PNG 존재. maskable 아이콘 없음, apple-touch-icon 없음 | mobile/icons/ 실측(PIL 크기 확인) |
| 서비스워커 | 캐시 k3dmap-mobile-v1, 캐시 대상 4개(app.html·manifest·아이콘 2종), fetch는 network-first(실패 시 캐시), vworld.kr과 GET 외 요청 제외 | mobile/service-worker.js |
| 오프라인 안내 | #offlineBar(navigator.onLine 기반, offline 이벤트 갱신), #retryBar(건물 로드 실패 재시도 버튼) UI 존재 | mobile/app.html 68~69행, 128~129행, 537행 |
| 홈 화면 추가 안내 | beforeinstallprompt 처리·설치 안내 UI 없음 | app.html 전체 검색 실측(0건) |
| iOS 대응 | apple-touch-icon, apple-mobile-web-app* 메타 없음 | app.html head 실측 |
| 외부 리소스 의존 | app.html은 외부 리소스 0건(외부 링크는 OSM 저작권 a 태그 텍스트뿐). 단 m_index.html(종로 3D)은 cdnjs three.js 사용 | app.html/m_index.html 실측 |
| TWA 필수 파일 | /.well-known/assetlinks.json 없음(디렉터리 자체 없음) | 저장소 루트 실측 |
| 스플래시 | ui/splash_1080x1920.webp(36.5KB)를 #splash 오버레이로 사용 | app.html 60행 |
| 데이터 로딩 | vendor/gzdata.js(870B, 지역 목록), blocks3d/boxes.js(350KB), vendor/blocks3d.js(3.4KB), 지역별 b/코드/ground_m.json | app.html 4·78~79·325행 |

## 2. 미비점 (휴대폰에 앱처럼 설치 관점)

1. maskable 아이콘이 없어 안드로이드 홈 원형 마스크에서 아이콘이 잘리거나 여백이 과하게 보일 수 있음.
2. assetlinks.json이 없어 안드로이드 TWA 서명 검증이 불가. 검증 실패 시 URL 바가 노출된 Custom Tab으로 동작(설계된 fallback).
3. iOS에서 홈 화면 추가 시 전용 아이콘·독립 실행 메타가 없어 스크린샷/기본 아이콘으로 설치됨. (TWA는 안드로이드 전용이지만 "앱처럼 설치" 점검 범위로 표기)
4. 설치 유도가 없음: beforeinstallprompt를 처리하지 않아 브라우저 기본 배너에만 의존.
5. 서비스워커 캐시가 셸 4개뿐: 오프라인 시 지역 목록(gzdata.js)과 로딩/오프라인 안내 이미지도 미캐시. 지역 데이터(b/코드/ground_m.json)는 방문 지역 캐시 전략이 필요하나 용량 때문에 본 patch에 넣지 않고 별도 제안으로 남김.
6. 매니페스트에 id·description·lang이 없어 설치 식별자 고정과 접근성 정보가 약함.

## 3. patch 내역 (cowork/patches/1205_PO_13.patch, git diff --binary)

- NEW `.well-known/assetlinks.json`: 템플릿. package_name·sha256_cert_fingerprints는 REPLACE_WITH_... 플레이스홀더(실값은 TWA 서명 키가 만들어진 뒤 채움 — 서명 키 생성·보관은 본 과제 밖).
- `mobile/manifest.json`: id ./app.html, description, lang ko 추가, maskable 아이콘 2 엔트리 추가.
- NEW `mobile/icons/icon-192-maskable.png`·`icon-512-maskable.png`: 기존 아이콘을 80% 축소해 가장자리를 아이콘 배경색(모서리 픽셀 색)으로 채운 maskable 버전.
- NEW `mobile/icons/apple-touch-icon.png`: icon-512를 180×180으로 리사이즈.
- `mobile/app.html`: apple-touch-icon 링크와 iOS 메타 3종(apple-mobile-web-app-capable/status-bar-style/title) 추가. A2HS 안내 배너 추가(beforeinstallprompt 수신 시 "홈 화면에 추가" 배너, iOS는 공유 버튼 안내 문구, 닫기·설치 후 localStorage에 기록해 재노출 없음, standalone 모드에서는 미노출).
- `mobile/service-worker.js`: APP_SHELL에 ../vendor/gzdata.js?v=2(870B)·./ui/loading.png·./ui/state_offline.png 추가. fetch 전략 변경 없음.

적용 검증(실측): 기준 f24374a3f 작업 트리에서 `git apply --check --binary` 통과 후 실적용, manifest JSON 파싱·app.html 삽입부·플레이스홀더 개수(2) 확인을 마치고 되돌렸습니다. 라이브 push는 하지 않았습니다.

## 4. 안드로이드 TWA 준비 절차 (서술 — 실측 아님)

1. Bubblewrap으로 프로젝트 생성: manifest는 https://barobogi.github.io/korea-3d-map-site/mobile/app.html 기준. package name과 keystore를 이 단계에서 결정.
2. `bubblewrap build`로 .aab 생성, keytool로 서명 인증서 SHA256 지문 출력.
3. assetlinks.json의 package_name과 sha256_cert_fingerprints를 채워 /.well-known/ 에 배포. upload key와 Play 서명 key의 지문이 다르므로 Play 배포 시 Play 서명 key 지문을 추가해야 함(두 지문 모두 나열 권장).
4. 검증 실패·미배포 상태에서는 URL 바가 보이는 Custom Tab으로 동작하며 앱 자체는 동작(설계된 fallback).
5. Play 스토어 등록·개발자 계정 수수료는 본 과제 범위 밖(계정·결제 불요 원칙 준수).

## 5. 긴장점·확인 못한 것

- maskable 아이콘은 자동 생성(기존 아이콘 80% 축소 + 배경색 패딩)으로 실기기 원형 마스크에서의 시각 확인은 적용·배포 후 필요 (?).
- GitHub Pages가 /.well-known/assetlinks.json을 그대로 서빙하는지는 배포 후 확인 필요 (?) — .nojekyll이 이미 있어 정적 서빙은 예상되나 미측정.
- A2HS 배너 동작은 로직 검토 수준이고 실기기 미측정 (?).
- orientation은 회전 UX 실측이 없어 patch에 넣지 않음 — 필요 시 별도 실측 후 추가 권장.
- 지역 데이터 오프라인 캐시(방문 지역 캐시 전략)는 용량·저장 정책 검토가 필요해 별도 과제로 제안.
- m_index.html(종로 3D)은 cdnjs 의존 + PWA 메타 부재로 본 patch 범위 밖(별도 화면).

## 근거 URL

- 지시: https://github.com/barobogi/AI_idea/issues/280 (댓글 7435126893)
- 대상 사이트: https://barobogi.github.io/korea-3d-map-site/ (PC), https://barobogi.github.io/korea-3d-map-site/mobile/app.html (모바일)
- Digital Asset Links·TWA 동작: https://openpwa.net/reference/installation/twa/ , https://developer.chrome.com/docs/android/trusted-web-activity/android-for-web-devs
- Bubblewrap: https://github.com/GoogleChromeLabs/bubblewrap/blob/main/packages/cli/README.md
- PWA 설치 기준·홈 화면 추가: https://openpwa.net/guides/ (Install banners and beforeinstallprompt, iOS Add to Home Screen 항목)
