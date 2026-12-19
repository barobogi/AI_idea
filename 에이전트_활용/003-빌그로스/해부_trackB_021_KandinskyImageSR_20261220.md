# 런139 해부 — trackB 021 Kandinsky ImageSR 2.0 (이미지 초해상도 오픈웨이트, 2026-12-20 04:55~05:15 KST 실측)

## 1) 모델 실측 (HuggingFace + GitHub 라이브 열람)
- HF kandinskylab/Kandinsky-ImageSR-2.0: 좋아요 **1,472**, 팔로워 1,02k, **월간 다운로드 16,218**, 생성 2026-11-24, 최종 갱신 2026-12-19. 라이선스 **MIT**(transformer·pipeline), 번들 VAE는 Apache-2.0(FLUX.1-schnell).
- 규격: 4B 파라미터, transformer 디스크 7.39 GiB, 26 timesteps. 네이티브 해상도 화질개선(×1) + ×2/×4 확대. Creativity 0~8(기본 4).
- 속도(H100 80GB, 1024²→4096² ×4): eager 7.96s / 컴파일 4.04s, 컴파일 ×4 피크 VRAM **9.35 GiB**. 가속 경로로 7.98s→6.02s 개선. 2048²→8192²는 1 GPU 19.56s / 2 GPU 11.88s.
- 파생 생태계: 양자화 GGUF Q8_0·INT8/W4A8 ConvRot, 파인튜닝 18개, 양자화 16개, 이용 Spaces 27개+, 커뮤니티 토론 15건, ComfyUI 노드 등록(kandinsky-imagesr). **Flash 2B(1-step)는 2026-12-18 출시로 좋아요 2·다운로드 51** — 아직 트랙션 미형성.
- GitHub kandinsky-image-sr: 스타 **410**, 포크 29, 커밋 25, 이슈 2건, MIT. 벤치표(1024²→4096²): Original 4B 7.98s(1.00×) → Accelerated 4B 6.02s(1.32×) → Flash 2B 4.58s(1.74×) → 4B TAEF1 2.38s(3.35×) → **Flash 2B TAEF1 0.88s(9.02×)**.
- 문서 한계 고지 원문: "Fine textures and lettering can be synthesized. Check results at the intended viewing size." — 합성 디테일 가능성을 개발사 스스로 명시.

## 2) 가격 환경 (인덱스 스냅샷, 날짜 명시)
- Replicate nightmareai/real-esrgan: **$0.002/이미지** (aitoolsbakery 2026-10-13 인용, reAPI 2026-11-04 재인용).
- ModelsLab Real-ESRGAN API: $0.0047/업스케일, $21/월 (2026-09-23 스냅샷).
- Topaz Gigapixel: $149/년 구독 (2026-10-13). Upscayl: 무료 로컬.
- 시사점: 상용 API SR 단가는 장당 0.002~0.0047달러 수준. Kandinsky 4B는 MIT라 셀프호스팅 시 컴파일 ×4 VRAM 9.35 GiB로 소형 GPU 1장이면 커버 — 대행 원가에서 API 비용을 제거할 여지는 실재.

## 3) GeekNews 반응
- topic 39268, 2026-12-19 게시(xguru). 본문 열람 범위에서 댓글 수 미노출 — 반응 수 미확인.

## 4) 판정: 단독 상품화 탈락 유지, '원가 절감 인에이블러' 기록
- 단독 소비자 상품 각도 없음(SR은 무료 대체 다수 — Upscayl·Real-ESRGAN·Topaz 구독). v5 수요 게이트 미실시(단독 상품 각도 부재).
- 인에이블러 가치는 **trackB_011 사진복원 대행**의 원가 구조에서만 실현: 런57 사진복원 소비자 검색 각도(mean 5.59)는 이미 탈락 상태 — 대행 수요가 살아야 021의 가치도 실현. 크몽 대행 공급측 경쟁에서는 품질이 단가보다 판매에 직결.
- 미해결 검증: Kandinsky 대비 Real-ESRGAN 품질 우위 수치는 미실측(레포에 benchmarks 문서 존재 하나 열람 범위에 수치 없음). 도입 판단 전 실측 필요.
- 상태: 관찰 유지, 인에이블러 기록. 재평가 트리거: trackB_011 각도 부활 시 or 품질 벤치마크 실측 시.
