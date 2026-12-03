# 1204_PO_04: Netlify·Vercel·Firebase 무료 조건 원문

- 확인일: 2026-12-04 (KST)
- 만복 지시: 2026-12-04 08:28 포 업데이트 (사용자 전달). 상세 지시 원문은 PR #280에 12/4 08:20 기준 미게시 — 제목·기한 기준으로 작성 (?).
- 표준: 원문 인용만, 의견 금지, 확인 못한 것은 (?).
- 원문 취득 방법: Netlify 공식 문서(docs.netlify.com, Markdown 버전 직접 취득), Vercel 공식 문서(vercel.com/docs/plans/hobby Markdown 버전), Firebase 공식 요금 페이지(firebase.google.com/pricing HTML 원문). 모두 HTTP 200 라이브 열람.

## 1. Netlify (docs.netlify.com)

### 1-1. Credit-based Free plan 원문 (credit-based-pricing-plans.md)

> Starting on September 4, 2025, all new Netlify accounts will use the new credit-based pricing plans. If you've created your Netlify account with a Free, Starter, or Pro plan before September 4, 2025, then your pricing plan is now considered a Legacy pricing plan.

> Switching to Credit-based plans is irreversible: You cannot revert to a Legacy plan from a Credit-based plan. This change is permanent.

> ## Free plan
> The Free plan includes 300 credits/month with a hard limit and no auto recharge option.
>
> You'll never be charged for the Free plan, so it's ideal for smaller experiments that don't need a lot of resources, security, or monitoring. It includes core building blocks like deploying from AI, Git, or API, unlimited deploy previews, Agent Runners, Netlify Database and Blob storage, and global CDN delivery.

### 1-2. Credit-based Limits 표 원문 (같은 문서, Free 열만)

> | Concurrent builds* | Limited to 1 concurrent build. |
> | Project count limit | 500 projects |
> | Team Owner count | Only 1 Team Owner |
>
> *Note that a concurrent build is a build that can run simultaneously with other builds. 1 concurrent build means that you can only run one build at a time for your entire Netlify team.

### 1-3. Credit-based Traffic & Delivery 요율 원문 (같은 문서)

> | Web Requests | 10,000 requests | 2 credits | All traffic to your site, includes edge functions |
> | Web Bandwidth | 1 GB transferred | 20 credits | Data delivery to your visitors worldwide |
> | Database Bandwidth | 1 GB transferred | 20 credits | Data transferred to and from your Netlify Database |
>
> | Production Deployments | 1 deployment | 15 credits | Publishing your web project live to your production branch. |

- Credit-based Free 플랜에는 GB 단위 대역폭 허용량이 문서에 별도 표기되어 있지 않다. 크레딧(월 300)이 유일한 한도다.

### 1-4. Legacy pricing plans 원문 (legacy-pricing-plans.md)

> | Bandwidth | 100 GB/month (If Free plan, hard limit) (If Starter plan, $55 per 100GB when exceeded) |
> | Build minutes | 300 minutes/month (If Free plan, hard limit) (If Starter plan, $7 per 500 when exceeded) |
> | Serverless Functions | 125k invocations per site/month |
> | Edge Functions | 1M invocations/month |

- 위 표는 2025-09-04 이전 개설 계정용 Legacy plan이다. 신규 계정은 1-1~1-3의 Credit-based plan이 적용된다.

## 2. Vercel (vercel.com/docs/plans/hobby, last_updated 2026-11-12)

### 2-1. Hobby plan 원문

> # Vercel Hobby Plan
>
> The Hobby plan is **free** and includes a generous set of features on a **per month** basis:

### 2-2. Hobby Included Usage 표 원문 (호스팅 관련 행만 전체 취지, 값 그대로)

> | Fast Data Transfer | First 100 GB |
> | Fast Origin Transfer | First 10 GB |
> | CDN Requests | First 1,000,000 |
> | Active CPU | 4 CPU-hrs |
> | Provisioned Memory | 360 GB-hrs |
> | Function Invocations | First 1,000,000 |
> | Image Transformations | First 5,000 |
> | Image Cache Reads | First 300,000 |
> | Image Cache Writes | First 100,000 |
> | Web Analytics Events | 50,000 events / month included |

### 2-3. 일반 한도 원문 (vercel.com/docs/limits, last_updated 2026-09-16)

> | Projects | 200 (Hobby) |
> | Deployments Created per Day | 100 (Hobby) |

- Hobby 플랜의 비상업적 사용 제한 문구는 위 두 공식 문서 페이지의 전사 범위에서 확인되지 않았다 (?). Vercel 약관(동의서) 본문에 별도 근거가 있는지는 별도 실측이 필요하다.

## 3. Firebase (firebase.google.com/pricing, 라이브 HTML 원문)

### 3-1. Spark(무료) 플랜 Hosting 행 원문

> Hosting Storage 10 GB / Data transfer 360 MB/day / Custom domain & SSL check / Multiple sites per project check

### 3-2. Blaze(종량) 표의 Hosting 행 원문 (같은 페이지, 대조용)

> Hosting Storage No-cost up to 10 GB Then $0.026/GB / Data transfer No-cost up to 360 MB/day Then $0.15/GB / Custom domain & SSL check / Multiple sites per project check

- Firebase 요금 페이지는 Hosting 데이터 전송 무료 한도를 360 MB/day로 표기한다. 참고: 일부 제3자 문서는 이를 "약 10 GB/month"로 환산해 소개하지만, 본 문서는 요금 페이지 원문 표기(360 MB/day)만 기록한다.
- Firebase Hosting 문서 측 별도 한도 페이지는 https://firebase.google.com/docs/hosting/usage-limits 가 404로 열리지 않았다 (?).

## 확인 못한 것 (?)

- 만복 상세 지시 원문 미게시 — 제목·기한 기준 작성.
- Vercel Hobby 비상업 제한 문구 미확인(위 2-3).
- 각 플랜의 약관 본문(Self-Serve Subscription Agreement 등)은 이 문서 범위 밖. 무료 조건 관련 약관 조항 원문이 필요하면 별도 실측으로 추가한다.
- 요금·한도 수치는 2026-12-04 열람 시점 기준. 각사 변경 이력은 문서에서 확인하지 않았다.
