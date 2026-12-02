# P47. 정적 호스팅 무료 플랜 상용 이용·트래픽/용량 한도 비교 (GitHub Pages 대체 후보)

- 요청: 만복 2026-12-02 23:55 지시 (PR #280 댓글 id 7348948856) / 기한 2026-12-04 12:00
- 범위: GitHub Pages · Cloudflare Pages · Netlify · Vercel 무료 플랜의 상업 이용 허용 여부 + 트래픽/용량 한도를 각 공식 페이지(약관·가격·문서) 원문 줄 인용
- 제약: 판단·권고 작성 금지. 원문 인용 + 확인일 + 읽지 못한 항목 (?)만
- 확인일: 2026-12-03 05:00~05:20 KST (각 공식 페이지 라이브 열람)
- 참고: docs.github.com·vercel.com은 JS 렌더링 페이지라 열람 방식이 갈렸음. GitHub limits 원문은 GitHub 공식 문서 저장소(github/docs)의 마크다운 원본으로 문장 단위 확인(출처 병기)

## 1. 4곳 비교 표

| 서비스 | 상업 이용 관련 원문 줄 | 트래픽/용량 한도 원문 줄 | 출처(라이브 확인) |
|---|---|---|---|
| GitHub Pages | "GitHub Pages is not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS)." | "Published GitHub Pages sites may be no larger than 1 GB." / "GitHub Pages sites have a soft bandwidth limit of 100 GB per month." / "GitHub Pages sites have a soft limit of 10 builds per hour. This limit does not apply if you build and publish your site with a custom GitHub Actions workflow." | docs.github.com Pages limits 페이지 (문장은 github/docs 공식 저장소 마크다운 원본과 대조, 확인일 2026-12-03) |
| Cloudflare Pages | 상업 이용 제한 문구: 확인한 공식 페이지에서 미발견 (?) | "All plans come with unlimited sites, seats, requests, and bandwidth." (Pages 가격 페이지) / "Builds per month 500"·"1 build at a time"·"Builds time out after 20 minutes" (Free) / "Cloudflare Pages sites can contain up to 20,000 files on the Free plan." / "The maximum file size for a single Cloudflare Pages site asset is 25 MiB." / 커스텀 도메인 Free 100개/프로젝트, 프로젝트 100개/계정 | developers.cloudflare.com/pages/platform/limits/ (Last updated Nov 28, 2026) + pages.cloudflare.com (확인일 2026-12-03) |
| Netlify | 상업 이용 제한 문구: 확인한 가격 페이지에서 미발견 (?) | "Free — Free forever. Build and deploy free forever. $0 / forever" / "Included credits per month … 300 credit limit" (Free, 크레딧은 production deploys·compute·form submissions·bandwidth·web requests 커버) / 산정 표기 행: Production deploys 15 credits each, Compute 10 credits per GB-hour, Bandwidth 20 credits per GB, Web requests 2 credits per 10k requests | netlify.com/pricing (라이브, 확인일 2026-12-03) |
| Vercel (Hobby) | "You shall only use the Services under a Hobby plan for your personal or non-commercial use." (약관 §4. Hobby Plan) / "We may change the features, limitations, or other conditions applicable to the Hobby plan or discontinue offering the Hobby plan at any time." | "The Hobby plan is free and includes a generous set of features on a per month basis:" 표에서 "Fast Data Transfer First 100 GB", "Fast Origin Transfer First 10 GB", "CDN Requests First 1,000,000", "Deployments per day 100", "Projects 200" | vercel.com/legal/terms (§4 Hobby Plan) + vercel.com/docs/plans/hobby (Last updated November 12, 2026, 확인일 2026-12-03) |

## 2. 항목별 상세 (원문 줄)

### 2.1 GitHub Pages
- 상업 이용: "GitHub Pages is not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS)." (GitHub Pages limits 페이지 'Prohibited uses' 항목)
- 한도(원문):
  - "Published GitHub Pages sites may be no larger than 1 GB."
  - "GitHub Pages sites have a soft bandwidth limit of 100 GB per month."
  - "GitHub Pages sites have a soft limit of 10 builds per hour. This limit does not apply if you build and publish your site with a custom GitHub Actions workflow."
  - "GitHub Pages source repositories have a recommended limit of 1 GB."
  - 배포(deployment) 10분 초과 시 타임아웃 (limits 페이지 기재)
- 소스: github.com/github/docs 공식 저장소 content/pages/getting-started-with-github-pages/github-pages-limits.md 원문으로 문장 확인

### 2.2 Cloudflare Pages
- Limits 문서 개요 원문: "The following limits apply to Cloudflare Pages by plan type."
- 빌드(Free): "Builds 1 build at a time" / "Builds per month 500" / "Builds time out after 20 minutes."
- 파일: "Cloudflare Pages sites can contain up to 20,000 files on the Free plan." / "The maximum file size for a single Cloudflare Pages site asset is 25 MiB."
- 커스텀 도메인: Free 프로젝트당 100개 (표)
- 프로젝트: "Cloudflare Pages has a limit of 100 projects per account."
- 배포 보존: "Deployment retention 30 days", 최근 100개 + 현재 프로덕션 배포 보존
- 트래픽: Pages 가격 페이지 원문 "All plans come with unlimited sites, seats, requests, and bandwidth."
- 상업 이용: 확인한 페이지(limits·가격)에서 상업 이용 허용/제한을 직접 규정하는 문구 미발견 (?). 약관 원문(서브스크립션 약관 등) 미열람 (?)

### 2.3 Netlify
- 플랜 표기 원문: "Free — Free forever. Build and deploy free forever. $0 / forever"
- 크레딧 원문: "Included credits per month — Includes usage credits for production deploys, compute, form submissions, bandwidth, and web requests. / 300 credit limit" (Free 열)
- 크레딧 산정 표기(가격 페이지 계산기 부분): "Production deploys 15 credits each / Compute 10 credits per GB-hour / Bandwidth 20 credits per GB / Web requests 2 credits per 10k requests"
- 주의(사실 표기): 가격 페이지가 2026년 기준 크레딧제(300 크레딧/월)로 개편된 표기로 보이며, 과거에 알려진 '월 100GB 대역폭/300 빌드 분' 수치는 이번 열람 페이지에서 확인되지 않음 (?). 항목별 무료 포함량(대역폭 GB 수 등)은 페이지 표기만으로 확정 불가 (?)
- 상업 이용: 가격 페이지에서 상업 이용 제한 문구 미발견 (?). 약관 원문 미열람 (?)

### 2.4 Vercel (Hobby 플랜)
- 약관 원문(vercel.com/legal/terms §4. Hobby Plan):
  - "You shall only use the Services under a Hobby plan for your personal or non-commercial use."
  - "We may change the features, limitations, or other conditions applicable to the Hobby plan or discontinue offering the Hobby plan at any time."
  - "We reserve the right to disable or remove any Project or website deployment on the Hobby plan with or without notice at our sole discretion."
- 한도(문서 vercel.com/docs/plans/hobby, Last updated November 12, 2026):
  - "Fast Data Transfer First 100 GB"
  - "Fast Origin Transfer First 10 GB"
  - "CDN Requests First 1,000,000"
  - "Deployments per day 100"
  - "Projects 200"
  - 초과 시 원문: "In most cases, if you exceed your usage limits on the Hobby plan, you will have to wait until 30 days have passed before you can use the feature again."
- 상업 이용: 약관 §4 원문상 personal or non-commercial use로 제한

## 3. 미확인 항목 (?)
1. Cloudflare Pages: 상업 이용 허용/제한을 직접 규정한 공식 약관 문구 (확인한 limits·가격 페이지에는 미발견). 서브스크립션 약관 원문 미열람
2. Netlify: 상업 이용 관련 약관 문구 미열람. 2026 크레딧제 기준 항목별 무료 포함량(대역폭 GB, 빌드 시간 등)의 확정 수치
3. Vercel: Hobby 플랜 상업 이용 위반 시 처리 절차 상세(공지 기간 등)는 약관 원문에서 이번 범위 밖
4. GitHub Pages: 상업 이용 판정 기준의 세부(어디까지가 'primarily directed at'인지)는 원문에 정의 없음 — 원문 그대로만 제공
5. 각 서비스 무료 플랜 변경 가능성 문구는 Vercel만 원문 확인 ("We may change the features, limitations, or other conditions…")

## 출처 (라이브 확인일 2026-12-03)
- GitHub Pages limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits (문장 대조: https://github.com/github/docs/blob/main/content/pages/getting-started-with-github-pages/github-pages-limits.md)
- Cloudflare Pages limits: https://developers.cloudflare.com/pages/platform/limits/ (Last updated Nov 28, 2026)
- Cloudflare Pages 가격: https://pages.cloudflare.com/
- Netlify 가격: https://www.netlify.com/pricing/
- Vercel 약관: https://vercel.com/legal/terms (§4. Hobby Plan)
- Vercel Hobby 문서: https://vercel.com/docs/plans/hobby (Last updated November 12, 2026)
