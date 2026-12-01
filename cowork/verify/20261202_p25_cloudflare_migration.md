# P25: Cloudflare Pages·R2·PMTiles 이전 절차 근거 (작성일 2026-12-01)

- 지시: 만복 2026-12-01 22:55 (PR #273 댓글, 점검표 10칸)
- 목적: Cloudflare 이전을 바로보기님이 승인하면 바로 착수할 수 있도록 이전 절차를 근거로 확정
- 기한: 2026-12-02 14:00 KST
- 방법: 공식 문서 원문 직접 확인 + 현 저장소 실측. 계정 생성 시도·키 기재 없음. 법적 결론 단정 없음. 확인 못 한 값은 (?) 표기.
- 비교 대상(현 배포): GitHub Pages https://barobogi.github.io/korea-3d-map-site/ (만복 실측 사이트 용량 282MB, 2026-12-01)

## 표 1. R2 오브젝트 최대 크기 · Range 요청(PMTiles 필수) · 퍼블릭 버킷 CORS 설정 근거

| 항목 | 공식 문서 수치·문구 | 출처(URL) | 확인일 |
|---|---|---|---|
| R2 오브젝트 최대 크기 | "Object size 5 TiB per object" (오브젝트당 5 TiB) | https://developers.cloudflare.com/r2/platform/limits/ | 2026-12-01 |
| 최대 업로드 크기 | "5 GiB (single-part) / 4.995 TiB (multi-part)" — 단일 요청 5 GiB, 멀티파트 4.995 TiB | https://developers.cloudflare.com/r2/platform/limits/ | 2026-12-01 |
| Range 요청 지원 | S3 호환 API 표에서 GetObject·HeadObject 항목 "✅ Range" (HeadObject의 Range는 효과 없음 명시) | https://developers.cloudflare.com/r2/api/s3/api/ | 2026-12-01 |
| PMTiles가 Range를 쓰는 근거 | "PMTiles, an open archive format for pyramids of tile data, accessible via HTTP Range Requests" | https://protomaps.com/docs/pmtiles/cloud-storage | 2026-12-01 |
| PMTiles CORS 필요성 | PMTiles js README: "Archives on cloud storage may require CORS", CORS 설정은 Protomaps Cloud Storage 문서 참조(공급자별 안에 Cloudflare R2 포함) | https://github.com/protomaps/PMTiles (README) · https://protomaps.com/docs/pmtiles/cloud-storage | 2026-12-01 |
| 퍼블릭 버킷 공개 방법(2가지) | ① 커스텀 도메인 ② r2.dev 서브도메인(비프로덕션 용도). 커스텀 도메인만 WAF·캐시·봇 관리 가능 | https://developers.cloudflare.com/r2/buckets/public-buckets/ | 2026-12-01 |
| r2.dev 제한 | "rate-limited", "hundreds of requests/second" 초과 시 429 Too Many Requests, 프로덕션에는 커스텀 도메인 권장 | https://developers.cloudflare.com/r2/platform/limits/ | 2026-12-01 |
| CORS 설정 방법 | 대시보드(버킷 Settings > CORS Policy > JSON) 또는 Wrangler CLI. 커스텀 도메인 연결 시 유효한 Origin 헤더가 있는 교차출처 요청에 CORS 응답 헤더 자동 반영. CORS 관련 변경 후 캐시 퍼지 필요 명시 | https://developers.cloudflare.com/r2/buckets/cors/ | 2026-12-01 |
| CORS 정책 예시(공식 문서 예) | AllowedOrigins / AllowedMethods / AllowedHeaders / ExposeHeaders(예: ETag) / MaxAgeSeconds JSON 구조 | https://developers.cloudflare.com/r2/buckets/cors/ | 2026-12-01 |

- 긴장점(단정 없이 나열): r2.dev는 레이트 리밋이 있어 프로덕션용으로 권장되지 않음(공식 문서 기준). 커스텀 도메인은 해당 도메인이 같은 Cloudflare 계정의 존(zone)으로 등록돼 있어야 함(공식 문서 기준).
- 참고: 현 저장소에는 .pmtiles 파일 0건(2026-12-01 실측, 표 2와 같은 실측). PMTiles 관련 행은 향후 PMTiles 도입 시 필요한 R2 요건 정리용.

## 표 2. Pages 대비 R2에 올릴 파일 구성안(앱/타일 분리)

### 현 저장소 실측 (barobogi/korea-3d-map-site main 브랜치, git tree API, 2026-12-01)

| 항목 | 실측값 |
|---|---|
| 총 파일 수 | 4,843개 |
| 총 용량 | 300,109,299바이트(약 286 MiB) — 만복 실측 사이트 282MB와 일치 수준 |
| 최대 단일 파일 | b/28185/blocks/28185_B01_송도_센트럴파크_트라이보울/model_lod3.gltf 1,439,498B(약 1.4 MiB) |
| 확장자 분포 | json 4,072 · gltf 451 · webp 251 · html 34 · png 14 · md 9 · js 5 · jpg 3 |
| .pmtiles 파일 | 0건 |

### 디렉터리별 분포(상위 8개, 용량 내림차순, 실측 2026-12-01)

| 경로 | 파일 수 | 용량 |
|---|---|---|
| b/11680 (강남구 등) | 255 | 62,897,502B |
| b/28185 (인천 송도 등) | 203 | 61,015,567B |
| b/11710 (서울 동부지방법원 등) | 204 | 59,247,638B |
| b/11140 (중구 등) | 204 | 57,641,983B |
| b/11110 | 1,582 | 36,629,938B |
| b/11215 (종로 등) | 1,778 | 12,148,007B |
| b/50110 | 389 | 3,585,524B |
| b/11440 | 36 | 3,259,246B |

- 상위 8개 디렉터리 합계 약 296MB / 전체 300MB → 용량은 b/<동코드>/blocks 자산(gltf·webp)이 대부분, 앱 파일(html/js/css·소형 json)은 수 MB 수준.

### Pages 무료 한도(공식 문서)와의 대조

| 항목 | Pages 무료(공식) | 현재 저장소 실측 | 판정(사실만) |
|---|---|---|---|
| 파일 수 | 20,000개 | 4,843개 | 여유 |
| 단일 파일 크기 | 25 MiB | 최대 약 1.4 MiB | 여유 |
| 출처 | https://developers.cloudflare.com/pages/platform/limits/ (확인 2026-12-01) | git tree API 실측 | — |

- 공식 Pages 문서는 더 큰 파일은 "R2에 올려 퍼블릭 버킷으로" 서빙할 것을 권장(25 MiB 한도 안내 옆 안내문).

### 구성안(제안, 채택은 바로보기·만복 결정)

| 구성 | 대상 | 근거 |
|---|---|---|
| Pages 유지 | html/js/css, 소형 json·md 등 앱 파일(수 MB 수준) | 용량·파일 수 모두 Pages 무료 한도 내 |
| R2 이동 대상 | b/<동코드>/blocks/** 자산(model_lod3.gltf·webp 등, 약 296MB) | 디렉터리 단위 분리 시 앱/자산 경계가 깔끔함. 파일별 25MiB 한도는 현재 미충돌이라 필수는 아님 |
| 판단 근거 | 지금 당장 한도 충돌은 없음. 이전을 하는 이유는 ① P24에서 확인한 GitHub Pages 1GB·100GB/월 한도 대비 R2의 5 TiB 오브젝트·이그레스 무료 ② 확장 여유 | R2 무료 한도: 저장소 10 GB-month, Class A 100만/월, Class B 1,000만/월, 이그레스 무료(https://developers.cloudflare.com/r2/pricing/, 확인 2026-12-01) — 현재 300MB는 10GB 내 |

## 표 3. 이전 순서 체크리스트 10단계 (소요는 별도 표기 없는 한 예상치이며 실측이 아님)

| 단계 | 내용 | 소요(예상) | 되돌리기 |
|---|---|---|---|
| 1 | 전제 확인: 커스텀 도메인 보유 여부·Cloudflare 존 등록 여부. 커스텀 도메인이 없으면 r2.dev(비프로덕션)만 가능 | 확인 작업(수 분) | 없음(조사 단계) |
| 2 | R2 버킷 생성(무료 한도 내. 계정·가입·결제는 바로보기 승인 범위이며 이 문서에서 시도하지 않음) | 수 분 | 버킷 삭제 |
| 3 | 자산 업로드: S3 호환 업로드(rclone 예시: rclone copyto LOCAL r2:/BUCKET/REMOTE --s3-chunk-size=256M, PMTiles 공식 문서 예시). 286MiB라 대역폭에 따라 수십 분 내외 추정 | 수십 분 내외(예상) | 오브젝트 삭제 |
| 4 | CORS 정책 등록: AllowedOrigins(배포 도메인)·AllowedMethods(GET) 등 JSON으로 설정 | 수 분 | 정책 삭제 |
| 5 | 퍼블릭 액세스 활성화: r2.dev 또는 커스텀 도메인 연결(도메인 상태 Initializing→Active는 수 분 소요라고 공식 문서 명시) | 수 분 | 도메인 Disable / r2.dev 비활성화 |
| 6 | 앱 코드에서 자산 URL 교체(b/<동코드>/… 기준 URL을 R2 주소로) 후 Draft PR | 코딩·검증 포함 수십 분(예상) | PR 되돌리기(현 GitHub Pages 배포는 그대로 유지) |
| 7 | 실측 검증: ① Range 요청(curl -H "Range: bytes=0-99" → 206 Partial Content) ② Origin 헤더 포함 요청으로 CORS 응답 헤더 확인 ③ 429 여부(r2.dev 사용 시) | 수 분 | 없음(측정) |
| 8 | 캐시 확인: 커스텀 도메인 사용 시 기본 캐시 동작·Cache Everything 필요 여부 확인. CORS 정책 변경 후 캐시 퍼지(공식 문서 명시) | 수 분 | 캐시 퍼지 |
| 9 | 전환: GitHub Pages 주소를 유지한 채 신규 URL 공개 후 점진 전환 | 예상(전환 방식에 따라 다름) | 앱 URL 원복(단일 PR) |
| 10 | 정리·모니터링: R2 사용량·429 감시. 구 GitHub Pages 원본 유지 기간은 별도 결정 사항 | 지속 | 원본 유지 중에는 즉시 롤백 가능 |

### 긴장점(단정 없이 나열)

1. r2.dev는 프로덕션용으로 권장되지 않음(레이트 리밋·429). 프로덕션은 커스텀 도메인 필요 → 커스텀 도메인 보유 여부가 첫 단계 관문 ((?): 사용 가능한 도메인 목록은 미확인).
2. 커스텀 도메인은 같은 Cloudflare 계정의 존 등록이 전제(공식 문서). 도메인이 Cloudflare 외부 등록기관에 있으면 부분(CNAME) 설정이 필요하다고 문서 안내.
3. Pages 무료 한도(20,000파일·25MiB)와 현재 사이트는 충돌 없음 → 이전이 필수인지는 정책 판단 사안이며 이 문서는 판단하지 않음.
4. 단일 PUT 5 GiB 제한: 5 GiB 초과 오브젝트는 멀티파트 업로드 필요(공식 문서). 현재 최대 파일 1.4MiB라 해당 없음.
5. 소요 수치는 모두 예상이며 실측이 아님. 계정 생성·키 발급·결제는 이 문서 범위 밖.

## 출처 일람 (모두 2026-12-01 확인)

1. https://developers.cloudflare.com/r2/platform/limits/ (R2 한도, 마지막 업데이트 Oct 30, 2026 표기)
2. https://developers.cloudflare.com/r2/api/s3/api/ (S3 API 호환성 — GetObject Range)
3. https://developers.cloudflare.com/r2/buckets/public-buckets/ (퍼블릭 버킷, 마지막 업데이트 Nov 12, 2026 표기)
4. https://developers.cloudflare.com/r2/buckets/cors/ (CORS 설정, 마지막 업데이트 Sep 23, 2026 표기)
5. https://developers.cloudflare.com/r2/pricing/ (R2 요금·무료 한도)
6. https://developers.cloudflare.com/pages/platform/limits/ (Pages 한도, 마지막 업데이트 Nov 28, 2026 표기)
7. https://protomaps.com/docs/pmtiles/cloud-storage (PMTiles Range·공급자별 CORS)
8. https://github.com/protomaps/PMTiles (README — CORS·rclone 업로드 예시)

## 점검표(지시서 10칸) 대응

| 칸 | 내용 | 대응 |
|---|---|---|
| 1 목적 | 승인 즉시 착수 가능한 이전 절차 근거 확정 | 본 문서 전체 |
| 2 산출물 | 새 Draft PR 1개, 표 3개 순서 고정 | 표 1·2·3 순서 유지 |
| 3 규격 | md 1개 | 본 파일 |
| 4 대상 | Cloudflare Pages·R2·PMTiles 공식 문서만 + 현 GitHub Pages 주소 비교용 | 표 1·2에 반영, 현 배포 주소 상단 기재 |
| 5 구성 | 표 3개 순서 고정 | 유지 |
| 6 경로 | cowork/verify/20261202_p25_cloudflare_migration.md | 본 파일 위치 |
| 7 금지 | 계정·키·결제정보 기재, 계정 생성 시도, 법적 결론 단정, 미확인값 단정 | 준수. 계정 관련은 문서화만, (?) 표기 유지 |
| 8 기한 | 2026-12-02 14:00 KST | 12/1 완료 |
| 9 증거 | PR 번호와 본문 요약에 각 표의 (?) 개수 기재 | PR 본문에 기재(총 1건) |
| 10 막히면 | PR 코멘트로 질문 | 해당 없음(질문 필요점 없음) |

## (?) 목록

- 표 1: 0건
- 표 2: 0건
- 표 3: 1건 — 사용 가능한 커스텀 도메인(및 Cloudflare 존 등록 여부) 미확인
- 기타: 소요 수치는 전부 예상 표기((?)가 아닌 '예상'으로 구분)
