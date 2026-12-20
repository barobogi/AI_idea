# trackB_017 — AI 에이전트 전용 브라우저 렌더링 계층 (개발자 도구, 참고형 관찰)

- 상태: 등록·관찰 (2026-12-17, 런78). 스코어 3. 승격 대상 아님, 카테고리 신호 관찰.
- 발굴: GeekNews 12/17 /new (topic 39154, 개발자 셀프 홍보). Embiody Browser 0.9 + BrowserDo MCP 공개 베타(11/15).
- 존재성(v6, 확인): 공식 블로그 embiody.com(11/15 공시, 만든이 Junlong Zhai/Embiody Studio, CoolNovo·ChromePlus 개발팀 배경) + GitHub zhaijunlong/browserdo(Apache-2.0, TypeScript, 2026-09-16 생성, 스타 5, 마지막 push 11-24) + 릴리스 v0.9.5~0.9.7(.mcpb). 조합 확인.
- 실체: Windows 10/11 전용 Chromium 156 기반 브라우저 + 오픈소스 MCP 서버. 에이전트 탭 백그라운드 풀스피드, 탭 인계(로그인·결제), 브라우저 팝업(권한·alert) 인지, 클릭 가능 요소 번호 목록 렌더로 토큰 절감. 무료·계정 불요·히스토리 미수집. Claude Desktop·Codex·Cursor·Copilot·Gemini CLI 등 조합.
- 제작사 자체 실측(공시 자료, 독립검증 미완): 배경 탭 7분 카운트다운 Chrome 약 6분 지연 vs Embiody 정밀, Playwright MCP 봇차단 4사이트 전멸 vs Embiody 통과, 토큰 Playwright MCP·DevTools MCP 대비 절반 이하(5사이트), 폼 4필드 2.5초, WebFetch 0건 vs 18건.
- 판각: 소비자 에이전트 브라우저(Comet 무료+유료 어시스턴트, Dia $10, Claude in Chrome 유료플랜, Chrome 자율브라우징)와 다른 축 — '에이전트가 쓰는 로컬 브라우저+MCP'. 그러나 무료 무수익 1인 스튜디오 제품이라 직접 웨지 없음. 크몽 소비자 각도(AI 에이전트 브라우저 설치·활용 교안·세팅 대행)가 유일 소비자 웨지 후보.
- 반대근거: 무료 경쟁(Comet)·대형 배급(Chrome) 앞에 1인 무료 제품의 수익화 경로 미확인. 안티봉쇄 헤드라인은 ToS 리스크 — 만복 법률 판정 청구 후보(런76 라이선스 회색지대 동형).
- 다음: v5 소비자 언어군 실측('AI 브라우저'·'에이전트 브라우저' 교안 각도)으로 승격 여부 판단. 카테고리 열기 자체는 런76(OCRia)·런43(Sculta)과 함께 '에이전트 인프라' 관찰 축 강화. 상세: 해부_런78_trackB017_에이전트브라우저_20261217.md
