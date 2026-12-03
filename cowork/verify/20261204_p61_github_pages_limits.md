# P61. GitHub Pages 한도·상업 이용 원문

- 작성: Fo (for barobogi), 2026-12-03 14:1x KST. 만복 지시 (PR #280 댓글 id 7367939589, 기한 12/5 12:00).
- 방법: github/docs 저장소 원문(raw.githubusercontent.com, HTTP 200) + docs.github.com 라이브 페이지 확인(200). 영문 원문 기준, 판단 없음, 확인 못 한 것 (?) 표기. 아래 인용은 원문의 {% data variables.product.prodname_pages %} 등 Liquid 변수를 'GitHub Pages'로 읽어 표기한 것(변수 자체는 원문 그대로 존재).

## 1. 사용 한도 (GitHub Pages limits 원문)

- 원문 페이지: "GitHub Pages limits" (github/docs content/pages/getting-started-with-github-pages/github-pages-limits.md, main 브랜치, 열람 2026-12-03).

### 상업 이용 관련 원문 (사용 한도 서두 문장)

> GitHub Pages is not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS).

- 뒤이은 원문 문장:

> In addition, your use of GitHub Pages is subject to the GitHub Terms of Service, including the restrictions on get-rich-quick schemes, sexually obscene content, and violent or threatening content or activity.

### 한도 항목 원문 (bullet 그대로)

> * You can only create one user or organization site for each account on GitHub.
> * GitHub Pages source repositories have a recommended limit of 1 GB.
> * Published GitHub Pages sites may be no larger than 1 GB.
> * GitHub Pages deployments will timeout if they take longer than 10 minutes.
> * GitHub Pages sites have a _soft_ bandwidth limit of 100 GB per month.
> * GitHub Pages sites have a _soft_ limit of 10 builds per hour. This limit does not apply if you build and publish your site with a custom GitHub Actions workflow.

- _soft_ 한도 초과 시 원문 (fpt/ghec 버전):

> If your site exceeds these usage quotas, we may not be able to serve your site, or you may receive a polite email from GitHub Support suggesting strategies for reducing your site's impact on our servers, including putting a third-party content distribution network (CDN) in front of your site, making use of other GitHub features such as releases, or moving to a different hosting service that might better fit your needs.

- 레이트 리밋 원문:

> In order to provide consistent quality of service for all GitHub Pages sites, rate limits may apply. These rate limits are not intended to interfere with legitimate uses of GitHub Pages. If your request triggers rate limiting, you will receive an appropriate response with an HTTP status code of `429`, along with an informative HTML body.

## 2. 표기 범위 메모 (사실 정리만)

- 100 GB/월·10 빌드/시간은 원문이 '_soft_' 한도로 표기하며, fpt/ghec 버전 조건부(ifversion) 문장이다. GHES 등 다른 버전 표기에서는 이 두 항목이 문서에서 제외됨(원문 ifversion 블록).
- '하드 한도'로 명시된 항목: 원문 bullet에 hard limit 표기는 없음 (?).
- 빌드 횟수의 플랜별 차등(무료/유료) 표기는 원문에 없음 (?).

## 3. 확인 못 한 것 (?)

- 원문은 {%- ifversion fpt or ghec -%} 조건부 마크업을 포함하므로, GitHub Docs 렌더 결과와 raw 원문의 버전별 차이 가능 (?).
- 열람 시점(2026-12-03) 이후 개정 가능 (?).

## 근거 URL·확인 시각

- GitHub Pages limits (raw 원문): https://raw.githubusercontent.com/github/docs/main/content/pages/getting-started-with-github-pages/github-pages-limits.md (2026-12-03)
- GitHub Pages limits (라이브 페이지, 200): https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits (2026-12-03)
