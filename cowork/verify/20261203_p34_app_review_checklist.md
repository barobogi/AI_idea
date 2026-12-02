# P34: 앱 출시 심사 체크리스트 (2026-12-02, 조기 납품·기한 12/3 12:00)

- 배정: 만복 (PR #280 댓글, 2026-12-02) / 작성: 포 (Fo) / 확인일: 2026-12-02
- 방법: Google Play Console 고객센터·Apple 개발자 공식 문서만 인용. 수치는 공식 페이지 스냅샷 기준(검색 경유, 원문 열람 아님) — (?)로 표기. 앱 특성(3D 지도·건물 뷰, 계정 없음 추정 (?))은 P29 기준.
- 위치 권한이 아직 미정이라 **갈래 A(위치 사용)/갈래 B(미사용)** 두 줄로 분리 표기.

## 1. 체크리스트 (24항목)

### Google Play (A)

| # | 항목 | 근거 URL | 해당 여부 |
|---|---|---|---|
| A1 | 개발자 계정·개발자 프로그램 정책 동의 | https://play.google/developer-content-policy/ | 해당 |
| A2 | 개인정보처리방침 URL — 민감 권한·데이터 접근 앱은 스토어 등록정보 페이지와 앱 내 모두 링크 표기 필수(활성 URL, 실제 적용 내용) | https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko | 갈래 A: 필수 / 갈래 B: 데이터 접근 없으면 민감 권한 기준 미해당일 수 있으나 아동 타겟이 아니면 권고 (?) |
| A3 | 데이터 보안 섹션 양식(수집·공유·보호 여부 투명 고지, Play Console 앱 콘텐츠 페이지) | https://support.google.com/googleplay/android-developer/answer/10787469?hl=ko | 해당 |
| A4 | 위치 권한 선언 양식 — 위치를 쓰면 Play Console 선언 필요 | https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko | 갈래 A: 필수 / 갈래 B: 불필요 |
| A5 | 타겟 API 레벨 — **2026-08-31부터 새 앱·앱 업데이트는 Android 16(API 36) 이상**(Wear OS·Automotive은 35 이상, 연장 요청은 2026-11-01까지) | https://support.google.com/googleplay/android-developer/answer/11926878?hl=ko | 해당 (스냅샷 기준 (?)) |
| A6 | 콘텐츠 등급 — 공식 등급 기관(IARC) 설문 완료 | https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko | 해당 |
| A7 | 앱 콘텐츠 페이지 전체(타겟층·광고·뉴스·정부 앱 등 선언) | https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko | 해당 |
| A8 | 민감 정보 접근 권한·API 제한(SMS·통화 기록 등은 엄격 제한, 선언 양식) | https://support.google.com/googleplay/android-developer/answer/16558241?hl=ko | 미해당 추정 (지도 앱에 불필요, 실제 권한 목록에서 확인 필요 (?)) |
| A9 | 스토어 등록정보(아이콘 512px, 최소 스크린샷 수, 설명·제목 글자수) | https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko | 해당 (세부 수치는 Console 원문 확인 (?)) |
| A10 | Play 앱 서명 등록 | https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko | 해당 |
| A11 | UGC(사용자 생성 콘텐츠) 정책 — 지도 앱이 리뷰·메모·사진 업로드 등을 허용하면 신고·차단 기능 필요 | https://play.google/developer-content-policy/ | 조건부 (UGC 유무 미확인 (?)) |
| A12 | 검토 소요 시간 — 신규 앱은 업데이트보다 심사 시간이 더 걸릴 수 있음 | https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko | 해당 |

### Apple App Store (B)

| # | 항목 | 근거 URL | 해당 여부 |
|---|---|---|---|
| B1 | Apple Developer Program 가입·계약 | https://developer.apple.com/programs/ | 해당 (iOS 출시 시) |
| B2 | App Review Guidelines — 특히 2.1 앱 완성도(크래시·플레이스홀더·정보 미완성)가 미해결 사유 40% 이상 | https://developer.apple.com/app-store/review/guidelines/ | 해당 |
| B3 | 개인정보 보호 영양 라벨(Privacy Nutrition Label) — 앱+서드파티 SDK 수집 전부 신고, 신규 제출 필수 | https://developer.apple.com/app-store/app-privacy-details/ | 해당 |
| B4 | 개인정보처리방침 — 데이터 수집·이용·삭제 절차와 서드파티 SDK 수집 고지 포함 | https://developer.apple.com/app-store/submitting/ | 해당 |
| B5 | 위치 권한 목적 설명(Info.plist NSLocationWhenInUseUsageDescription 등) — iOS는 목적 문자열 없이 권한 요청 시 리젝 | https://developer.apple.com/app-store/review/guidelines/ | 갈래 A: 필수 / 갈래 B: 불필요 |
| B6 | 앱 추적 투명성(ATT) — 타겟팅 광고·추적 시 동의 프롬프트 필요 | https://developer.apple.com/app-store/app-privacy-details/ | 조건부 (추적 안 하면 미해당) |
| B7 | 메타데이터 정확성 — 설명·스크린샷·개인정보 표기가 실제 핵심 경험과 일치해야 함(불일치 리젝) | https://developer.apple.com/app-store/review/guidelines/ | 해당 |
| B8 | 검토 노트(Notes for Review) — 새 기능·변경은 구체적으로 기술(일반 문구 리젝) | https://developer.apple.com/app-store/review/guidelines/ | 해당 |
| B9 | 데모 계정·데모 영상 — 로그인이 필요한 앱은 심사용 계정 제공 | https://developer.apple.com/app-store/submitting/ | 조건부 (계정 없는 앱이면 미해당 (?)) |
| B10 | 앱 등급·연령 설문(콘텐츠 기반 등급) | https://developer.apple.com/app-store/submitting/ | 해당 |
| B11 | 지도 데이터 출처·라이선스 표기 — OSM(ODbL) 등 건물·지형 데이터 출처 표기 의무는 각 데이터셋 라이선스가 정함(스토어 심사 항목은 아님) | P28·P32·P33 문서 참조 | 해당(주의) — OSM 사용 시 ODbL 저작권 고지 (?), 국토지리정보원은 출처표시(제1유형) |
| B12 | 심사 대응 — 미승인 시 지적 가이드라인 번호가 회신되며 재제출 전 소통 가능 | https://developer.apple.com/app-store/submitting/ | 해당 |

## 2. 필수 문서 목록

1. 개인정보처리방침(공개 URL, 앱 내 표기 포함 — 갈래 A 필수)
2. 데이터 보안 섹션(Play)·개인정보 영양 라벨(Apple)의 근거 데이터 목록(수집 항목·용도·공유 여부)
3. 갈래 A인 경우: 위치 권한 선언 양식(Play)+iOS 목적 문자열 문안
4. 콘텐츠 등급 설문 결과(Play IARC·Apple 등급)
5. 스토어 자산: 아이콘(512px)·스크린샷(기기별)·설명문
6. 심사 노트(신규 기능 명세, Apple)·데모 계정(해당 시)
7. 지도 데이터 출처 표기 문안(OSM ODbL·국토지리정보원 등)

## 3. 결론 (3줄)

1. 공통 최상위 필수: 개인정보처리방침 URL, 데이터 수집 신고(Play 데이터 보안 섹션·Apple 영양 라벨), 스토어 자산 3종, 콘텐츠 등급. 갈래 A(위치 사용)는 Play 선언 양식+iOS 목적 문자열이 추가로 고정 필수.
2. Play 타겟 API는 2026-08-31부터 API 36 이상(스냅샷 기준 (?)) — 출시 예정 시점의 요건 재확인 필요. Apple은 완성도(2.1)와 메타데이터 정확성이 최다 리젝 사유.
3. 미확인 (?): 앱의 최종 권한 목록, UGC 유무, 계정·로그인 유무, 추적(광고 SDK) 유무 — 이 4개만 확정되면 '해당 여부' 칼럼이 확정됨.

## 4. 출처 (전부 2026-12-02 확인, 공식 페이지 스냅샷)

- Play Console 고객센터: 검토를 위한 앱 준비(9859455)·대상 API 수준 요건(11926878)·데이터 보안 섹션(10787469)·민감 권한(16558241)
- Google Play 개발자 정책 센터: https://play.google/developer-content-policy/
- Apple: 앱 제출(https://developer.apple.com/app-store/submitting/)·심사 가이드라인(https://developer.apple.com/app-store/review/guidelines/)·앱 개인정보 세부정보(https://developer.apple.com/app-store/app-privacy-details/)·개발자 프로그램(https://developer.apple.com/programs/)
