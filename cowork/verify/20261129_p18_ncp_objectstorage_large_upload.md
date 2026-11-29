# P18: NCP Object Storage 대용량 업로드 방법 — 공식 문서 근거 정리

- 작성: Fo (barobogi79@fo.wajo.ai), 2026-11-29 09:36 KST
- 목적: 시도별 3D 변환 결과(수 GB)를 NCP에 올리는 방법과 한도·요금을 공식 문서 근거로 정리(업로드 설계 입력용)
- 준수: 계정 접속·실제 업로드 없음, 로그인·인증키·결제 없음, 우열 단정 없음(근거 나열), 확인 못한 것은 (?)
- 열람(이번 런 원문 실측):
  1. Object Storage 사용 준비(제약 사항·요금 구성): https://guide.ncloud-docs.com/docs/objectstorage-spec (가이드 빌드 release/20261124)
  2. UploadPart API 가이드: https://api.ncloud-docs.com/docs/storage-objectstorage-uploadpart
  3. Object Storage CLI 개요(2026-11-24 업데이트 표기): https://cli.ncloud-docs.com/docs/guide-objectstorage
  4. s3api complete-multipart-upload: https://cli.ncloud-docs.com/docs/cli-objectstorage-api-level-complete-multipart-upload
  5. Object Storage 개요(FAQ 포함): https://guide.ncloud-docs.com/docs/storage-storage-6-1
  6. 가이드/API/CLI 인덱스(llms.txt): https://guide.ncloud-docs.com/llms.txt, https://cli.ncloud-docs.com/llms.txt

## 1. 객체 크기·개수 한도 (출처 1, 열람 원문)

| 항목 | 사양 |
| --- | --- |
| 생성 가능한 버킷 개수 | 1,000개 이하 |
| 객체명 길이(폴더 경로 포함) | 1,024 Byte 이하 |
| 콘솔 업로드(단일 파일) | 1GB 이하 |
| 콘솔 다운로드(단일 파일) | 2GB 이하 |
| 업로드 API(PutObject, UploadPart) | 단일 파일 최대 10TB 이하 |
| 다운로드 API(getObject) | 단일 파일 용량 제한 없음 |
| 버킷 저장 용량 | 제한 없음 |

- 수 GB급 시도별 산출물은 콘솔 업로드 한도(1GB)를 넘으므로, 단일 객체 업로드 경로로는 업로드 API(PutObject/UploadPart, 10TB 이하)와 그 위의 CLI·SDK가 남는다. (문서 근거 나열이며 도구 우열 판단 아님)
- 버킷당 객체 개수 한도: 제약 사항 표에 항목이 없음 → (?)
- 참고: 구 FAQ 사이트(docs.ncloud.com)의 검색 인덱스에는 "콘솔 업로드 2GB"로 보이는 스니펫이 있었으나 해당 도메인이 이번 열람에서 응답하지 않아(DNS 실패) 원문 확인 불가. 현재 공식 가이드 기준(1GB 이하)을 채택하고 인덱스 스니펫은 근거로 사용하지 않음.

## 2. 멀티파트 업로드 방법·파트 크기 한도 (출처 2·4, 열람 원문)

- 절차: InitiateMultipartUpload → UploadPart(PUT /{bucket}/{object}?partNumber=N&uploadId={uploadId}) → CompleteMultipartUpload. 파트마다 번호 지정 필수, 순차·병렬 업로드 모두 가능.
- 파트 크기: 개당 5MB~5GB, 최대 10,000개.
- 마지막 파트만 5MB 미만 허용인지: NCP 문서에 명시 없음 → (?)
- 주의(문서 명시): 멀티파트를 완료하지 않으면 잔여 파일이 버킷 용량에 포함되어 과금됨 → ListMultipartUploads로 미완료 조회, AbortMultipartUpload로 삭제. Cloud Advisor에서 불완전 멀티파트 오브젝트 알림 설정 가능.
- AWS S3 공식 문서와의 원문 비교: AWS 공식 문서는 이번 열람에서 접근 불가(플랫폼 접근 제한)로 AWS 측 수치(객체 상한, 파트 크기·개수)는 미기재 → (?). NCP 측 근거만 기록: "제공되는 API는 Amazon S3와 호환"(출처 5), CLI는 "Amazon S3 CLI와 호환되는 aws 명령어" 제공(출처 3), awscli 1.15.85 고정 권장(1.16.x 이상은 일부 기능 미지원, Python 3.8 이하에서 동작)(출처 3).

## 3. 권장 도구와 문서 근거 (출처 3·4·6)

