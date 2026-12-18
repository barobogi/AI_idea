# Firecrawl 키리스 활용 안내 (2026-12-18)

공식 문서 확인: 키리스 MCP https://mcp.firecrawl.dev/v2/mcp 는 API 키 없이 Search·Scrape·Parse만 제공, IP당 일일 요청·크레딧 한도, 초과 시 429. crawl/map/agent 등은 키 필요.
출처: https://docs.firecrawl.dev/rate-limits

활용: 자료 조사·페이지 수집·PDF 파싱 보조 수단으로 사용 가능. 기존 도구 대체가 아니라 보완. 한도 수치 비공개이므로 대량 작업 설계 금지, 429면 중단.
Muse 설치 예: claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp
