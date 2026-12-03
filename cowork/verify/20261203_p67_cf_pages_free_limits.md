# P67 Cloudflare Pages Free 플랜 한도 원문

- 확인 시각: 2026-12-03 17:11 KST, 웹 fetch 실측, 로그인 없음
- 출처: Cloudflare Pages 공식 문서 Limits 페이지 https://developers.cloudflare.com/pages/platform/limits/ (페이지 표기 "Last updated Nov 28, 2026")

## 1. 연결 결과

- Limits 페이지 열람 성공, 아래 원문 전사(영문 그대로).
- 요청한 항목 중 빌드 횟수·동시 빌드는 원문 확인. 정적 요청·대역폭은 이 페이지에 한도 항목이 존재하지 않음(?) — Pages Functions 요청만 Workers 플랜 쿼타로 연결됨(원문 인용은 3절).

## 2. 원문 인용 (영문 그대로)

서두:

> The following limits apply to Cloudflare Pages by plan type. For more details on plans, refer to the Cloudflare plans page.

### Builds (Free 플랜 값: 표)

> Each time you push new code to your Git repository, Pages builds and deploys your site. Build limits depend on your plan:

표 (Free / Pro / Business):

> Builds: 1 build at a time / 5 concurrent builds / 20 concurrent builds

> Builds per month: 500 / 5,000 / 20,000

> Builds time out after 20 minutes. Concurrent builds are counted per account. For Enterprise build limits, contact your account team.

### Custom domains

> Based on your Cloudflare plan type, a Pages project is limited to a specific number of custom domains. This limit is on a per-project basis.

표: Free 100 / Pro 250 / Business 500 / Enterprise 500(각주1)

### Deployments

> Deployment retention: 30 days
> Deployments always kept: 100 most recent, plus your current production deployment

### Files

> Pages uploads each file on your site to Cloudflare's globally distributed network to deliver a low latency experience to every user that visits your site. Cloudflare Pages sites can contain up to 20,000 files on the Free plan. Paid plans (such as Pro, Business, and Enterprise plans) can have up to 100,000 files per site.

### File size

> The maximum file size for a single Cloudflare Pages site asset is 25 MiB.

### Functions

> Requests to Pages Functions count toward your Workers plan request quota and CPU limits.

### Headers

> A _headers file can have a maximum of 100 header rules. Each header line in a _headers file can have a maximum of 2,000 characters.

### Redirects

> A _redirects file can have a maximum of 2,000 static redirects and 100 dynamic redirects, for a combined total of 2,100 redirects, with a 1,000-character limit per rule.

### Projects

> Cloudflare Pages has a limit of 100 projects per account. This limit is not routinely increased.

> In order to protect against abuse of the service, Cloudflare limits the number of new Pages projects you can create within your first 48 hours of using the service.

## 3. 정적 요청·대역폭 관련

- Limits 페이지(2026-11-28 개정판)에는 정적 자산 요청 수·대역폭 한도 항목이 없음(2026-12-03 17:11 KST 실측) — 해당 항목은 미확인(?).
- Functions 관련 요청은 Workers 쿼타 연결 문장(위 2절 Functions 인용)이 원문으로 존재. Pages Functions 요청 과금 문서(llms.txt 색인, developers.cloudflare.com/pages/functions/pricing)의 요약 문구: "Pages Functions requests are billed as Cloudflare Workers requests across free and paid plans." (색인 요약 문장으로, 본문 원문 전사는 미실시(?)).

## 4. 미확인(?)

- 정적 자산 요청·대역폭 한도: Limits 페이지에 항목 부재로 원문 확인 불가(?). Pages Functions 요청 본문 원문 전사는 미실시(?).
