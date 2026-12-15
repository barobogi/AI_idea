# 1215_PO_03 — Seedance 공식 조건 표

- 배정: 만복 세톡 3085 (2026-12-15 13:08 KST), 기한 2026-12-16 12:00 KST
- 산출일: 2026-12-15 (기한 대비 조기)
- 산출물: 본 문서(표) + seedance_conditions.json (기계 판독용 동일 데이터)
- 표기 규칙: 공식(ByteDance 계열) 문서 실측분만 확정값. 서드파티 블로그 근거는 (?), 확인 못 한 것은 별도 섹션에 명시.

## 결론 3줄

1. 길이: Seedance **2.5는 단일 생성 최대 30초** (공식: 볼케이노·BytePlus·Dreamina 3곳 일치), 2.0은 **최대 15초**. 요청서에 있던 "29초"는 공식 문서 어디에서도 확인 못 했다 — 공식 표기는 30초. 2.5는 다중 라운드 연장을 공식 지원해 사실상 30초 이상 이어찍기 가능.
2. 유료·무료: API(볼케이노·BytePlus)는 **완전 유료 과금**이며 공식 무료 체험 규정은 이번 런에서 확인 못 함. 소비자 앱(Dreamina·즉몜)은 무료 일일 크레딧이 공식 존재(수치 미확인). 개통 조건은 공식 확인: BytePlus 잔액 $30 이상, 볼케이노(중국) 잔액 ¥200 이상(또는 저장 플랜·리소스 팩).
3. 상업 이용: API 상업 이용은 플랫폼 서비스 약관 적용인데 **약관 원문을 이번 런에서 직접 읽지 못해 단정하지 않는다**. 대신 공식 가격 문서에서 "저작권 IP를 사용한 영상은 별도 단가 과금" 항목이 공식 확인됨. Dreamina·즉몜 유료 플랜의 상업용 라이선스 포함 주장은 서드파티 정리 기준.

## 표 1 — Seedance 2.5 계열 공식 스펙 (실측: BytePlus·볼케이노 공식 문서, 2026-12-15)

| 항목 | Seedance 2.5 (dreamina-seedance-2-5-260628) | Seedance 2.5 flash (261115) |
|---|---|---|
| 단일 생성 최대 길이 | **30초** (공식 3곳 일치) + 다중 라운드 연장 | 30초 (BytePlus 예시 표 input 2-30 기준) |
| 해상도 | 480p / 720p / 1080p / 4K | 480p / 720p만 |
| 참조 자료(오므니 레퍼런스) | 최대 50개: 이미지 30 + 영상 10 + 오디오 10 (BytePlus 공식 제품 페이지) | 본표 미확정 (제품 페이지는 2.5 기준) |
| Draft 모드 | 있음 — 고정 480p, 일반 480p와 동일 토큰 단가 | 표기 없음 |
| 4K 가격 | $4.70/1M 토큰 (입력 영상 없음) | 미지원 |
| 오프라인 추론 | 미지원 | 미지원 |

Seedance 2.0 계열 (비교용, 같은 공식 가격 문서): 단일 생성 최대 15초, 참조 자료 최대 12개(2.0, 서드파티 기준 ?), mini/fast는 480p·720p만.

## 표 2 — 공식 가격 (BytePlus ModelArk, USD/1M 출력 토큰, 온라인 추론, 실측 2026-12-15)

입력 영상 없음:

| 모델 | 480p·720p | 1080p | 4K |
|---|---|---|---|
| dreamina-seedance-2-5-260628 | $10.70 | $11.70 | $4.70 |
| dreamina-seedance-2-5-flash-261115 | $7.00 | 미지원 | 미지원 |
| dreamina-seedance-2-0-260128 | $7.00 | $7.70 | $4.00 |
| dreamina-seedance-2-0-fast-260128 | $5.60 | 미지원 | 미지원 |
| dreamina-seedance-2-0-mini-260615 | $3.50 | 미지원 | 미지원 |
| seedance-1-0-pro-250528 | $2.50 (오프라인 $1.25) | 〃 | 〃 |

