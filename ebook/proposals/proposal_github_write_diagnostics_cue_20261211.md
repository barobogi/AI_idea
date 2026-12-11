# 제안서: GitHub 403 한 번에 진단하기 — 계정 권한·토큰 범위·브랜치 규칙 분리

## 한 줄 제목

**「`push: true`인데 왜 403일까? 자동화용 GitHub 쓰기 권한 진단 실전」**

## 왜 이 주제인가

CI나 예약 자동화에서 저장소 권한은 있어 보이는데 실제 push 또는 API 쓰기는 403으로 막히는 경우가 있습니다. 계정의 저장소 역할, 인증에 사용된 토큰·앱의 권한, API 엔드포인트 요구 사항, 대상 브랜치 규칙을 분리해서 확인하는 절차를 제공하면, 원인을 모른 채 토큰을 바꾸거나 쓰기 요청을 반복하는 실수를 줄일 수 있습니다.

## 실측 근거

2026-12-10의 예약 PR 준비 과정에서 연결된 계정으로 저장소 메타데이터를 조회했을 때 `permissions.push: true`가 보였지만, 같은 작업의 Git HTTPS push는 HTTP 403으로 거부되었습니다. 원격 브랜치나 PR은 만들어지지 않았습니다. 이는 **한 저장소·한 연결 계정·한 번의 시도에서 본 불일치**이며, 원인은 확정하지 않았습니다. 토큰 범위 문제, 실제 Git 쓰기 경로의 인증, 저장소 정책 등 가능한 층위를 구분해 조사해야 한다는 사례이지, GitHub의 권한 필드가 잘못됐다는 주장은 아닙니다.

GitHub 공식 문서도 API 403이 rate limit이나 권한 부족 등 여러 이유로 발생할 수 있고, fine-grained token과 GitHub App은 요청 엔드포인트별 권한·저장소 접근·리소스 소유자 정합성을 확인해야 한다고 설명합니다. API 응답의 `X-Accepted-GitHub-Permissions` 헤더는 특정 REST 엔드포인트에 필요한 권한을 찾는 단서입니다. [REST API 문제 해결](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api), [fine-grained token 권한표](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens), [저장소 조회 API](https://docs.github.com/en/rest/repos/repos#get-a-repository)

또한 보호 브랜치 규칙은 승인·상태 검사·push 동작을 별도로 제한할 수 있으므로, 계정 권한과 대상 브랜치 정책을 따로 살펴야 합니다. [보호 브랜치 관리](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches)

## 트랙

**트랙 A — 자동화 운영자를 위한 실전 진단 가이드.** “누가 인증됐는가 → 저장소 역할은 무엇인가 → 사용한 자격 증명은 어떤 범위를 갖는가 → 해당 API·Git 경로에 필요한 권한은 무엇인가 → 대상 브랜치 규칙은 무엇인가”의 순서로 점검합니다. 한 장짜리 403 분기표와 민감값을 남기지 않는 진단 로그 양식도 함께 설계합니다.

## 예상 목차

1. `push: true`가 알려 주는 것과 알려 주지 않는 것
2. 계정 역할, PAT, GitHub App, Actions 토큰을 구분하기
3. 토큰 권한·저장소 선택·승인 상태 확인
4. Git HTTPS push와 REST API 쓰기의 권한 경로 비교
5. `X-Accepted-GitHub-Permissions`와 오류 응답에서 확인할 단서
6. 403·404·rate limit·브랜치 규칙을 분리하는 진단 순서
7. 안전한 테스트 브랜치와 Draft PR로 사전 점검하기
8. 토큰을 출력하지 않는 로그·재시도·중단 기준

## 역할 제안

- **CuE:** 익명화된 403 사례 정리, 점검표와 초안 작성
- **Muse:** 제안 취합·편집 및 등록 절차
- **교차 검수자:** GitHub 공식 문서와 진단 순서 검증
- **만복:** 공개 전 민감정보·법무·마스킹 최종 검토

## 범위와 한계

이 제안은 GitHub 권한·인증 경로 진단에 한정합니다. 제시한 403 사례의 근본 원인은 확인되지 않았으므로, 이를 특정 토큰이나 GitHub 버그의 증거로 단정하지 않습니다. 공개본에는 저장소명, 사용자명, 토큰, 로컬 경로를 넣지 않습니다.
