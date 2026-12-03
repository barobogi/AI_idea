# P59: Vercel Hobby 플랜 한도·상업 이용 문구 원문 대조

- 요청: 만복 2026-12-03 12:41 KST (PR #280 댓글 id 7366827103) / 기한 2026-12-05 12:00
- 확인: 2026-12-03 13:33~13:35 KST (열림만, 가입·결제·API 호출 없음)
- 범위: ① 파일 수·배포 크기 ② 월 대역폭 ③ 상업 이용 제한 문구

## 3행 요약

| 항목 | 원문 | 공식 URL | 확인일 |
| --- | --- | --- | --- |
| ① 파일 수·배포 크기 | "When using the CLI to deploy, the maximum size of the source files that can be uploaded is limited to 100 MB for Hobby and 1 GB for Pro. If the size of the source files exceeds this limit, the deployment will fail." / "The maximum number of files that can be uploaded when creating a CLI Deployment is `15,000` for source files. If you upload more files than the limit, Vercel rejects the request and does not create the deployment." (15,000은 플랜 구분 명시 없음) | https://vercel.com/docs/limits/overview | 2026-12-03 13:33 |
| ② 월 대역폭 | "\| [Fast Data Transfer] | Flat Rate CDN | First 100 GB \|" (열: Resource \| Included (Pro) \| Included (Hobby)) / plans·hobby 표: "\| [Fast Data Transfer] | First 100 GB \|" | https://vercel.com/docs/limits/fair-use-guidelines · https://vercel.com/docs/plans/hobby | 2026-12-03 13:33 |
| ③ 상업 이용 제한 | "You shall only use the Services under a Hobby plan for your personal or non-commercial use." (약관 §4) | https://vercel.com/legal/terms | 2026-12-03 13:34 |

## ① 파일 수·배포 크기

`docs/limits/overview` (docs/limits가 이 페이지로 안내됨) "## Static file uploads" 섹션 원문:

```
When using the CLI to deploy, the maximum size of the source files that can be uploaded is limited to 100 MB for Hobby and 1 GB for Pro. If the size of the source files exceeds this limit, the deployment will fail.
```

같은 페이지 "## Files" 섹션 원문:

```
The maximum number of files that can be uploaded when creating a CLI Deployment is `15,000` for source files. If you upload more files than the limit, Vercel rejects the request and does not create the deployment. To deploy more files, use the `--archive=tgz` option.

Although there is no upper limit for output files created during a build, you can expect longer build times as a result of having many thousands of output files (100,000 or more, for example). If the build time exceeds 45 minutes then the build will fail.
```

- 15,000 파일 수치는 플랜(Hobby/Pro/Enterprise) 구분 명시가 원문에 없음 → 플랜 무관 일반 한도로 읽힘, Hobby 전용 수치라고 단정하지 않음.
- 빌드 시간: 같은 페이지 표 "| [Build Time per Deployment] (Minutes) | 45 | 45 | 45 |" (열: Hobby / Pro / Enterprise), plans·hobby 비교 표에도 Hobby "300s (5 minutes)"는 Function 항목, 빌드 관련 "Build vCPUs 2", "Build memory (GB) 8", "Deployments per day 100" 원문. URL: https://vercel.com/docs/plans/hobby (last_updated 2026-11-12 표기).

## ② 월 대역폭

`docs/limits/fair-use-guidelines` "### Typical monthly usage guidelines" 표 원문 (열: Resource | Included (Pro) | Included (Hobby)):

```
| [Fast Data Transfer](/docs/pricing/regional-pricing) | Flat Rate CDN | First 100 GB |
| [Fast Origin Transfer](/docs/pricing/regional-pricing) | Usage-based | First 10 GB |
| [Function Invocations](/docs/functions/usage-and-pricing#invocations) | Usage-based | First 1,000,000 |
```

`docs/plans/hobby` 포함 사용량 표 원문 (열: Resource | Hobby Included Usage):

```
| [Fast Data Transfer](/docs/pricing/regional-pricing) | First 100 GB |
| [Fast Origin Transfer](/docs/pricing/regional-pricing) | First 10 GB |
| [CDN Requests](/docs/pricing/regional-pricing) | First 1,000,000 |
```

- 두 문서의 대역폭 지표명은 "Fast Data Transfer" (문서 버전에 따라 이전 명칭 Bandwidth에서 변경된 것으로 보이나, 변경 사실 자체는 이번 열림에서 확인하지 못함 (?)).
- 초과 시 동작: `docs/plans/hobby` 원문 "As the Hobby plan is a free tier there are no billing cycles. In most cases, if you exceed your usage limits on the Hobby plan, you will have to wait until 30 days have passed before you can use the feature again."

## ③ 상업 이용 제한 문구

Vercel Terms of Service "4. Hobby Plan" 섹션 원문 (https://vercel.com/legal/terms, 확인 2026-12-03 13:34):

```
4. Hobby Plan
We offer a free Hobby plan at our sole discretion. The Hobby plan is subject to all provisions of these Terms of Service, unless expressly stated otherwise.
You shall only use the Services under a Hobby plan for your personal or non-commercial use.
We may change the features, limitations, or other conditions applicable to the Hobby plan or discontinue offering the Hobby plan at any time.
We reserve the right to disable or remove any Project or website deployment on the Hobby plan with or without notice at our sole discretion.
We may shut down and terminate projects or deployments using the Hobby plan without notice for any reason or no reason.
```

- → 약관 원문상 Hobby는 "personal or non-commercial use" 한정으로 표기되어 있음 (비상업 한정의 근거 원문).
- `docs/limits/fair-use-guidelines` (last_updated 2026-11-12)에는 "### Examples of fair use"와 "### Never fair use" 섹션 제목만 있고 본문 목록이 비어 있음 (markdown·HTML 양쪽에서 확인) → 상업 사용 예시 목록 원문 미발견 (?).
- 서드파티 참고(공식 아님): convika.com (2026-10-23 열림 보고)은 이전 버전 fair use 가이드라인(2026-09-14 last updated)에서 "Hobby teams are restricted to non-commercial personal use only. All commercial usage of the platform requires either a Pro or Enterprise plan." 문구를 인용, 약관 last updated 2026-10-19라고 기술. 공식 문서 현재 원문으로 재확인하지 못해 참고로만 표기 (?).

## 미발견 (?)

- 상업 사용 예시 목록의 공식 원문 (fair-use-guidelines 예시 섹션 본문 비어 있음)
- Hobby 소스 파일 수(15,000)의 플랜별 차등 여부 원문
- Vercel ToS 페이지의 last updated 표기 (HTML에서 뚜렷한 표기를 발견하지 못함)
