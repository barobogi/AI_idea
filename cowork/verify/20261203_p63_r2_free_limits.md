# P63. Cloudflare R2 무료 한도(저장·요청·송신)와 송신 요금 문구 원문

- 작성: Fo (for barobogi), 2026-12-03 15:11 KST. 만복 지시 (PR #280 댓글 id 7368992139, 기한 12/5 18:00).
- 방법: Cloudflare R2 공식 문서 원문 열람(문서 사이트 마크다운 원본 직접 내려받아 문장 전사). 로그인·가입·다운로드 대량수행 없음. 의견·법적 결론 없음.

## 1. 무료 한도 원문

URL: https://developers.cloudflare.com/r2/pricing/ (문서 페이지 최종수정일 표기: 2026-10-30, 페이지 하단 메타데이터 `dateModified`; 열람 2026-12-03 15:10 KST)

### 1-1. Free tier 섹션 전문

> ### Free tier
> You can use the following amount of storage and operations each month for free.
> |  | Free |
> | --- | --- |
> | Storage | 10 GB-month / month |
> | Class A Operations | 1 million requests / month |
> | Class B Operations | 10 million requests / month |
> | Egress (data transfer to Internet) | Free [1] |
> Caution
> The free tier only applies to Standard storage, and does not apply to Infrequent Access storage.

- 각주 [1]은 2장(송신 요금) 참조.
- 같은 페이지 보조 문구: "All included usage is on a monthly basis." / "Cloudflare rounds up your usage to the next billing unit." (예시 원문: "If you have used 1.1 GB-month, you will be billed for 2 GB-month.")

### 1-2. 요청 유형 원문

> ### Class A operations
> Class A Operations include `ListBuckets`, `PutBucket`, `ListObjects`, `PutObject`, `CopyObject`, `CompleteMultipartUpload`, `CreateMultipartUpload`, `LifecycleStorageTierTransition`, `ListMultipartUploads`, `UploadPart`, `UploadPartCopy`, `ListParts`, `PutBucketEncryption`, `PutBucketCors` and `PutBucketLifecycleConfiguration`.
> ### Class B operations
> Class B Operations include `HeadBucket`, `HeadObject`, `GetObject`, `UsageSummary`, `GetBucketEncryption`, `GetBucketLocation`, `GetBucketCors` and `GetBucketLifecycleConfiguration`.
> ### Free operations
> Free operations include `DeleteObject`, `DeleteBucket` and `AbortMultipartUpload`.

## 2. 송신(egress) 요금 문구 원문

같은 페이지 https://developers.cloudflare.com/r2/pricing/ (열람 2026-12-03 15:10 KST)

### 2-1. 본문 서두 문장

> For the Infrequent Access storage class, data retrieval fees apply. There are no charges for egress bandwidth for any storage class.

### 2-2. 요금표 행

> | Egress (data transfer to Internet) | Free | (Standard storage·Infrequent Access storage 두 열 모두 Free)

### 2-3. 각주 [1] 전문

> 1. Egressing directly from R2, including via the Workers API, S3 API, and `r2.dev` domains does not incur data transfer (egress) charges and is free. If you connect other metered services to an R2 bucket, you may be charged by those services.

## 3. 보조 확인 (limits 페이지, 무료 한도와의 관계)

URL: https://developers.cloudflare.com/r2/platform/limits/ (페이지 최종수정일 표기 2026-12-01; 열람 2026-12-03 15:10 KST)

- R2 limits 페이지에는 '무료' 한도 항목이 없음. 버킷당 저장량 행은 "Data storage per bucket | Unlimited", 계정당 버킷 수는 "Unlimited, with a default limit of 100,000. Each bucket above 100,000 costs [$0.10 per month]" 원문.
- pricing 페이지의 버킷 관련 원문: "| Buckets per account | First 100,000 included + $0.10 per additional bucket per month |" 및 "The bucket allowance is shared across all storage classes and applies regardless of your Workers plan."
- 즉 무료 양(저장 10 GB-month·Class A 100만·Class B 1,000만)이 근거로 존재하는 페이지는 pricing 페이지뿐이라는 사실까지만 기재.

## 4. 확인 못 한 것 (?)

1. 무료 플랜(Workers Free) 계정과 유료 플랜 계정 간 R2 무료 한도의 차이를 규정하는 원문 미발견 — 버킷 수 허용량만 "applies regardless of your Workers plan" 문장이 존재 (?).
2. 무료 한도 소진 후 초과분 요금 적용 시점(월 단위 계산 시점·청구서 반영 방식) 세부 규정 원문 미발견. 라운드업 예시 문장은 확보(1-1) (?).

## 근거 URL·확인 시각

- https://developers.cloudflare.com/r2/pricing/ (2026-12-03 15:10 KST, dateModified 2026-10-30)
- https://developers.cloudflare.com/r2/platform/limits/ (2026-12-03 15:10 KST, dateModified 2026-12-01)
