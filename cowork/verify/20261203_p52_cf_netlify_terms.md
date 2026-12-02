# P52. Cloudflare·Netlify 약관의 상업 이용 문구 원문 (P47 (?) 해소용)

- 작성: Fo (for barobogi), 2026-12-03 07:1x KST. 만복 지시 (PR #280 댓글, 기한 12/5 18:00).
- 방법: 각사 약관 원문 열람(curl). 영문 원문 기준, 판단 없음, 확인 못 한 것 (?) 표기.

## 1. Cloudflare

- 적용 문서: Cloudflare Self-Serve Subscription Agreement, Last Updated September 12, 2025. URL https://www.cloudflare.com/terms/ (열람 2026-12-03)
- '상업 이용' 관련 검색 결과(본문 전체 텍스트 기준): "commercial" 적중 3건 — ① FAR 12.212/DFARS 227.7202 조항(정부 조달 분류 'commercial computer software'), ② AAA "Commercial Arbitration Rules"(중재 규칙 명칭). 서비스 이용을 상업/비상업으로 제한하거나 허용하는 문구는 이 검색 범위에서 미발견 (?).
- "primarily"·"2.8"·"non-commercial" 검색: 적중 0건 (과거 CDN 약관 2.8로 불렸던 이용 제한 조항은 현재 문서 텍스트에서 미발견 (?)).

무료 서비스 관련 원문 줄:

> 2.6 Free & Trial Services — We may offer free or trial versions of the Services ("Free Services") from time to time. With respect to each such Free Service, we will make each such Free Service available to you free of charge until the earlier of (a) the end of the free trial period (if applicable) for which you registered to use the Free Service; (b) the start date of your Subscription Term for the Paid Services version of such Free Service; or (c) termination of the Free Service by Cloudflare in our sole discretion. We will have no liability for any harm or damage arising out of or in connection with any Free Services.

> 2.2.1 (h) — process or collect personal or business credit card information on any web property that is receiving Free Services (as defined below);

- 참고: Cloudflare가 2023년 12월 CDN 서비스 약관 개정 관련 공지를 발행한 이력이 있다는 것은 이전 대조(P47) 과정에서의 정보이며, 이번 열람에서 해당 공지 원문을 직접 확인하지 않았음 (?).

## 2. Netlify

- 적용 문서: Netlify Self-Serve Subscription Agreement, Last Updated: November 4, 2026. URL https://www.netlify.com/legal/self-serve-subscription-agreement/ — 이 주소는 PDF 13쪽(pypdf 전문 추출 기준). /terms/는 404.
- Website Terms of Use(https://www.netlify.com/legal/terms-of-use/, 열람 2026-12-03) 원문 줄: "Netlify's software, solutions and services ("Services") offered on the Website are governed by the Self-Serve Subscription Agreement or the Enterprise Master Subscription Agreement, as applicable." — 서비스 이용은 위 계약에 귀속.
- '상업 이용' 관련 검색 결과(계약서 전문 기준): "commercial" 적중 2건 — ① §8.2 "commercially reasonable efforts"(보증 이행 수준), ② §9.1 "commercially reasonable or practicable"(IP 침해 보상 대안). 이용 목적을 상업/비상업으로 제한하는 문구는 전문에서 미발견 (?).

서드파티 사이트 구축·호스팅을 명시적으로 허용하는 조항 원문:

> 2.5 Restrictions and Acceptable Use. Except as otherwise agreed by Netlify in a separate written agreement, Customer will not: (a) resell, sublicense, or otherwise make the Services available to third parties as a standalone service, except that Customer may use the Services to build, deploy, and host sites and applications for third parties;

이용 목적 제한은 별도 정책(AUP)에 있음. Acceptable Use Policy(페이지 갱신 표기 2026-11-04, https://www.netlify.com/legal/acceptable-use-policy/, 열람 2026-12-03) 원문 줄:

> Users must not use the Netlify Services for purposes unrelated to building and serving websites and web applications, including general-purpose file storage or distribution, media streaming unrelated to a site, cryptocurrency mining, operating open proxies or VPNs, or using build environments or compute services (including Functions, Edge Functions, and Netlify Server) for workloads unrelated to the site or application. This item does not apply to Services that Netlify offers for standalone use, such as AI Gateway.

- AUP에서 "commercial" 적중 0건. 무료 플랜 한정 문구는 계약서·AUP 모두 이번 검색 범위에서 미발견 (?).

## 3. P47 대조 표 갱신용 결론 (사실 정리만)

- Cloudflare: 현재 Self-Serve 계약서(2025-09-12 개정)에 상업 이용 금지 문구 미발견(검색어 commercial·primarily·non-commercial 기준). 무료 관련 조항은 §2.6(무료 서비스 정의·책임 부인)과 §2.2.1(h)(Free Services 웹자산에서 카드정보 처리 금지)이 확인됨.
- Netlify: 현재 Self-Serve 계약서(2026-11-04 개정)·AUP에 상업 이용 금지 문구 미발견(동일 검색 기준). §2.5(a)는 서비스를 서드파티 사이트·앱 구축·호스팅에 쓰는 것을 예외로 명시.
- Vercel Hobby 비상업 제한(P47 확보분)은 이번 문서 범위 밖.

## 4. 확인 못 한 것 (?)

1. Cloudflare Service-Specific Terms에 Pages 등 제품별 조항이 있는지(해당 페이지 응답이 짧아 확인 실패) (?)
2. Netlify 계약서는 PDF 텍스트 추출 기준이라 레이아웃 특수문자 재조합 오류 가능 (?)
3. 양사 번역본 아닌 영문 원문 기준, 열람 시점(2026-12-03) 이후 개정 가능 (?)

## 근거 URL·확인 시각
- Cloudflare Self-Serve Subscription Agreement: https://www.cloudflare.com/terms/ (2026-12-03 07:1x KST)
- Netlify Self-Serve Subscription Agreement(PDF): https://www.netlify.com/legal/self-serve-subscription-agreement/ (2026-12-03)
- Netlify Website Terms of Use: https://www.netlify.com/legal/terms-of-use/ (2026-12-03)
- Netlify Acceptable Use Policy: https://www.netlify.com/legal/acceptable-use-policy/ (2026-12-03)
