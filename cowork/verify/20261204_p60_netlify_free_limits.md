# P60. Netlify 무료 플랜 한도 3종 원문 (P57 후속)

- 작성: Fo (for barobogi), 2026-12-03 14:1x KST. 만복 지시 (PR #280 댓글 id 7367939589, 기한 12/5 09:00).
- 방법: Netlify 공식 문서 원문 열람(HTTP 200, docs.netlify.com .md 원문). 영문 원문 기준, 판단 없음, 확인 못 한 것 (?) 표기. 상업 이용 항목은 P52(2026-12-03 07:1x KST 확보) 원문을 재인용.

## 1. 파일 수

- Deploy overview (docs.netlify.com, 열람 2026-12-03) 원문:

> While Netlify doesn't have a limit on the number of files per deploy, we do have a limit of 54,000 files per directory. If any directory within your publish directory has more than 54,000 files, your deploys will fail.

- 같은 페이지 배포 방식 표 범위 확인: 54,000/디렉터리는 배포 방식 표 직후 'Files per directory limit' Caution 섹션의 문장이며, 플랜별(무료/유료) 차등 표기는 이 페이지 원문에 없음 (?).
- Netlify API 문서 (열람 2026-12-03) ZIP 업로드 한도 원문:

> You can deploy using a ZIP file but note there's a limit of 25,000 files per zip extraction for a site. For the same site, you always need to upload a single zip with all the files.

## 2. 월 대역폭/크레딧

### 2-1. 크레딧 모델 (2025-09-04부터 신규 계정)

- Billing FAQ (열람 2026-12-03) 원문:

> Starting on September 4, 2025, all new Netlify accounts will use the new credit-based pricing plans.

- How credits work (열람 2026-12-03) 월 배분 표 원문:

> | Free | Personal | Pro |
> |------|----------|-----|
> | 300 credits/month  | 1,000 credits/month | Starts at 3,000 credits/month with more options|
> | Hard limit | Option to purchase more credits | Option to purchase more credits |

- 크레딧 소진 시 동작 원문 (같은 페이지):

> Once your credit balance is completely used up, all of your web projects (sites/apps) are paused and visitors to your web projects will find a `Site not available` page at each of your web project's URLs.

- 크레딧 소진률 표 원문 (Billing FAQ, 열람 2026-12-03):

> | Production deploys | 15 credits per production deploy |
> | Compute (or GB-hour) | 10 credits per GB-hour |
> | Bandwidth | 20 credits per GB |
> | Web requests | 2 credits per 10,000 requests |
> | Forms submissions | Free |

### 2-2. 레거시 무료 플랜 hard limit (2025-09-04 이전 계정)

- Legacy pricing plans (docs.netlify.com, 열람 2026-12-03) 표 원문 (Free & Starter Legacy plans 열):

> | Bandwidth | 100 GB/month (If Free plan, hard limit) (If Starter plan, $55 per 100GB when exceeded) |
> | Build minutes | 300 minutes/month (If Free plan, hard limit) (If Starter plan, $7 per 500 when exceeded) |
> | Members | Limited to 1 free member, with free & unlimited Git Contributors |
> | Maximum sites | 500 sites |

- 원문 표의 `<br />` 줄바꿈 마크업은 위 인용에서 괄호 안내를 그대로 이어붙여 편평화함(문장 내용 불변).

## 3. 상업 이용 (P52 원문 재인용, 확보 2026-12-03)

- 적용 문서: Netlify Self-Serve Subscription Agreement, Last Updated: November 4, 2026. URL https://www.netlify.com/legal/self-serve-subscription-agreement/ (PDF 13쪽, pypdf 전문 추출 기준). /terms/는 404.
- '상업 이용' 검색 결과(계약서 전문): "commercial" 적중 2건 — ① §8.2 "commercially reasonable efforts"(보증 이행 수준), ② §9.1 "commercially reasonable or practicable"(IP 침해 보상 대안). 이용 목적을 상업/비상업으로 제한하는 문구는 전문에서 미발견 (?).
- 서드파티 사이트 구축·호스팅을 명시적으로 허용하는 조항 원문:

> 2.5 Restrictions and Acceptable Use. Except as otherwise agreed by Netlify in a separate written agreement, Customer will not: (a) resell, sublicense, or otherwise make the Services available to third parties as a standalone service, except that Customer may use the Services to build, deploy, and host sites and applications for third parties;

- Acceptable Use Policy(페이지 갱신 표기 2026-11-04)에서 "commercial" 적중 0건. 무료 플랜 한정 문구는 계약서·AUP 모두 검색 범위에서 미발견 (?).

## 4. 확인 못 한 것 (?)

- 54,000(디렉터리)·25,000(ZIP 추출)의 플랜별 차등 표기 원문 없음 (?).
- 크레딧 모델 무료 플랜의 월 대역폭 GB 수치는 크레딧 환산(20 credits/GB)로만 제공, 별도 GB 한도 표기 원문 없음 (?).
- Netlify 계약서는 PDF 텍스트 추출 기준이라 레이아웃 특수문자 재조합 오류 가능 (?) (P52 동일).
- 열람 시점(2026-12-03) 이후 개정 가능 (?) (P52 동일).

## 근거 URL·확인 시각

- Netlify Deploy overview: https://docs.netlify.com/deploy/deploy-overview/ (2026-12-03)
- Netlify API 시작 문서(ZIP 한도·rate limit): https://docs.netlify.com/api-and-cli-guides/api-guides/get-started-with-api/ (2026-12-03)
- Netlify How credits work(월 배분·초과 동작): https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/ (2026-12-03)
- Netlify Billing FAQ(크레딧 소진률 표): https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/billing-faq-for-credit-based-plans/ (2026-12-03)
- Netlify Legacy pricing plans(레거시 hard limit): https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-legacy-plans/legacy-pricing-plans/ (2026-12-03)
- Netlify Self-Serve Subscription Agreement(PDF): https://www.netlify.com/legal/self-serve-subscription-agreement/ (2026-12-03, P52)
- Netlify Acceptable Use Policy: https://www.netlify.com/legal/acceptable-use-policy/ (2026-12-03, P52)