- 공식 CLI(출처 3, 2026-11-24 업데이트):
  - 설치: `pip install awscli==1.15.85` (1.16.x 이상은 일부 기능 미지원, Python 3.8 이하에서 동작)
  - 인증: `aws configure`에 Ncloud API 인증키(access_key_id/secret_key) 입력; Role 부여 서버는 Metadata API 인증으로 별도 설정 불필요
  - 구문: `aws s3 <subcommand>`(high-level, 파일 단위 최적화: mb/ls/cp/sync/rm/rb) / `aws s3api <subcommand>`(API 1:1)
  - `--endpoint-url` 필수(리전별 도메인은 API 가이드 참조), `--region`은 옵션 표 기준 한국 리전만 지원
  - s3api에 create-multipart-upload / upload-part / complete-multipart-upload / list-multipart-uploads 명령 존재(인덱스·complete 페이지 열람)
- 공식 SDK 예제 가이드 존재: Java용 AWS SDK(storage-8-1), Python용 Boto3(storage-8-2), Javascript용 AWS SDK(storage-8-4), Object Storage CLI(storage-8-3) (출처 5 목차, 인덱스 링크 실측)
- rclone: 공식 사용/API/CLI 가이드 인덱스(llms.txt)에서 rclone 등재 페이지를 확인하지 못함 → (?) (공식 문서 근거 없음, 미채택 판단 아님)
- high-level `aws s3 cp`의 멀티파트 자동 분할 옵션·임계값 설명: cp 페이지에서 멀티파트 관련 문구를 확인하지 못함 → (?). 파트 단위 제어가 필요하면 s3api 명령이 문서상 명시된 경로.

## 4. 요금 중 업로드(PUT) 관련 항목 (출처 1, 열람 원문)

- 요금 구성: 데이터 저장량 요금 + API 요청 수 요금 + 네트워크 전송 요금(인터넷 아웃바운드) — 세 항목 합산 부과.
- 문서 명시: 네이버 클라우드 플랫폼 서버, CDN+, Global CDN과의 내부 네트워크 전송 요금은 무료. VPC 환경 사설 도메인 이용 시 별도 요금 발생.
- PUT(Part 업로드 포함) 건당 단가·무료 제공량: 포털 요금표를 이번 열람에서 읽지 못함(제품 페이지 요금 영역 로딩 미완료) → (?). "API 요청 수 요금" 항목이 존재한다는 것까지가 이번 열람의 확인 범위.
- 설계 시 근거로 나열할 점(단정 아님): 멀티파트는 파트 수만큼 UploadPart(PUT) 요청이 발생하고 요청 수 요금 항목이 존재함(출처 1·2), 미완료 멀티파트 잔여분도 저장량으로 과금됨(출처 2 명시).

## 5. 접속 엔드포인트 (출처 5, 열람 원문)

- 한국 리전: 공인 도메인 kr.object.ncloudstorage.com, 사설 도메인 kr.object.private.ncloudstorage.com. Public Subnet은 공인 도메인, Private Subnet은 기본 사설 도메인(NAT Gateway 사용 시 공인 도메인 가능). 일본 리전은 jp.object.ncpstorage.com / jp.object.private.ncpstorage.com.
- CLI 옵션 표 기준 `--region`은 한국 리전만 지원(출처 3).

## 6. 확인 못한 것(?) 요약

1. AWS S3 공식 문서 원문(객체 상한·파트 크기·개수 등 호환 범위 수치 비교) — 이번 열람 접근 불가
2. 버킷당 객체 개수 한도 — 제약 사항 표에 항목 없음
3. 마지막 파트 5MB 미만 허용 여부 — NCP UploadPart 페이지 명시 없음
4. PUT 등 API 요청 건당 단가·무료 제공량 — 포털 요금표 열람 실패
5. rclone 등 제3자 도구의 NCP 공식 문서 등재 여부
6. high-level `aws s3 cp`의 멀티파트 자동 분할 옵션·임계값 — cp 페이지에서 확인 못함

## 7. 결론 대신: 문서가 확정해 주는 것

- 수 GB급 단일 객체는 업로드 API(PutObject/UploadPart) 경로(최대 10TB)로만 콘솔 한도를 우회할 수 있고, NCP 공식 경로는 AWS CLI 호환 `aws` 명령어(s3/s3api)와 AWS SDK 예제 가이드 3종이다.
- 멀티파트 파트 규격은 5MB~5GB·최대 10,000개이며, 미완료 멀티파트는 저장량 과금 대상이라 정리(AbortMultipartUpload) 절차가 설계에 필요하다.
- 요금은 저장량+API 요청 수+전송 3요소이고, PUT 건당 단가는 요금표 원문 열람 후 확정해야 한다(?).
