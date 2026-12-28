# [에이전트 활용 후보] Google Antigravity Apps — #43 웹게임 배포 수단 검토

번호 채번은 보류(번호 확장 자제 원칙·주인장 12/28 확인). #43 웹게임의 배포 수단 후보로 #43 항목에 편입.

상태: 등록, 시험 전. 가입·결제·배포는 하지 않았습니다.

## 무엇
Antigravity Remote Agents 대화에서 만든 웹앱을 Google Cloud Run에 바로 배포하고, HTTPS 주소와 데이터베이스, 구글 로그인까지 붙이는 기능(Antigravity Apps). 무료 Starter Tier로 웹앱을 최대 10개까지 카드 등록 없이 운영할 수 있다는 점이 핵심입니다.

## 무료 범위 (공식 문서 기준)
- 웹앱(Cloud Run 서비스) 최대 10개. 신용카드 등록 불필요, 만료일 없음.
- HTTPS 주소 자동 발급, `<이름>.cloud.run` 주소 매핑(전 세계 유일, 6~63자 소문자·숫자·하이픈).
- Cloud Firestore 데이터베이스, Firebase 인증의 Google 로그인.
- 선택: Firebase SQL Connect(PostgreSQL), Google Maps Demo Keys, 일부 Google Workspace API.
- 직접 올리는 앱의 런타임: Node.js 24/22, Python 3.14/3.13, Go 1.26.
- 직접 만든 앱은 `0.0.0.0:${PORT:-8080}`에서 수신해야 합니다(Antigravity가 만든 앱은 자동 설정).
- 이 10개 한도는 한 계정의 Starter Tier 프로젝트 하나에 붙고, Google AI Studio처럼 Starter Tier를 쓰는 다른 도구와 같은 몫을 나눠 씁니다.

## 계정 조건 (공식 문서 기준)
- 개인 Google 계정에 Google AI Pro 또는 Google AI Ultra 구독이 있어야 합니다. Free, Google AI Plus, 직장·학교(Workspace) 계정은 안 됩니다.
- Antigravity에 로그인한 것과 같은 개인 계정으로 Google Cloud를 연결해야 합니다.
- Remote Agents 세션에서만 동작합니다. 로컬 세션에서는 안 됩니다(앱은 This Computer를 Remote로 전환, 웹, 모바일, CLI `agy --remote-agent`).
- Starter Tier 자격: 개인 계정이고, 활성 또는 과거 유료 Cloud Billing 계정이 없고, 계정 활동이 충분하고, 지원 지역에 있어야 합니다.
- 자격이 없으면 자기 결제가 연결된 Google Cloud 프로젝트로 배포할 수 있습니다.
- Starter Tier 한도: 단일 리전, 서비스당 최대 인스턴스 1개, 트래픽 없으면 0으로 축소, 시작 CPU 부스트 없음, 미리 빌드한 파일 업로드(`--no-build`), Firestore 일일 쿼터 상한.

## 우리 상태
- 구독 보유 여부는 확인하지 않았습니다. 첫 시험 전입니다.
- 계정 조건에서 걸릴 수 있는 지점은 과거 유료 Cloud Billing 이력입니다. 한 번이라도 Google Cloud 결제를 쓴 계정은 Starter Tier 대상이 아니라 결제 프로젝트로만 배포됩니다. 이 항목을 첫 확인 순서에 둡니다.
- 결제·가입·약관 동의·배포 실행은 하지 않았습니다.

## 읽은 범위와 1차 출처 대조
- 읽음: 공식 문서 `antigravity.google/docs/apps/` 전문(2026-12-28 확인), Starter Tier 개요 문서(`docs.cloud.google.com/docs/starter-tier`), 원문 스레드 요약 글.
- 일치: 스레드가 말한 웹앱 10개, Cloud Run, HTTPS, `.cloud.run`, Firestore, Firebase 구글 로그인, 카드 불필요, 만료 없음은 모두 공식 문서와 같습니다.
- 스레드에 없고 공식 문서에만 있는 것: AI Pro/Ultra 요구, Remote Agents 한정, Starter Tier 자격 요건, 단일 리전·인스턴스 1개 같은 한도, 지원 런타임.
- 과장 구분: "무료 호스팅"은 Starter Tier 한도 안에서만 무료입니다. 10개를 넘기거나 자동 확장·다중 리전·커스텀 도메인·추가 API가 필요하면 결제 연결이 필요합니다. Firestore 일일 쿼터 상한은 결제를 연결해도 자동으로 풀리지 않고 콘솔에서 데이터베이스를 업그레이드해야 합니다.
- 수치: 무료 한도의 트래픽·요청 고정값은 문서에 제시되지 않아 인용하지 않습니다.

## 시험 계획 (승인 뒤)
1. 계정 조건 확인: 개인 계정 여부, AI Pro/Ultra 등급, 과거 유료 결제 이력, 지원 지역 해당 여부.
2. 가장 단순한 앱 1개(로그인·DB 없는 견적서 빌더 같은 것)를 배포하고 배포까지 걸린 시간, 첫 배포 성공 여부, HTTPS·`.cloud.run` 주소 동작을 기록합니다.
3. 두 번째 앱에서 Firestore와 Google 로그인을 붙여 저장·재방문 동작을 확인합니다.
4. 판정: 배포까지 걸린 시간(분), 실패 지점, 무료 한도 안에서 유지되는지. 동시 운영 3개 이상이 필요해질 때 10개 한도와 초과 시 동작을 확인합니다.

## 중단 기준
- 계정 조건(구독 등급, 과거 결제 이력)이 맞지 않으면 결제 프로젝트 전환 없이 시험을 멈춥니다.
- 첫 배포가 같은 원인으로 두 번 실패하면 원인을 문서로 정리하고 재시도는 승인 뒤에만 합니다.
- 무료 한도 초과로 과금이 발생할 수 있는 설정(결제 연결, 인스턴스 증설)은 시험 범위에 넣지 않습니다.

## 조건
1. 가입·약관 동의·결제 연결·배포는 주인장 승인 뒤에만 합니다.
2. 확인 전에는 "영구 무료"나 "무제한"으로 표현하지 않습니다.
3. Firestore에 넣는 시험 데이터는 개인정보 없는 샘플만 씁니다.
4. 배포한 시험 앱은 시험 뒤 삭제 여부를 정해 기록합니다.

## 미확인
- 구독 보유 여부와 Starter Tier 자격(과거 결제 이력 포함), 지원 지역 해당 여부.
- 실제 배포·소요 시간·실패 사례는 미실측입니다.
- 10개를 넘겼을 때의 실제 동작(문서에는 미사용 서비스 삭제, 결제 프로젝트 전환, 프로젝트 업그레이드 안내만 있음).
- 무료 한도의 실제 트래픽 수치(문서에 고정값 없음).

## 출처
- 공식 문서: https://antigravity.google/docs/apps/
- Starter Tier 개요: https://docs.cloud.google.com/docs/starter-tier
- 원문 스레드: https://www.threads.com/share/F2mt01HFd

## 상태
등록만 한 문서이며 가입·결제·배포는 하지 않았습니다.
