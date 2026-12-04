# 1204_PO_09: PWA '설치 가능' 요건 원문 (Chrome/Android + iOS Safari)

- 담당: Fo (포) | 접수: 2026-12-04 13:50 KST (만복, PR #280 댓글 id 7401333879) | 기한: 2026-12-09 00:00 KST
- 원문 열람·전사일: 2026-12-04 (KST)
- 방법: 각 공식 문서 페이지를 HTTP로 직접 열람해 해당 단락을 원문 그대로 전사. 요약·판단 없음. 못 본 것은 (?) 표기.

## 1. Chrome/Android — 공식 문서

**출처:** web.dev "What does it take to be installable?" (Google PWA 공식 문서)
URL: https://web.dev/install-criteria/
페이지 표기: "Last updated 2024-09-19 UTC" | 확인일 2026-12-04 (HTTP 200, 125,291 bytes)

**원문 전사 — "Install criteria" 단락:**

> In Chrome, your Progressive Web App must meet the following criteria before it will fire the `beforeinstallprompt` event and show the in-browser install promotion:
>
> - The web app is not already installed.
> - Meets the user engagement heuristics:
>   - The user needs to have clicked or tapped on the page at least once, at any time, even during a previous page load.
>   - The user needs to have spent at least 30 seconds viewing the page, at any time.
> - Be served over HTTPS.
> - Includes a web app manifest that includes:
>   - `short_name` or `name`
>   - `icons` - must include a 192px and a 512px icon
>   - `start_url`
>   - `display` - must be one of `fullscreen`, `standalone`, `minimal-ui`, or `window-controls-overlay`
>   - `prefer_related_applications` must not be present, or be `false`

**원문 전사 — 같은 페이지의 보충 문장:**

> Note: Users can install your web app even if it doesn't meet the PWA installability criteria listed below. Learn more about How Chrome helps users install the apps they value.

> In addition, when the criteria is met, many browsers will fire a `beforeinstallprompt` event, allowing you to provide a custom in-app UX that will trigger the install flow within your app.

> Note: On Android, if the web app manifest includes `related_applications` and `"prefer_related_applications": true`, the user is directed to the Google Play store and prompted to install the specified Android app instead.

(같은 페이지는 Edge/Firefox의 PWA 요건 문서로의 링크를 제공: "Other browsers have similar criteria for installation, though there may be minor differences. Check the respective sites for full details: Edge PWA Requirements / Firefox PWA Requirements")

## 2. iOS Safari — 공식 문서

### 2-1. Apple 공식 문서 "Configuring Web Applications" (Safari Web Content Guide, Documentation Archive)

URL: https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html
확인일 2026-12-04 (HTTP 200, 20,425 bytes)

**원문 전사 — 서두:**

> A web application is designed to look and behave in a way similar to a native application—for example, it is scaled to fit the entire screen on iOS. You can tailor your web application for Safari on iOS even further, by making it appear like a native application when the user adds it to the Home screen. You do this by using settings for iOS that are ignored by other platforms. For example, you can specify an icon for your web application used to represent it when added to the Home screen on iOS... These are all optional settings that when added to your web content are ignored by other platforms.

**원문 전사 — 홈 화면 아이콘(Web Clip):**

> To specify an icon for the entire website (every page on the website), place an icon file in PNG format in the root document folder called apple-touch-icon.png
> To specify an icon for a single webpage or replace the website icon with a webpage-specific icon, add a link element to the webpage, as in: `<link rel="apple-touch-icon" href="/custom_icon.png">`

**원문 전사 — 스탠드얼론 모드:**

> Set the `apple-mobile-web-app-capable` meta tag to yes to turn on standalone mode. For example, the following HTML displays web content using standalone mode. `<meta name="apple-mobile-web-app-capable" content="yes">`

**원문 전사 — 시작 화면 이미지·실행 아이콘 제목:**

> On iOS, similar to native applications, you can specify a launch screen image that is displayed while your web application launches. This is especially useful when your web application is offline. By default, a screenshot of the web application the last time it was launched is used. To set another startup image, add a link element to the webpage, as in: `<link rel="apple-touch-startup-image" href="/launch.png">`

> On iOS, you can specify a web application title for the launch icon. By default, the `<title>` tag is used. To set a different title, add a meta tag to the webpage, as in: `<meta name="apple-mobile-web-app-title" content="AppTitle">`

### 2-2. Apple 공식 문서 "Safari 17 Release Notes"

URL: https://developer.apple.com/documentation/safari-release-notes/safari-17-release-notes
확인일 2026-12-04 (HTTP 200, Markdown 버전 35,968 bytes)

**원문 전사 — "Web apps" 단락:**

> #### New Features
> - Added support for web apps on macOS Sonoma. Add any website to the Dock from the File menu or Share Sheet to get to them even faster. Web apps open in their own window, and integrate with system features like Stage Manager, Screen Time, Notifications, and Focus. (68606770)
> - Added support for Notification alert sounds. (107424158)

## 3. 확인 못한 것 (?)

- iOS Safari 측에서 Chrome의 '설치 가능 판정 기준'(`beforeinstallprompt` 발동 조건 등)에 정확히 대응하는 공식 '설치 가능' 기준 문서를 Apple 개발자 문서에서 못 찾음 (?). 위 2-1 문서는 홈 화면 추가 시의 '선택적' 설정을 다루며, 추가 자체의 요건 조건을 규정한 Apple 공식 문구는 이번 열람 범위에서 미확보 (?).
- web.dev 페이지는 "Last updated 2024-09-19 UTC" 표기이며, developer.chrome.com 측에서 동일 내용의 현재 위치 문서를 직접 열람하진 못함 (해당 경로 몇 곳은 HTTP 404) (?).
