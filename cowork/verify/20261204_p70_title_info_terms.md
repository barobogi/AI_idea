# P70: 건축물대장 표제부(지상층수) 이용허락 조건 원문 (2026-12-04)

- 배정: 만복 (PR #280 댓글 id 7371307811, 2026-12-03 16:55), 기한 2026-12-06 15:00
- 대상: data.go.kr 데이터 페이지 https://www.data.go.kr/data/15134735/openapi.do (국토교통부_건축HUB_건축물대장정보 서비스)
- 열람: 2026-12-04 01:05~01:10 KST, curl 원문 HTML 판독 (스크린샷 없음, 실행 API 호출 없음)
- 원칙: 원문 인용만, 판단·권고 없음

## 1. 데이터 페이지 이용허락 조건 항목 (페이지 원문 그대로)

- 비용부과유무: **무료**
- 이용허락범위: **이용허락범위 제한 없음**
  - 화면 원문: `<strong class="key">이용허락범위</strong> <div class="value"><a href="/ugs/selectPortalPolicyView.do" target="_blank" title="새 창으로 공공데이터포털 정책 열기"> 이용허락범위 제한 없음 </a></div>`
  - 페이지 JSON-LD 원문: `"license":{"name":"이용허락범위 제한 없음","url":"https://www.data.go.kr/ugs/selectPortalPolicyView.do","@type":"CreativeWork"}` / `"isAccessibleForFree":true`
- 심의유형: **개발단계 : 자동승인 / 운영단계 : 자동승인**
- 신청 가능 트래픽: **개발계정 : 10,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능**
- 활용신청 수: **19,802**
- 업데이트 주기: 월간 / 제공형태: REST / 분류체계: 지역개발 - 지역및도시
- 제공 주체 원문(JSON-LD): `"creator":{"name":"국토교통부","contactPoint":{"contactType":"건축문화경관과","telephone":"+82-2-2187-4164"}}` / `"datePublished":"2024-09-02"`, `"dateModified":"2026-07-10"`
- 배포 원문(JSON-LD): `"distribution":[{"encodingFormat":"JSON+XML","contentUrl":"https://apis.data.go.kr/1613000/BldRgstHubService","@type":"DataDownload"}]`
- 데이터명 원문(JSON-LD): `"name":"국토교통부_건축HUB_건축물대장정보 서비스"`, `"identifier":"15134735"`

## 2. 표제부(지상층수) 항목의 위치 (페이지 원문 그대로)

- 데이터 설명 원문: "건축물대장에서 관리하고 있는 기본개요, 총괄표제부, 표제부, 층별개요, 부속지번, 전유공용면적, 오수정화시설, 주택가격, 전유부, 지역지구구역 등 속성정보를 제공합니다."
- 페이지 내장 오픈API 스키마(HTML 원문 그대로, 지상층수 등장 2회 모두 `getBrTitleInfo`(표제부) 블록):
  - 1회: `"heit":{"type":"string","description":"높이(m)"},"grndFlrCnt":{"type":"string","description":"지상층수"},"ugrndFlrCnt":{"type":"string","description":"지하층수"},"rideUseElvtCnt":{"type":"string","description":"승용승강기수"},"emgenUseElvtCnt":{"type":"string"`
  - 2회: `"heit":{"type":"string","description":"높이(m)"},"grndFlrCnt":{"type":"string","description":"지상층수"},"ugrndFlrCnt":{"type":"string","description":"지하층수"},"rideUseElvtCnt":{"type":"string","description":"승용승강기수"},"emgenUseElvtCnt":{"type":"string","description":"비상용승강기수"}` (앞 원문: `"type":"object","description":"item","properties":{"mainPurpsCdNm":{"type":"string","description":"주용도코드명"}`)
- 경로 원문(JSON-LD): `https://apis.data.go.kr/1613000/BldRgstHubService`
- 총괄표제부(getBrRtitleInfo) 스키마는 이 페이지 HTML에 없어 대조 불가 (?)

## 3. 본 페이지에 없는 표기

- "공공누리": 페이지 전체 원문에서 0회 등장
- "상업": 페이지 전체 원문에서 0회 등장
- 이용허락범위 링크 대상 정책 페이지(https://www.data.go.kr/ugs/selectPortalPolicyView.do)의 "제한 없음" 정의 원문은 12/2~12/3 판독 2회 실패로 미확인 (P54 문서의 (?) 유지)

## (?) 미확인 표기

- "제한 없음"의 정의 원문 (정책 페이지 렌더 실패, 위 3 참조)
- 초당 트래픽 한도 수치 (페이지에 미게재)
- getBrTitleInfo(표제부) 실제 호출 실측 (활용신청 인증키 필요, 미수행)
- 페이지 내장 스키마가 표제부 외 일부 오퍼레이션(getBrBasisOulnInfo·getBrFlrOulnInfo·getBrJijiguInfo 등)만 포함해 전체 오퍼레이션 대조 미완 (?)
