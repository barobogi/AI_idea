# 1204_PO_10: Google Play 개인 개발자 계정 비공개 테스트 요건 + TWA 패키징 요건 원문

- 담당: Fo (포) | 접수: 2026-12-04 13:50 KST (만복, PR #280 댓글 id 7401333879) | 기한: 2026-12-09 06:00 KST
- 원문 열람·전사일: 2026-12-04 (KST)
- 방법: 각 공식 문서 페이지를 HTTP로 직접 열람해 해당 단락을 원문 그대로 전사. 요약·판단 없음. 못 본 것은 (?) 표기.

## 1. Google Play — 개인 개발자 계정 비공개 테스트 요건

**출처:** Google Play Console Help "App testing requirements for new personal developer accounts"
URL: https://support.google.com/googleplay/android-developer/answer/14151465?hl=en
확인일 2026-12-04 (HTTP 200, 1,674,771 bytes)

**원문 전사 — 적용 대상·서두:**

> This article provides developers with personal Google Play Console accounts created after November 13, 2023, with an overview of required testing workflows, available testing tracks, and guidance for applying for production access. Before you can make your app publicly available to users on Google Play, you must fulfill minimum testing requirements and complete your app setup in Play Console.

**원문 전사 — "Closed testing" 트랙 설명:**

> Closed testing: With closed testing, you can share your app with a targeted group of users that you control. This allows you to fix issues and ensure that your app complies with Google Play policy before launch. You must run a closed test before applying to publish your app to production. At least 12 testers must be opted in to your closed test when you apply for production access, and they must have been opted in continuously for the preceding 14 days. You can start a closed test after completing your app setup.

**원문 전사 — "Production" 트랙 설명:**

> Production: Makes your app available to users on Google Play. Before applying for production access, you must run a closed test that meets Google Play criteria. When applying, you must answer questions about your closed test. At least 12 testers must be opted in to your closed test continuously for the preceding 14 days when you apply for production access.

**원문 전사 — 트랙별 요건 표("Summary of testing requirements per track")의 해당 행:**

> Internal testing — Requirements to access track: None.
> Closed testing — Requirements to access track: Complete app setup.
> Open testing — Requirements to access track: Gain access to production.
> Production — Requirements to access track: Run a closed test with at least 12 opted-in testers continuously for 14 days. Once criteria are met, apply for production access in Play Console by answering some questions about your testing, your app, and its production readiness.

**원문 전사 — 테스터 안내 관련 문구:**

> Important: Inform your testers that they need to remain opted in to your closed test continuously for at least 14 days.

## 2. TWA (Trusted Web Activity) 패키징 — 공식 문서

**출처:** developer.chrome.com "Trusted Web Activity" (Web on Android 문서)
URL: https://developer.chrome.com/docs/android/trusted-web-activity/
페이지 표기: "Last updated 2020-02-04 UTC" | 확인일 2026-12-04 (HTTP 200, 120,246 bytes)

**원문 전사 — TWA 정의·핵심 요건:**

> Trusted Web Activity is a new way to open your web-app content such as your Progressive Web App (PWA) from your Android app using a protocol based on Custom Tabs.

> Note: Trusted Web Activity is available in Chrome on Android, version 72 and above.

> Content in a Trusted Web activity is trusted -- the app and the site it opens are expected to come from the same developer. (This is verified using Digital Asset Links.)

> The content rendered in a Trusted Web Activity comes from the web: they're rendered by the user's browser, in exactly the same way as a user would see it in their browser except they are run fullscreen. Web content should be accessible and useful in the browser first.

> The host app doesn't have direct access to web content in a Trusted Web Activity or any other kind of web state, like cookies and localStorage. Nevertheless, you can coordinate with the web content by passing data to and from the page in URLs (e.g. through query parameters and intent URIs.)

**원문 전사 — 품질 요건(Add to Home Screen 요건) 관련 문구:**

> To make it easier to test, there are currently no qualifications for content opened in the preview of Trusted Web activities. You can expect, however, that Trusted Web activities will need to meet the same Add to Home Screen requirements. You can audit your site for these requirements using the Lighthouse "user can be prompted to Add to Home screen" audit.

**원문 전사 — 도구·폴백 관련 문구:**

> Today, if the user's version of Chrome doesn't support Trusted Web activities, Chrome will fall back to a simple toolbar using a Custom Tab. It is also possible for other browsers to implement the same protocol that Trusted Web activities use. While the host app has the final say on what browser gets opened, we recommend the same policy as for Custom Tabs: use the user's default browser, so long as that browser provides the required capabilities.

(같은 문서는 시작용 리소스로 android-browser-helper 라이브러리, Bubblewrap(Node.js CLI)을 안내: "Bubblewrap, a NodeJs library / CLI to generate and build Trusted Web Activity projects")

## 3. 확인 못한 것 (?)

- Digital Asset Links 검증의 세부 절차(assetlinks.json 배치 위치 등)와 Bubblewrap 패키징 세부는 이번 열람 범위를 넘어가 위 개요 문서에서 미전사 (?) — 해당 내용은 같은 문서의 "Get started/Integration guide" 하위 페이지에 위치한 것으로 표기만 확인.
- Play Console 도움말 페이지는 동적으로 로드되어 HTML 용량이 큼(1.67MB). 본문 단락 전사는 페이지에서 읽힌 텍스트 기준이며, 스크린샷이 아닌 텍스트 추출이라 레이아웃 일부(표 형식)는 단순화됨 (?).
