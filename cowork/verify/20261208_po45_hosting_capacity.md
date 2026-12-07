# PO_45: 전국 확장 시 호스팅 용량 계산 — GitHub Pages 한계 대비 (기한 12/8 12:00)

작성: Fo(PO) / 확인일 2026-12-07 21:xx KST / 기준 커밋 7cd88eae400f09884915e26f11fc39d49a7c8800

## 1. 결론 요약

- 현재(×1) GitHub Pages 사용량은 한계 대비 여유가 충분하다. 게시 콘텐츠 333.3 MB = 게시 한계 1 GB의 약 33%.
- 안전마진 20%(게시 콘텐츠 819 MB 이내) 기준 안전 배율은 **약 ×2.5**. ×3이 되면 게시 한계(1 GB)에 사실상 접촉(약 96%), 이때부터 이전 준비가 필요하다.
- ×10이면 게시 콘텐츠 약 3.27 GB로 **한계의 3.2배 초과**. GitHub Pages 단독으로는 불가하며 분할·R2 병행 또는 이전이 필요하다.
- 무료 대안 주의점: Cloudflare Pages는 대역폭이 무제한이지만 **무료 플랜 파일 수 20,000개 제한**이 있어 현재 45,786개 파일이 초과한다. 무료 이전 대안은 Cloudflare R2(공개 버킷, 전송 무료)가 현실적이다.
- 대역폭(월 100 GB soft)은 1방문당 전송량 실측이 없어 방문 수 환산은 미측정(?)이다.

## 2. GitHub Pages 공식 한계 (출처·확인일)

출처: GitHub Docs "GitHub Pages limits" https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits (확인일 2026-12-07, 원문 인용은 영문).

| 항목 | 값 | 성격 |
|---|---|---|
| 소스 저장소 | 권장 1 GB 이하 | "source repositories have a recommended limit of 1 GB" |
| 게시된 사이트 | 1 GB 이하 | "Published GitHub Pages sites may be no larger than 1 GB" |
| 배포 시간 | 10분 초과 시 타임아웃 | "deployments will timeout if they take longer than 10 minutes" |
| 대역폭 | 월 100 GB | "soft bandwidth limit of 100 GB per month" (soft) |
| 빌드 | 시간당 10회 | "soft limit of 10 builds per hour. This limit does not apply if you build and publish your site with a custom GitHub Actions workflow." |
| 기타 | 과다 사용 시 429 rate limit 가능, GitHub는 초과 시 CDN 앞단·releases·다른 호스팅 이전을 "polite email"로 권고 | 원문 동일 |
| 사용 정책 | 상업·SaaS 사이트 금지 | "not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or ... SaaS" |

## 3. 현재 실측 (2026-12-07, barobogi/korea-3d-map-site)

측정 방법: GitHub REST API `repos/barobogi/korea-3d-map-site` 및 `git/trees/main?recursive=1`(전체 응답, truncated=false).

- 저장소 전체: 404,803 KB ≈ 395.3 MB (git 이력 포함 추정치, API `size` 필드), 최종 push 2026-12-07 09:16 UTC.
- 현재 커밋 blob 총량: 333.3 MB / 45,786 파일 (트리 항목 46,634).
- 건물 데이터: `blocks3d/` 204.68 MB(22,567 파일, 최대 484 KB) + `b/` 122.23 MB(23,062 파일, 최대 654 KB) = **326.91 MB (콘텐츠의 약 98%)**.
- 나머지(홈·모바일·vendor·models 등): 약 6.4 MB.
- 100 MB 초과 파일 0건(최대 0.64 MB) — GitHub 파일 단위 한계(100 MB) 리스크 없음.
- 이미 지역 단위 분할 구조(b/<지역>/ 페이지, blocks3d/ 타일)로 되어 있어 1회 요청 전송량은 지역 단위로 나뉘어 있다.

## 4. 계산식과 배율별 판정

계산식: **게시 콘텐츠(MB) = 326.91 × 배율 + 6.4**. 저장소 크기 ≈ 현재 395.3 MB × 배율(나머지 포함 가정).
1 GB = 1,024 MB 기준.

| 배율 | 게시 콘텐츠 | 게시 한계 1 GB 대비 | 저장소 | 판정 |
|---|---|---|---|---|
| ×1 (현재) | 333.3 MB | 33% | 395 MB | 여유 충분 |
| ×2 | 660.2 MB | 64% | 791 MB | 여유 |
| ×2.5 | 823.7 MB | 80% | 988 MB | 20% 마진 하한선 |
| ×3 | 987.1 MB | 96% | 1,186 MB | 한계 접촉 — 이전 준비 착수 시점 |
| ×5 | 1,641.0 MB | 160% 초과 | 1,977 MB | 초과 |
| ×10 | 3,275.5 MB | 320% 초과 | 3,953 MB | 초과 — 분할·R2 병행 또는 이전 필수 |

