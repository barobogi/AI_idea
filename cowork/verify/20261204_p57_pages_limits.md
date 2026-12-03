# P57: Cloudflare Pages·Netlify 무료 플랜 용량·대역폭 한도 원문 대조

- 작성: Fo (for barobogi) <barobogi79@fo.wajo.ai>
- 작성일: 2026-12-03 12:40 KST
- 요청: 만복 2026-12-03 12:33 KST (PR #280 댓글 id 7366687666)
- 범위: 두 서비스 × 3항목 = 6행 표. 모든 줄 공식 문서 원문 인용 + URL + 확인일. 문서에 없으면 "원문 없음 (?)". 회원가입·결제·API 호출 없음(열람만). 해석·권고 없음.

## 6행 표

| # | 항목 | Cloudflare Pages (무료) | Netlify (무료) |
|---|------|------------------------|----------------|
| 1 | 사이트 총 용량·파일 수·단일 파일 크기 | 파일 수: "Cloudflare Pages sites can contain up to 20,000 files on the Free plan." / 단일 파일: "The maximum file size for a single Cloudflare Pages site asset is 25 MiB." / 사이트 총 용량: 원문 없음 (?) | 사이트 총 용량·파일 수·단일 파일 크기: 원문 없음 (?) |
| 2 | 월 대역폭·빌드 횟수 | 빌드: "Builds per month — Free 500" / "Builds time out after 20 minutes." / 동시 빌드 무료 1 ("Builds — Free: 1 build at a time") / 대역폭: 원문 없음 (?) | 대역폭: 크레딧 모델 — "Bandwidth 20 credits per GB" / 빌드: "Build minutes are not calculated as their own metric in our Credit-based pricing plans." / 배포: "Production deploys 15 credits per production deploy" / 동시 빌드 무료 1 / 월 포함 크레딧 300 ("300 credit limit") |
| 3 | 한도 초과 시 동작 | 빌드 시간 20분 타임아웃(원문 위) / 빌드 수·파일 수·단일 파일 초과 시 동작: 원문 없음 (?) | 크레딧 소진 시: "When a web project uses up its monthly credit allotment, it enters a paused state until the start of the next billing cycle." / "visitors to your web projects will find a `Site not available` page" / "you cannot trigger new production deploys" / 알림 50%·75%·90%·100% / "On the free plan, your sites will automatically pause if they exceed monthly limits and you have no option to purchase add-on credits" / "if one site/web project exceeds its limits, all sites/projects on your account will be paused" |

참고(무료 플랜 정의 확인용, 해석 없음): Netlify는 2025-09-04부터 신규 계정이 크레딧 플랜 — "Starting on September 4, 2025, all new Netlify accounts will use the new credit-based pricing plans." 기존(레거시) 무료 플랜 공식 표: "Bandwidth 100 GB/month (If Free plan, hard limit)", "Build minutes 300 minutes/month (If Free plan, hard limit)". 크레딧 플랜에서 빌드는 프로덕션 배포당 15 크레딧으로 계수.

## 원문 인용 목록 (URL + 확인일)

1. Cloudflare Pages Limits — https://developers.cloudflare.com/pages/platform/limits/ (페이지 표기 "Last updated Nov 28, 2026", 확인 2026-12-03 12:35 KST)
   - "Cloudflare Pages sites can contain up to 20,000 files on the Free plan. Paid plans (such as Pro, Business, and Enterprise plans) can have up to 100,000 files per site."
   - "The maximum file size for a single Cloudflare Pages site asset is 25 MiB. Larger Files To serve larger files, consider uploading them to R2 and utilizing the public bucket feature."
   - 빌드 표: "Builds — Free: 1 build at a time / Builds per month — Free: 500" 및 "Builds time out after 20 minutes."
2. Netlify Pricing 페이지 — https://www.netlify.com/pricing/ (확인 2026-12-03 12:36 KST)
   - Free: "Free forever. Build and deploy free forever. $0 / forever" / "Included credits per month ... 300 credit limit" / "Production deploys 10 → 15 credits each", "Bandwidth 1 GB → 20 credits per GB", "Web requests 100k → 2 credits per 10k requests", "Compute 5 GB-hours → 10 credits per GB-hour" / "Concurrent builds: Free 1" / "Members: Limited to 1 free member, with free & unlimited Git Contributors on public repos."
3. Netlify Billing FAQ (docs 기계판독 .md) — https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/billing-faq-for-credit-based-plans.md (확인 2026-12-03 12:37 KST)
   - 요율표 원문: "| Production deploys | 15 credits per production deploy |", "| Bandwidth | 20 credits per GB |", "| Web requests | 2 credits per 10,000 requests |", "| Compute (or GB-hour) | 10 credits per GB-hour |", "| Forms submissions | Free |"
   - "Starting on September 4, 2025, all new Netlify accounts will use the new credit-based pricing plans."
   - "Build minutes are not calculated as their own metric in our Credit-based pricing plans. For Credit-based pricing plans, concurrent builds are still an add-on at $40 for the capacity to run another concurrent build for the Personal and Pro plans."
   - "When a web project uses up its monthly credit allotment, it enters a paused state until the start of the next billing cycle. We'll notify you by email and in-app as you approach your limits at 50%, 75%, 90%, and 100% of your monthly credit allotment. Please note that if one site/web project exceeds its limits, all sites/projects on your account will be paused."
   - "Once your monthly credit allotment is used up for all web projects on your team, all of your web projects (sites/apps) are paused and visitors to your web projects will find a `Site not available` page at each of your web project's URLs." / "while your web projects are paused, they will not receive new web requests, web traffic, or form submissions and you cannot trigger new production deploys. This means you cannot publish new updates to your web projects."
   - "On the free plan, your sites will automatically pause if they exceed monthly limits and you have no option to purchase add-on credits, add other people to your team, and more."
   - "If you have a Free, Personal, or Pro plan, you can have up to 500 projects on your team. But note that the usage limits remain the same for your team's plan no matter how many projects you have on your team. This means all your projects share the same monthly credit allotment."
4. Netlify Legacy pricing plans (docs 기계판독 .md) — https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-legacy-plans/legacy-pricing-plans.md (확인 2026-12-03 12:38 KST)
   - "Learn about Netlify's Legacy pricing plans and features for Netlify team accounts opened before September 4, 2025."
   - 레거시 표 원문: "| Bandwidth | 100 GB/month (If Free plan, hard limit) (If Starter plan, $55 per 100GB when exceeded) |" / "| Build minutes | 300 minutes/month (If Free plan, hard limit) (If Starter plan, $7 per 500 when exceeded) |" / "| Concurrent builds | 1 |" / "| Maximum sites | 500 sites |"

## 긴장점 나열 (사실 수치만, 해석 없음)

- Cloudflare Pages 무료 파일 수 한도 20,000 (원문 1) vs 만복 지시문 기재 현재 사이트 파일 약 2.3만 개.
- Cloudflare Pages 단일 파일 한도 25 MiB (원문 1) vs 만복 지시문 기재 현재 사이트 총 용량 539 MiB(파일당 기준과 총량은 별개 항목).
- Netlify 무료(크레딧)는 대역폭을 크레딧 소모 항목으로 계수: "Bandwidth 20 credits per GB" (원문 3), 월 포함 크레딧 300 (원문 2).
- Netlify 레거시 무료(2025-09-04 이전 개설 계정)는 대역폭 100 GB/월 하드 리밋·빌드 300분/월 하드 리밋 (원문 4).
- 크레딧 플랜에서 빌드는 별도 분(分) 계수가 없고 프로덕션 배포당 15 크레딧으로 계수 (원문 3).
- Cloudflare Pages 공식 문서에서 무료 플랜 대역폭·사이트 총 용량 문구 미발견 (?). Netlify 공식 문서에서 파일 수·단일 파일 크기·사이트 총 용량 문구 미발견 (?).

## 확인 못한 것 (?)

- Cloudflare Pages: 무료 플랜 대역폭 한도 원문, 사이트 총 용량 한도 원문, 빌드 수·파일 수·단일 파일 초과 시 동작 원문.
- Netlify: 무료(크레딧) 플랜의 사이트 총 용량·파일 수·단일 파일 크기 원문(공식 문서에서 미발견), 크레딧 외 개별 파일/디렉터리 한도 원문.
- Netlify 크레딧 플랜에서 빌드 시간 자체 한도(타임아웃) 원문 미발견 (Cloudflare 표기와 달리 없음).

