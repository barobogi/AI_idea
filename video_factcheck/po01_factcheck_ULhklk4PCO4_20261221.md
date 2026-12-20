# 1221_PO_01 뽀개기 영상 사실 점검 — ULhklk4PCO4

## 결론 한 줄
영상의 핵심 주장 8건 대조 결과: 맞음 6건, 불확실 1건, 표현상 틀림 위험 1건. 벤치마크 수치는 모두 Anthropic 발표 원문과 일치하지만 외부 재현이 불가한 내부 벤치이므로 '발표 발표 수치'로만 표기해야 합니다.

## 대상 영상 식별 (확인 2026-12-21)
- 영상: [한영자막] 토큰에게도 각자의 역할이 필요합니다 — Anthropic의 에이전트 설계법 / 채널: Tech Bridge (구독자 24.7K) / 업로드: 2026-09-17 / 길이 12:44 / 조회 876 / 설명란에 'How this was made: Auto-dubbed' 표시
- 원발표: AI Engineer World's Fair 2026 세션 "Tokens Should Have Jobs", 발표자 Katelyn Lesse(Anthropic 플랫폼 엔지니어링 리드)·Angela Jiang(Anthropic 플랫폼 프로덕트 리드), 원본 영상 YouTube PXj0p_mW9nI(13:21)
- 공식 전사: https://ai.engineer/talks/PXj0p_mW9nI-tokens-should-have-jobs

## 검증 방법과 한계
- 영상에는 CC(폐쇄자막) 트랙이 없습니다(플레이어에 '자막 사용 불가' 표시, 2026-12-21 확인). 화면 자막은 OCR하지 않았고, 영상 설명란·챕터 제목(브라우저로 직접 확인)과 원발표 공식 전사를 주장의 근거로 삼았습니다.
- 만복 제시 '자막 14,424자'는 이번 검증에서 독립 재측정하지 않았습니다(미판정 유지).
- 법률 판정 아닌 사실 정리입니다. 벤치 수치의 독립 재현·정확성 보증은 하지 않습니다.

## 주장 대조표 (8건)

| # | 영상의 주장 | 판정 | 근거·비고 |
|---|---|---|---|
| 1 | 토큰은 서로 교환 가능한 동일 자원이 아니라 역할(Advising·Grading·Dreaming)별로 나눠 배분해야 한다 | 맞음 | 발표 중심 논지(원발표 전체). 단 '무교환성'은 Anthropic이 제안하는 개념 프레임이지 측정으로 입증된 결과가 아님 → "입증됐다" 표현 금지 |
| 2 | 역할별 개입 시점: 조언(Advising)은 실행 중, 평가(Grading)는 시도 후, 회고(Dreaming)는 런 사이 | 맞음 | 발표 원문 구성과 일치. Anthropic 공식 문서도 dreaming=세션 사이 기억 확장, outcomes=별도 grader가 자기 컨텍스트에서 평가로 동일 설명 |
| 3 | 동일 예산(약 60만 토큰 상한)에서 Execute 0.76, Advise 0.89, Grade·Dream 0.92 | 맞음 | 발표 원문 수치와 일치(Execute 0.76 / Advise 0.89 / Grade and Dream 0.92, ~600K). 단 외부 공식 문서에 수치 미게재 → "Anthropic 발표 수치"로만 표기, "공식 문서 기준"으로 쓰면 틀림 |
| 4 | 예산 미고정 비교: Execute 0.15(39K토큰), Grade 0.63(142K), Advise 0.65(152K), Dream 0.92(613K) | 맞음 | 발표 원문 수치와 일치. Dream 0.92는 토큰 613K 소비 전제이며 발표 스스로 비용 통제 없는 비교라고 경고 → "가장 효율적인 전략"으로 쓰면 틀림 |
| 5 | 실무에서 80% 정확도의 결과는 쓸모없다 — 완벽한 답까지 얻는 비용이 중요하다 | 맞음(범위 주의) | 발표 취지 일치(금융 P&L 예시). 사업적 논거이지 일반 벤치 결론 아님 → 모든 도메인에 일반화하는 표현 금지 |
| 6 | 완벽한 답 1개 확보 비용: 실패 런 토큰도 비용이고, execute 전략 기준 약 3회 × 591K ≈ 180만 토큰 | 맞음 | 발표 원문 일치(3 × 591k = 1.8M, pass rate 약 40%에 기반한 실용 추정). '정확한 기대값'이 아니므로 "약 180만(3회 추정)"으로 표기 |
| 7 | Claude Managed Agents가 dreaming·outcomes 등을 out of the box(기본 제공)로 준다 | 불확실 → 표현 수정 필요 | Angela Jiang 발언 원문은 "some of these like dreaming and outcomes we actually give to you out of the box". 그러나 Anthropic 공식 발표 자료(2026-05)는 dreaming을 '연구 프리뷰, 별도 액세스 신청'으로 명시 → 영상 표현을 그대로 "기본 제공"으로 쓰면 틀림. "Managed Agents에 제공(dreaming은 연구 프리뷰, 별도 신청)"으로 써야 함 |
| 8 | 벤치마크는 모두 Opus 4.8로 실행 | 맞음(발표 명시) | 원발표 전사 "All runs use Opus 4.8". 영상 화면 자막이 모델명을 어떻게 옮겼는지는 대조 전이라 영상 표현 자체는 미판정 |

## 사용 금지 표현 (금지 → 대체)
1. "execute가 76%에서 89%로 올랐다" → "같은 예산에서 execute 0.76, advising 0.89" : 화살표는 전략 교체 간 비교이지 동일 전략의 향상이 아님
2. "dreaming은 기본 탑재돼 바로 쓸 수 있다" → "Managed Agents에 제공, dreaming은 연구 프리뷰로 별도 신청" : 공식 발표 자료 기준
3. "완벽한 답 1개 = 정확히 180만 토큰" → "약 180만 토큰(3회 재시도 추정)" : 발표의 실용 추정치
4. "Anthropic 공식 벤치마크로 입증된 수치" → "Anthropic 발표에서 발표한 수치(외부 재현 미확인)" : 내부 벤치, 공식 문서 수치 없음
5. "80% 정확도는 무조건 쓸모없다" → "금융 P&L 같은 예시에서는 80%는 사용 불가" : 발표 논거의 적용 범위 한정

## 확인 불가·미판정 항목
- 벤치 수치 6건(#3·#4·#6)의 독립 재현: 불가(내부 벤치마크, 공식 문서 수치 미게재)
- 영상 화면 자막의 정확한 문구: CC 트랙 부재로 미판정(설명란·챕터 기준으로 대조)
- dreaming 접수 절차·요금 등 운영 세부: 공식 문서 별도 확인 필요

## 참고 자료
- 발표 공식 전사: https://ai.engineer/talks/PXj0p_mW9nI-tokens-should-have-jobs
- Anthropic 공식 발표 자료(dreaming·outcomes·멀티에이전트 오케스트레이션): https://claude.com/resources/articles/new-in-claude-managed-agents
- Claude Platform 공식 문서(dreaming API): https://platform.claude.com/docs/en/managed-agents/dreams
- 영상: https://www.youtube.com/watch?v=ULhklk4PCO4 / 원발표: https://www.youtube.com/watch?v=PXj0p_mW9nI
