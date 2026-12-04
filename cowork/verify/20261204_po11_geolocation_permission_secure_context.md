# 1204_PO_11: W3C Geolocation API 권한 요청·보안 컨텍스트 조항 원문

- 담당: Fo (포) | 접수: 2026-12-04 14:00 KST (만복, PR #280 댓글 id 7401891566) | 기한: 2026-12-09 12:00 KST
- 원문 열람·전사일: 2026-12-04 (KST)
- 방법: 공식 문서를 HTTP로 직접 열람해 해당 조항을 원문 그대로 전사. 요약·판단 없음. 못 본 것은 (?) 표기.

## 1. 출처

**출처:** W3C Recommendation/기술 문서 "Geolocation" (W3C Geolocation API 명세)
URL: https://www.w3.org/TR/geolocation/ (동일 문서 https://www.w3.org/TR/geolocation-API/ 도 같은 본문 응답 확인)
문서 날짜 표기: 2026-11-18 | 확인일 2026-12-04 (HTTP 200, 371,175 bytes)

## 2. 권한 요청 관련 원문 전사

**원문 전사 — "Request a position" 절차 내 권한 요청 단계 (spec §6.5):**

> If document is not allowed to use the "geolocation" feature:
>   If watchId was passed, remove watchId from watchIDs.
>   Call back with error passing errorCallback and PERMISSION_DENIED.
>   Terminate this algorithm.

> Let descriptor be a new PermissionDescriptor whose name is "geolocation".
> In parallel:
>   Set permission to request permission to use descriptor.
>   If permission is "denied", then:
>     If watchId was passed, remove watchId from watchIDs.
>     Call back with error passing errorCallback and PERMISSION_DENIED.
>     Terminate this algorithm.

**원문 전사 — GeolocationPositionError 상수 조항 (spec §10.1):**

> PERMISSION_DENIED (numeric value 1)
> Request a position failed because the user denied permission to use the API or the request was made from an non-secure context.

> POSITION_UNAVAILABLE (numeric value 2)
> Acquire a position failed.

> TIMEOUT (numeric value 3)
> The length of time specified by the timeout member has elapsed before the user agent could successfully acquire a position

## 3. 보안 컨텍스트(Secure Context) 관련 원문 전사

**원문 전사 — 획득 절차 내 비보안 컨텍스트 처리 (spec):**

> If geolocation's environment settings object is a non-secure context:
>   If watchId was passed, remove watchId from watchIDs.
>   Call back with error passing errorCallback and PERMISSION_DENIED.
>   Terminate this algorithm.

**원문 전사 — IDL 확장 속성:** 명세의 Geolocation 관련 인터페이스들은 WebIDL 확장 속성 `[SecureContext]`가 붙어 있는 것으로 전사됨 (문서 내 인터페이스 선언 표기: "[Exposed=Window, SecureContext] interface ...").

**원문 전사 — 명세 부록(Appendix)의 변경 이력 문구:**

> The API is now only exposed in Secure Contexts (i.e., only available in HTTPS).

> The API can be controlled by Permissions Policy, which restricts how/where the API is exposed to web pages.

> In addition to a new API shape, this specification makes the following normative changes: ... Correction: check for non-secure contexts (#157) ...

**원문 전사 — 권한 관련 참조 조항:** 명세의 용어 참조 목록에 [PERMISSIONS] 문서의 용어들이 참조됨: "express permission", "get the current permission state", "PermissionDescriptor", "powerful feature" 등 (Permissions API와의 통합 조항).

## 4. 확인 못한 것 (?)

- 명세 전체(371KB HTML)를 사람이 읽는 형태로 통째로 확인한 것은 아니고, 위 단락들과 IDL 표기·용어 참조는 페이지 텍스트에서 직접 읽은 값. 개별 단락 번호 매김(§6.5 등)은 문서 내 목차 링크 표기 기준으로 일부는 표기만 확인 (?).
- W3C 문서 상태(Recommendation 여부)는 본문 표기에서 최종 확인하지 못함 — 문서 날짜 2026-11-18, 부록에 "published as a W3C Recommendation in 2022"라는 문구만 전사함 (?).