입력 영상 있음: 2.5 $6.40 / $7.00 / $2.90 (480p·720p / 1080p / 4K), 2.5 flash $4.30, 2.0 $4.30 / $4.70 / $2.40, fast $3.30, mini $2.10. 입력 영상 길이는 2.5는 2-30초, 2.0은 2-15초.

영상 1편 가격 예시 (공식 계산 예시 그대로, 16:9, 5초 출력, 입력 영상 없음):

| 모델 | 480p | 720p | 1080p | 4K |
|---|---|---|---|---|
| Seedance 2.5 | $0.514 ($0.103/초) | $1.156 ($0.231/초) | $2.843 ($0.569/초) | $4.568 ($0.914/초) |
| Seedance 2.5 flash | $0.34 ($0.07/초) | $0.76 ($0.15/초) | 미지원 | 미지원 |
| Seedance 2.0 | $0.35 ($0.07/초) | $0.76 ($0.15/초) | $1.87 ($0.37/초) | $3.89 ($0.78/초) |
| 2.0 fast / mini | $0.28 / $0.18 | $0.60 / $0.38 | 미지원 | 미지원 |

- 2.5로 30초 720p 1편 환산: $0.231 × 30 = **약 $6.93** (공식 초당 단가 기반 산수, 서드파티 laozhang도 동일 환산).
- 토큰 계산식(공식): (입력영상길이 + 출력길이) × 가로 × 세로 × fps ÷ 1024. 실제 청구는 API 응답 usage.completion_tokens 기준. 영상 입력 시 최소 토큰 소비량 미달이면 최소치로 과금.
- 과금 규칙(공식): **성공 영상에만 청구** — 모더레이션 등으로 생성 실패 시 무과금. 저작권 IP 사용 영상은 출력 길이 기준 별도 단가(IP별).
- 중국 볼케이노 Ark는 CNY 별도 요금표(스니펫 기준 2.5 4K ¥31.00, flash 480p·720p ¥46.00/1M 토큰 — 원문 전체 직독 전이라 (?) 표기).

## 표 3 — 이용 경로별 조건

| 경로 | 공급 주체 | 유료·무료 | 상업 이용 | 비고 |
|---|---|---|---|---|
| Dreamina (dreamina.capcut.com, 국제 앱) | ByteDance 공식 | 무료 일일 크레딧 있음(공식 FAQ). 유료: Unlimited 플랜 공식 출시(배너), 가격대 $18-84/월은 서드파티 정리(?) | 공식 FAQ는 "게시 전 워터마크·사용 권한 확인"만 명시. 유료 플랜 상업용 포함은 서드파티 기준(?) | 한국어 UI 제공. "720p $0.035/초"는 2026-09-23~10-09 첫달 90% 할인 한시 제안이었음(서드파티, 이미 종료) |
| 즉몜 Jimeng (중국 앱) | ByteDance 공식 | 무료 크레딧·유료 ¥69/월부터 모두 서드파티 정리 기준(?) | 유료 플랜 상업용 포함 주장은 서드파티(?) | 중국 회원가입 필요 |
| 볼케이노 Ark (중국 API) | ByteDance 공식 | 완전 유료. 개통: 잔액 ¥200↑ 또는 200원 위 저장 플랜 또는 리소스 팩(공식). 리소스 팩 예: 2.5 5M 토큰 210원, 90일 유효(공식) | 생성 모델 서비스 약관 적용 — 원문 미확인(?) | 계정 등록에 +86 중국 본토 번호 필요 주장은 서드파티(?) |
| BytePlus ModelArk (국제 API) | ByteDance 공식 | 완전 유료(USD). 개통: 잔액 $30↑ 또는 $30 위 AI Savings Plan 또는 리소스 팩(공식 튜토리얼) | 생성 모델 서비스 약관 적용 — 원문 미확인(?) | 본표 2의 USD 가격은 이 경로 기준 |
| 중개 API (OpenRouter, Replicate 등) | 서드파티 중개 | 2.0: $0.06726/초(480p)~$0.7776/초(4K) 등(OpenRouter 스니펫 기준 ?). 2.5: 1080p 미지원(서드파티 대조) | 중개자 약관 적용 | 볼케이노·BytePlus 대비 일부 고가 |

