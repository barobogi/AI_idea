# 1204_PO_07: OSM 타일 정책·출처 문구 원문

- 확인일: 2026-12-04 (KST)
- 만복 지시: 2026-12-04 12:16 포 브리핑 (사용자 전달). 상세 지시 원문은 PR #280에 12/4 08:20 기준 미게시 — 제목·기한 기준으로 작성 (?).
- 표준: 원문 인용만, 의견 금지, 확인 못한 것은 (?).
- 원문 취득 방법: ① OSMF 운영 사이트 operations.osmfoundation.org/policies/tiles/ (HTTP 200), ② openstreetmap.org/copyright (HTTP 200). 아래는 라이브 열람 원문 그대로.

## 1. OSMF Tile Usage Policy (operations.osmfoundation.org/policies/tiles/)

### 1-1. 서두 원문

> OpenStreetMap (OSM) data is free for everyone to use. Our tile servers are not: they are funded by donations and sponsorship, and capacity is limited. To protect the service for mappers and the wider community, you must follow this policy when using tiles from tile.openstreetmap.org.
>
> We welcome creative uses and do not require you to use a specific API. However, heavy or inappropriate use harms others' ability to edit and view the map. We may block access, without notice, if your usage degrades the service. We may try to contact you if possible, but cannot guarantee this.
>
> Availability is best-effort: there is no SLA or guarantee. All OSMF services are also covered by the OSMF Terms of Use.
>
> If you cannot meet these requirements, please use an alternative OSM-derived service (see below), or run your own.

### 1-2. Quick summary 원문

> You must:
> - Use the correct URL: https://tile.openstreetmap.org/{z}/{x}/{y}.png.
> - Provide visible licence attribution, following the Attribution Guidelines.
> - Send a valid HTTP User-Agent that clearly identifies your application (or a platform X-Requested-With app ID where set automatically).
> - From web pages, ensure a valid HTTP Referer header is sent.
> - Cache tiles locally according to HTTP caching headers (or at least 7 days if your cache cannot read them).
> - Avoid encouraging or enabling copyright infringement.
>
> You must not:
> - Bulk download ("scrape") tiles or offer prefetch features.
> - Send Cache-Control: no-cache, Pragma: no-cache, or similar no-cache headers by default.
> - Set a restrictive Referrer-Policy that prevents the HTTP Referer header being sent.
> - Use the HTTP URL http://tile.openstreetmap.org/{z}/{x}/{y}.png, use the HTTPS URL from above.
> - Masquerade as another app's User-Agent, or rely on a library's default User-Agent.
>
> You should (recommended):
> - Avoid hard-coding the tile URL; allow switching without needing a software update.
> - Add a "Report a map issue" link to https://www.openstreetmap.org/fixthemap.
> - Publish a contact email on your website or app store listing.
> - Support HTTP/2 or HTTP/3 for efficient multiplexed downloads.

### 1-3. 본문 조항 원문 (발췌)

> 1. Correct tile URL — Use exactly: https://tile.openstreetmap.org/{z}/{x}/{y}.png Other subdomains or hostnames may be slower or withdrawn without notice.

> 2. Attribution and licensing — Show OpenStreetMap licence attribution clearly on the map (typically bottom-right). Typically: © OpenStreetMap contributors See: Attribution Guidelines. Do not actively or passively encourage copyright infringement. Do not hide attribution beneath UI, behind toggles, or off-screen.

> 3.4 Apps, Library defaults & Software Development Kits (identification required) — Many HTTP clients and Software Development Kits (SDK) use a generic User-Agent header (e.g. okhttp/x.y, Go-http-client/1.1, python-requests/x.y, Java/1.8, curl/x.y). Traffic that uses these defaults will be blocked because we cannot identify or contact the actual application. ... Enforcement: Traffic using generic defaults, referer-stripping, or spoofed identities may be blocked without notice.

> 4. Prohibited: bulk downloading ("scraping") and offline use — Bulk downloading is any pre-emptive fetching of tiles other than those a user is actively viewing. This includes, but isn't limited to: "Pre-seeding" large areas or multiple zoom levels in advance. Building tile archives (e.g. .zip, .mbtiles) for later distribution. Automated scans across wide bounding boxes, especially at high zoom (z≥14). Headless bots that pan/zoom the map to force rendering. Offline use is not permitted on tile.openstreetmap.org. Features such as "Download city/country for offline use" or "Save area for later" rely on prefetch/bulk downloading and are therefore prohibited. ... Note: If you require offline maps, use self-hosted tiles or a provider that explicitly allows offline/prefetching. Vector tiles are often more suitable for this use-case.

> 5. Caching proxies — We generally do not recommend putting your own caching proxy in front of tile.openstreetmap.org. If you do, it must: Set a clear, contactable User-Agent identifying the organisation/service. Honour server caching headers or the minimum 7-day TTL rule above.

> 6. Privacy — Use of OSMF services is subject to the OSMF Privacy Policy. Do not submit personal or confidential data to our services. We publish anonymised, aggregated usage data for research and operations, including summary data on tiles accessed and websites/apps using the service.

- 요약 문장 "Attribution Guidelines" 링크 대상(wiki 문서)의 본문은 이 문서 범위 밖 (?).

## 2. OpenStreetMap Copyright and License (openstreetmap.org/copyright)

### 2-1. 라이선스 요약 원문

> OpenStreetMap is open data, licensed under the Open Data Commons Open Database License (ODbL) by the OpenStreetMap Foundation (OSMF). In summary: You are free to copy, distribute, transmit and adapt our data, as long as you credit OpenStreetMap and its contributors. If you alter or build upon our data, you may distribute the result only under the same license. The full legal code at Open Data Commons explains your rights and responsibilities.

> Our documentation is licensed under the Creative Commons Attribution-ShareAlike 2.0 license (CC BY-SA 2.0).

### 2-2. 출처 표기 요구 원문

> Where you use OpenStreetMap data, you are required to do the following two things:
> Provide credit to OpenStreetMap by displaying our attribution notice.
> Make clear that the data is available under the Open Database License.

> Generally speaking, to make clear that the data is available under the Open Database License, you may link to this copyright page. If you are distributing OSM in data form, please name and link directly to the license(s). In media where links are not possible (e.g. printed works), please include the full URL on the page, e.g. https://www.openstreetmap.org/copyright.

## 확인 못한 것 (?)

- 만복 상세 지시 원문 미게시 — 제목·기한 기준 작성.
- ODMb 정식 명칭은 원문 페이지의 표기("Open Data Commons Open Database License (ODbL)") 그대로 전사했다.
- OSMF Terms of Use, OSMF Privacy Policy, Attribution Guidelines(wiki) 본문은 별도 문서로 이번 범위 밖이다.
- 법적 결론 판정 없음 (만복 표준 준수).