- 안전마진: GitHub는 게시 한계 외에 마진 지침을 공개하지 않는다. 본 문서에서는 한계의 20% 여유(819.2 MB)를 임의 안전선으로 채택 — 만복 판정용이며 근거는 아래 긴장점 참고.
- 대역폭: 월 100 GB soft. 1방문당 평균 전송량을 실측한 접속 로그가 없어 방문 수 환산 불가(?). 최대 파일 654 KB(gz) 기준, 지역 1페이지당 수 MB 수준으로 추정하면 100 GB ≈ 월 수만 회 방문 분(가정치, 판정 근거로 쓰지 말 것).
- 빌드: 전국 단위 재생성 푸시가 잦아지면 10회/시간 soft 제한에 걸릴 수 있다. GitHub Actions 워크플로로 게시하면 이 제한은 비적용(공식 문서 원문). 단 배포 10분 타임아웃은 유지되므로 전체 재생성 파이프라인의 단일 배포 시간 관리가 필요하다.

## 5. 대안 (공개 가격·약관, 확인일 2026-12-07)

### (a) 대용량 분할·지연 로딩 (GitHub Pages 유지)
이미 지역 단위 분할·지역별 페이지가 적용되어 있어(3항) 1회 요청 전송량은 나뉘어 있다. 다만 저장소·게시 총량 자체는 줄지 않으므로 1 GB 한계에는 여전히 묶인다. 확장 시 "필요 지역만 빌드해 배치"하는 방식으로 게시 콘텐츠를 관리할 수는 있다.

### (b) CDN 앞단 (GitHub Pages 유지)
GitHub가 초과 시 권고하는 방식 중 하나(2항 표). Cloudflare 무료 CDN을 GitHub Pages 앞에 두는 구성은 일반적이지만 세부 약관은 이번에 원문 확인하지 않았다(?).

### (c) 별도 호스팅 후보 3종

1. **Cloudflare Pages** — 무료 플랜: 대역폭·요청 무제한("All plans come with unlimited sites, seats, requests, and bandwidth", pages.cloudflare.com), 빌드 500회/월, 동시 빌드 1, 파일 **20,000개/사이트**, 단일 파일 25 MiB, 프로젝트 100개, 배포 보존 30일. 유료(Workers Paid $5/월): 빌드 5,000회/월, 파일 100,000개(환경변수 `PAGES_WRANGLER_MAJOR_VERSION=4` 필요). 출처: https://developers.cloudflare.com/pages/platform/limits/ (문서 갱신 2026-11-28), https://pages.cloudflare.com/
   - **긴장점**: 현재 45,786 파일은 무료 플랜 한계(20,000) 초과 → 무료 이전은 불가. 유료로도 10배(파일 수도 10배 가정 시 약 23만 개)면 초과. 대규모 정적 파일은 R2 권장(Cloudflare 문서 본문).
2. **Netlify** — 2026-12-07 기준 크레딧제로 전환된 요금표: 무료 월 300크레딧, Personal $9/월 1,000크레딧, Pro $20/월 3,000~20,000크레딧. 사용 단가: 배포 15크레딧/건, 대역폭 20크레딧/GB, 요청 2크레딧/1만 건. 출처: https://www.netlify.com/pricing/ (실측)
   - **긴장점**: 무료 플랜 대역폭 환산은 최대 약 15 GB/월(300크레딧 ÷ 20)로, '무료 100GB'였던 이전 요금제와 다르다(레거시 요금제 FAQ 별도 존재). 우리 규모에는 무료로 부족할 가능성 높음.
3. **Vercel** — Hobby 무료: Fast Data Transfer 월 100 GB 포함, CDN 요청 월 100만 건 포함. Pro $20/월(사용 크레딧 $20 포함, Flat Rate CDN). 출처: https://vercel.com/pricing/ (실측)
   - **긴장점**: Hobby 플랜에는 비상업 제한(Fair Use Policy, https://vercel.com/docs/limits/fair-use-guidelines)이 있다고 요금 페이지가 링크로 표시 — 원문은 이번에 읽지 않았다(?). 현 서비스가 비상업 데모라 통과하는지는 만복 판정 필요.

### (d) 참고 후보: Cloudflare R2 공개 버킷
전송 무료(egress-free) 버킷을 공개 서빙해 커스텀 도메인에 붙일 수 있다(Cloudflare Pages limits 문서가 대용량 파일 대안으로 명시). 건물 타일만 R2로 옮기고 페이지는 Pages에 두는 하이브리드가 유력 대안. 세부 요금표는 이번에 읽지 않았다(?).

## 6. 긴장점

1. ×3 배율 시점이 곧 이전 필요 시점(게시 콘텐츠 96%) — 전국 확장 진척률과 배율의 대응 관계는 이번에 계산하지 않았다(만복 지시가 '3~10배' 가정이므로 배율로만 표기).
2. 대역폭은 1방문당 전송량 실측 부재로 방문 수 판정 불가(?) — 접속 로그 수집 방법을 정해야 정확 산정 가능.
3. 저장소 395 MB는 git 이력 포함 추정치(API size 필드)이며, 권장 한계 1 GB는 'repository size' 기준이라 해석 여지가 있다.
4. 안전마진 20%는 본 문서의 임의 채택값(공식 지침 없음).
5. 대안 3종의 가격·약관은 확인일 2026-12-07 기준이며 특히 Netlify는 최근 크레딧제로 바뀐 점을 실측 확인했다. 배포 시점에 재확인 필요.
6. Vercel Hobby의 비상업 제한 원문과 Cloudflare Pages 전환 시 빌드 시간(20분) 충족 여부는 미확인(?).
