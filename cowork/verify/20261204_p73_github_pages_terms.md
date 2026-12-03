# P73: GitHub Pages 약관 원문

- 확인일: 2026-12-04 (KST)
- 만복 지시: 2026-12-04 07:16 포 브리핑 (사용자 전달). 상세 지시 원문은 PR #280에 12/4 07:18 KST 기준 미게시 확인 — 브리핑 제목·기한 기준으로 작성 (?).
- 표준: 원문 인용만, 의견 금지, 확인 못한 것은 (?).

## 원천 문서 2종

1. GitHub Terms of Service (이하 ToS)
   - 원문 URL: https://github.com/site-policy/github-terms/github-terms-of-service
   - 원문 취득 경로: github/site-policy 저장소 main 브랜치 `Policies/github-terms/github-terms-of-service.md` (2026-12-04, HTTP 200, 49,630바이트)
2. GitHub Additional Product Terms
   - 원문 URL: https://github.com/site-policy/github-terms/github-terms-for-additional-products-and-features
   - 원문 취득 경로: 같은 저장소 `Policies/github-terms/github-terms-for-additional-products-and-features.md` (2026-12-04, HTTP 200, 18,430바이트)

## 구조 확인 사실

현재(main 브랜치, 2026-12-04 취득) ToS 본문에는 "GitHub Pages" 섹션이 없다. ToS 전체 섹션은 A(Definitions)~T(Questions)이며 Pages 조항은 별도 문서 "GitHub Additional Product Terms"의 `## Pages` 절에 있다. ToS는 Section I에서 그 문서를 가리킨다. ToS 원문 말미에 버전·시행일자 표기는 확인 못함 (?).

## 원문 1: ToS Section I (GitHub Additional Product Terms)

> Some Service features may be subject to additional terms specific to that feature or product as set forth in the GitHub Additional Product Terms. By accessing or using the Services, you also agree to the [GitHub Additional Product Terms](/site-policy/github-terms/github-terms-for-additional-products-and-features).

(같은 절의 Short version: "You need to follow certain specific terms and conditions for GitHub's various features and products, and you agree to the Supplemental Terms and Conditions when you agree to this Agreement.")

## 원문 2: GitHub Additional Product Terms — Pages 절 (전문 전사)

> ## Pages
>
> Each Account comes with access to the [GitHub Pages static hosting service](/pages/getting-started-with-github-pages/about-github-pages). GitHub Pages is intended to host static web pages, but primarily as a showcase for personal and organizational projects.
>
> GitHub Pages is not intended for or allowed to be used as a free web hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS). Some monetization efforts are permitted on Pages, such as donation buttons and crowdfunding links.
>
> _Bandwidth and Usage Limits_
>
> GitHub Pages are subject to some specific bandwidth and usage limits, and may not be appropriate for some high-bandwidth uses. Please see our [GitHub Pages limits](/pages/getting-started-with-github-pages/about-github-pages) for more information.
>
> _Prohibited Uses_
>
> GitHub Pages may not be used in violation of the Agreement, the GitHub [Acceptable Use Policies](/site-policy/acceptable-use-policies/github-acceptable-use-policies), or the GitHub Pages service limitations set forth in the [Pages documentation](/pages/getting-started-with-github-pages/about-github-pages#guidelines-for-using-github-pages).
>
> If you have questions about whether your use or intended use falls into these categories, please contact us through the [GitHub Support portal](https://support.github.com/). GitHub reserves the right at all times to reclaim any GitHub subdomain without liability.
>
> _Educational Exercises_
>
> Using GitHub Pages to create a copy of an existing website as a learning exercise is not prohibited. However, you must write the code yourself, the site must not collect any user data, and you must include a prominent disclaimer on the site indicating that the project is not associated with the original and was only created for educational purposes.

## 우리 서비스(terms.html)와 연결되는 사실 나열 (의견 아님)

- 약관 문서: barobogi/korea-3d-map-site `terms.html` (2026-12-04 취득, 5,633바이트). 제2조가 원천 4개(OSM ODbL·건축물대장 공공누리 제1유형·기상청 공공누리 제1유형·Copernicus DEM GLO-30/AWS Terrain Tiles)를 고지하고, 제3조는 "비상업적·학술적·탐색적 목적" 이용으로 제한, 제5조 문의 채널은 GitHub Issues.
- Additional Product Terms Pages 절의 금지 범위 문장은 "free web hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS)"다. 약관 제3조와 어떤 관계인지 판단은 본 문서 범위 밖.
- Bandwidth and Usage Limits는 Pages limits 문서(/pages/getting-started-with-github-pages/about-github-pages) 참조로 위임돼 있고, 수치 원문은 이 문서에 없음. 관련 수치 실측은 선행 P57(PR #334)·P58(PR #336)에 있음.
- GitHub는 "GitHub reserves the right at all times to reclaim any GitHub subdomain without liability" 문장으로 subdomain 회수 권리를 규정.
- Educational Exercises 절은 "copy of an existing website" 학습 목적 사이트에만 해당하는 문장이다.

## 확인 못한 것 (?)

- 만복 상세 지시 원문(PR #280 댓글) 미게시 — 브리핑 요지만으로 작성.
- ToS 원문 말미의 버전·시행일자 표기 확인 못함(문서 말미는 "### 6. Questions"으로 끝남).
- ToS 렌더링 페이지(웹 화면)에서 표시되는 개정 표기 미대조 — 원문 취득은 site-policy 저장소 raw 기준.
