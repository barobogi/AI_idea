# 1204_PO_03: Cloudflare Pages·R2 무료 조건 원문

- 확인일: 2026-12-04 (KST)
- 만복 지시: 2026-12-04 08:28 포 업데이트 (사용자 전달). 상세 지시 원문은 PR #280에 12/4 08:20 기준 미게시 — 제목·기한 기준으로 작성 (?).
- 표준: 원문 인용만, 의견 금지, 확인 못한 것은 (?).
- 원문 취득 방법: developers.cloudflare.com 공식 문서. 페이지의 agent 검색 엔드포인트(.well-known/search)가 문서 내용을 Markdown으로 반환하며, 아래 인용은 그 반환값 그대로다 (HTTP 200).

## 1. Cloudflare Pages — Limits (docs/pages/platform/limits/)

### 1-1. Builds 원문

> Each time you push new code to your Git repository, Pages builds and deploys your site. Build limits depend on your plan:
>
> Builds 1 build at a time (Free) / 5 concurrent builds (Pro) / 20 concurrent builds (Business) — Builds per month 500 (Free) / 5,000 (Pro) / 20,000 (Business)
>
> Builds time out after 20 minutes. Concurrent builds are counted per account. For Enterprise build limits, contact your account team.

- 표에서 Free 플랜 해당 값: 동시 빌드 1, 월 빌드 500.

### 1-2. Files 원문

> Pages uploads each file on your site to Cloudflare's globally distributed network to deliver a low latency experience to every user that visits your site. Cloudflare Pages sites can contain up to 20,000 files on the Free plan.
>
> Paid plans (such as Pro, Business, and Enterprise plans) can have up to 100,000 files per site. To enable this increased limit, set the environment variable PAGES_WRANGLER_MAJOR_VERSION=4 in your Pages project settings.

### 1-3. Projects 원문

> Cloudflare Pages has a limit of 100 projects per account. This limit is not routinely increased.
>
> If you need a higher project limit, use Workers for Platforms.

### 1-4. File size 원문

> The maximum file size for a single Cloudflare Pages site asset is 25 MiB.
>
> :::note[Larger Files] To serve larger files, consider uploading them to R2 and utilizing the public bucket feature. You can also use custom domains, such as static.example.com, for serving these files. :::

### 1-5. Deployments 원문

> Deployment retention 30 days / Deployments always kept 100 most recent, plus your current production deployment
>
> Deployments are kept for 30 days. After 30 days, a deployment is deleted unless: It is one of the project's 100 most recent deployments. Both production and preview deployments count. It is your current production deployment.

### 1-6. Users 원문

> Your Pages site can be managed by an unlimited number of users via the Cloudflare dashboard.

### 1-7. Functions 원문 (한도 문서 + 요금 문서)

> Requests to Pages Functions count toward your Workers plan request quota and CPU limits. Subrequests from a Function to bindings such as KV or Durable Objects do not count as additional Workers requests, though each bound service has its own usage quotas and pricing. Pages supports the Workers Standard usage model.

> Requests to your Pages Functions count towards your quota for the Workers Free plan. For example, you could use 50,000 Functions requests and 50,000 Workers requests to use your full 100,000 daily request usage.

- 문서 본문에 Pages 대역폭(데이터 전송량)에 대한 월 한도 항목은 위 검색 결과 범위에서 확인되지 않았다 (?).

## 2. Cloudflare R2 — Pricing / Free tier (docs/r2/pricing/)

### 2-1. Free tier 원문

> You can use the following amount of storage and operations each month for free.
>
> Storage 10 GB-month / month / Class A Operations 1 million requests / month / Class B Operations 10 million requests / month / Egress (data transfer to Internet) Free
>
> :::caution The free tier only applies to Standard storage, and does not apply to Infrequent Access storage. :::

### 2-2. 과금 구조 원문 (Free tier 문서 앞부분)

> R2 charges based on the total volume of data stored, along with two classes of operations on that data:
>
> Class A operations which are more expensive and tend to mutate state. Class B operations which tend to read existing state.
>
> For the Infrequent Access storage class, data retrieval fees apply. There are no charges for egress bandwidth for any storage class.
>
> All included usage is on a monthly basis.

### 2-3. Free operations 원문

> Free operations include DeleteObject, DeleteBucket and AbortMultipartUpload.

## 확인 못한 것 (?)

- 만복 상세 지시 원문 미게시 — 제목·기한 기준 작성.
- Pages 대역폭 무료 월 한도: 검색 반환 범위(48개 결과 섹션 중 Pages 관련 12개 전사)에 대역폭 한도 문항이 없었다. Cloudflare Pages는 무료 플랜에서 정적 자산 요청에 대한 대역폭 한도를 문서로 두지 않는 것이 일반적으로 알려져 있으나, 본 문서에서는 그 사실을 단정하지 않는다.
- 본 문서는 developers.cloudflare.com 문서 페이지 원문이며, Cloudflare Self-Serve Subscription Agreement(약관 본문) 원문은 별도 문서다. 무료 조건 관련 약관 조항 원문이 필요하면 별도 실측으로 추가한다.
- R2 무료 등급은 2026-12-04 문서 기준이며, 요금표 변경 이력은 문서에서 확인하지 않았다.