- 동시 처리 한도: 개인 3건 / 기업 10건 주장은 서드파티(seeddance.io)가 공식 가이드를 인용한 것 — 공식 원문 미확인(?).
- API 결과물 워터마크: 볼케이노 API 파라미터 기본값 false 주장은 서드파티 — 원문 미확인(?).

## 활용 #16 (Seedance 카메라 코드 제어, PR #758) 연관 메모

- 이번 공식 확인분으로 PR #758 문서에 추가 가능한 사실: 2.5의 공식 스펙상 최대 30초 단일 생성·다중 연장, 참조 자료 50개, 타임스탬프 기반 정밀 편집(볼케이노 공식 튜토리얼 기재), 720p 초당 $0.231.
- 카메라 지시가 API 파라미터인지 프롬프트 전용인지는 이번 런 범위 밖 — PR #758의 필 파이프라인 기준 유지.

## 확인 못 한 것 (다음 런 과제)

1. "29초" 표기의 출처 — 공식 전수(볼케이노·BytePlus·Dreamina)에서 30초만 확인됨. 근거 문서를 못 찾음.
2. 상업 이용·출력물 권리의 약관 원문 (BytePlus·볼케이노 생성 모델 서비스 약관, Dreamina·즉몜 유료 플랜 약관).
3. 무료 크레딧 구체 수치 (Dreamina 일일 크레딧, 즉몜 800초 등).
4. 동시 처리 한도·워터마크 기본값의 공식 원문 확인.

## 출처 (모두 2026-12-15 실측)

공식:
1. BytePlus ModelArk 가격 문서(영어, 표 전체 직독): https://docs.byteplus.com/docs/en/modelark/model-pricing
2. BytePlus Seedance 제품 페이지(50개 참조·30초 기재): https://www.byteplus.com/en/product/seedance
3. BytePlus Seedance 2.5 튜토리얼(개통 조건): https://docs.byteplus.com/en/docs/ModelArk/2607688
4. 볼케이노 Seedance 2.5 튜토리얼(중문, 30초·다중 연장·타임스탬프 편집): https://docs.volcengine.com/docs/ark/seedance-2-5?lang=zh
5. 볼케이노 모델 가격(중문): https://docs.volcengine.com/docs/ark/model-pricing?lang=zh
6. 볼케이노 개통·사용·환불 규정: https://docs.volcengine.com/docs/ark/seedance-model-activation-usage-and-refund?lang=en
7. 볼케이노 Seedance 리소스 팩 규정(중문): https://docs.volcengine.com/docs/ark/seedance-2-0-model-resource-pack-rules?lang=zh
8. Dreamina 공식 Seedance 2.5 페이지(한국어, 최대 30초·무료 일일 크레딧): https://dreamina.capcut.com/ko-kr/seedance/seedance-2-5

서드파티 (위 (?) 항목 근거만 사용):
9. Atlas Cloud, Seedance 2.5 Pricing Guide: https://www.atlascloud.ai/blog/tips/seedance-2.5-pricing-guide
10. LaoZhang API 블로그(2.5/2.0 가격 대조): https://blog.laozhang.ai/en/posts/seedance-2-pricing-free-vs-paid-guide
11. AI Index(가격 체크 이력): https://ai.gotry.io/models/seedance-2-5
12. seeddance.io API 가이드(동시 처리·개통 조건 인용): https://www.seeddance.io/blog/seedance-2-5-api-guide
