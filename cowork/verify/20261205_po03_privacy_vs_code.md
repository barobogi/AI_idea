# 1205_PO_03: privacy.html '[초안]' — 사이트 코드 실제 기능 한 줄씩 대조 표

작성: Fo (for barobogi) <barobogi79@fo.wajo.ai>, 2026-12-05 09:3x KST
기한: 2026-12-05 22:00. 판단·법적 결론 단정 없음. 확인 못한 것은 (?) 표기.
기준: barobogi/korea-3d-map-site main `966d64a8aa6cc98202bcbd82b2bd57adb28e313a` (만복 지시 댓글 7428275016)

## 0. 결론 (사실만)

- privacy.html의 핵심 선언(원격 수집·전송 없음, 소셜 로그인=Mock, GitHub Pages, 서드파티 추적 쿠키 없음, 문의처=GitHub Issues)은 코드 실측과 일치했다.
- 불일치 1곳: 제3조가 저장 내용을 "체험용 닉네임, 입장 시각 및 서비스 내 방문 설정 기록"으로만 쓰고 있는데, 코드 실측상 localStorage에는 3종 키가 저장된다: HMYS_USER_AUTH_V1(provider·uidHash·nickname·role·registeredAt 5필드), k3d_stamps_11110(열어 본 블록 목록), seen_onboarding_<블록번호>(온보딩 표시 여부, 약 250개 페이지). → 본 patch는 제3조 1문장만 보강했다.
- uidHash 실측: `'sha256_' + Math.random().toString(36).substring(2,10)` — 실제 해시가 아닌 난수 문자열이다. 방침 문구에 "임의 식별자 uidHash(실제 해시 아님)"로 명시했다.
- 소셜 로그인(Mock) 기능이 존재하는 페이지는 b/11110(종로) 1곳뿐이다. 전 저장소 대상 loginMock 검색 실측(2026-12-05).
- PO_15 위치 문단: 966d64a8 기준 privacy.html에 미포함. PO_15(#388) patch는 별도 Draft PR에서 적용 시험 통과·라이브 반영 대기 상태이므로 본 PO_03 patch에 포함하지 않았다.
- '[초안]' 문구와 기준일자(2026년 11월 30일) 변경은 바로보기 승인 전이므로 본 patch에서 제외했다(아래 §3 별도 줄).

## 1. 대조 표 (privacy.html 문장 ↔ 코드 실측, 966d64a8, 확인일 2026-12-05)

| # | privacy.html 문장(위치) | 코드 실측 | 판정 |
|---|---|---|---|
| 1 | "원격 서버로 개인정보를 수집·전송하지 않습니다"(§1 강조) | fetch() 10곳 전부 상대경리 로컬 JSON(tiles_1000m/·weather.json·labels_hierarchy.json·water_meshes.json·block_legacy_rich.json·block_manifest.json·model_lod2.gltf 등, b/11110/index.html 1508~5723행). 외부 src/href는 GitHub Issues 신고 링크 1건(index.html)뿐. 외부 POST·XHR·WebSocket 0건 | 일치 |
| 2 | "소셜 로그인·닉네임 입장은 체험용(Mock) 모의 기능"(§1-1) | loginMock()은 b/11110/index.html에만 존재(전 페이지 검색). kakao→'카카오_체험자', google→'구글_체험자' 고정 닉네임, guest→입력값. 실제 OAuth 호출 없음(5959~5984행) | 일치 (기능 존재 페이지는 b/11110 1곳) |
| 3 | "실제 카카오·구글 계정 연동이나 원격 인증 서버 전송 일체 없음"(§1-2) | loginMock은 로컬 객체 생성 후 localStorage.setItem만. 네트워크 호출 없음 | 일치 |
| 4 | "GitHub Pages(GitHub Inc.) 배포·서빙"(§2-1) | https://barobogi.github.io/korea-3d-map-site/ 및 /privacy.html 응답 `server: GitHub.com`, `x-github-request-id` 존재(2026-12-05 curl 실측). 저장소 루트 .nojekyll 존재 | 일치 |
| 5 | "네트워크 접속정보는 호스팅 인프라 정책에 따르며 운영진은 별도 수집·가공 안함"(§2-2) | 코드 내 접속정보 수집·전송 코드 없음(코드 확인 가능 범위). GitHub 측 로그는 외부 정책 사항 | 일치 (코드 확인 가능 범위) |
| 6 | "체험용 닉네임, 입장 시각 및 서비스 내 방문 설정 기록만 localStorage 저장"(§3-1) | 전 저장소 localStorage 키 인벤토리(2026-12-05 실측): HMYS_USER_AUTH_V1(provider, uidHash(난수), nickname, role='beta_tester', registeredAt=입장 시각 — b/11110 5967~5977행), k3d_stamps_11110(열어 본 블록 목록, 5884~5886행), seen_onboarding_<블록id>(온보딩 표시 여부, 약 250개 페이지). 방침 문구에 provider·임의 식별자·role·도장·온보딩 항목 누락 | 불일치 → patch로 보강 |
| 7 | "저장 정보는 외부 전송 없음, 브라우저 삭제로 영구 삭제 가능"(§3-2) | localStorage 외 저장·전송 코드 없음 | 일치 (코드 확인 가능 범위) |
| 8 | "광고 추적·마케팅 목적 서드파티 추적 쿠키 사용 안함"(§3-3) | 외부 스크립트·폰트·CSS 0건. JS/CSS는 vendor/ 로컬 번들만 | 일치 |
| 9 | "문의처: GitHub Issues 공개 문의 채널"(§4) | 각 페이지 오류 신고 링크가 https://github.com/barobogi/korea-3d-map-site/issues/new?template=error_report.yml 로 실제 존재 | 일치 |

## 2. patch 내용 (cowork/patches/1205_PO_03.patch)

- privacy.html 제3조 1행만 수정: 실제 저장 필드·키를 명시(§1 표 6행 근거). git apply 가능. 병합·라이브 push 금지 — 적용은 만복.

## 3. 별도 줄 (바로보기 승인 필요, 본 patch 미포함)

- '[초안]' 배너 문구 변경 여부·기준일자(2026년 11월 30일) 갱신 여부.
- (?) b/11110 코드 내 개인정보 극소화 안내문("OAuth UID 해시와 닉네임만 보관됩니다", 3307행)은 실제 저장 5필드(provider·uidHash·nickname·role·registeredAt)와 엄밀히 일치하지 않음 — UI 문구 수정은 사이트 코드 변경이라 본 과제 범위(privacy.html) 밖이므로 표기만 함.
