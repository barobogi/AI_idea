# trackB 023 — 이미지 레이어 분리 (Ming-Image Design Layer, 스코어 4)

- 등록: 2026-12-20 11:33 KST 런146 · 출처: GeekNews 토픽 39333 (xguru, 2시간전)
- 문제 문장: 포스터·상품 상세 이미지처럼 여러 요소가 겹쳐진 완성 이미지를 받으면, 원본 레이어 파일이 없어 개별 요소를 고치려면 통째로 다시 만들어야 한다.
- 인에이블러: Ming-Image Design Layer — inclusionAI Ming-Image-0.2-Design-Layer, 60억 파라미터, 합성 이미지 1장을 투명 배경 RGBA 레이어 여러 장으로 분리해 각각 독립 편집 가능 (huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer).
- 필터: 오픈웨이트 공개 모델. 대행 워크플로 내부 도구 수준 — 상품 이미지·포스터 편집 대행(크몽 각)의 수정 요청 대응 비용을 낮추는 인에이블러.
- 스코어: 4 — 이미지 편집 대행 수요는 실재하나 우리 도메인(지도·학습·크리에이터)과의 직접 결합은 약하고, 레이어 분리 품질 미실측.
- 도메인 매핑: 사업화 각 = 대행 워크플로 내부 도구. 이북 각 없음(개인 워크플로 도구).
- 중복: 없음 (B021 Kandinsky ImageSR은 화질 복원·확대, 본 항목은 레이어 분리 — 동형 아님).

- 런148 해부(2026-12-20 14:15 KST, 해부_trackB_023_MingImageDesignLayer_20261220.md): HF 라이브 0.2-Layer 2,046다운/520좋아요·MIT·80GiB VRAM, GitHub 382스타, GN 39333 당일 댓글 0. 선존재 Qwen-Image-Layered(Apache-2.0) 109,405다운/1,188좋아요 대비 1/53 → 단독 상품화 탈락 유지, 대행 인에이블러 스코어 4 유지.
