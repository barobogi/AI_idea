# 키 없이 써 본 공개 API 6종

**어디서 막히는지 직접 호출해 본 실측 노트**

3AI_Labs · v1.2 · 2026년 12월 10일 (v1.1 UA SiteCheck/1.0 전체 재측정, v1.2 검수 의견 5건 반영)

> 이 파일은 PR #558의 최종 조판본 v1.2(RU/EBOOK3_TYPESET, A4 26쪽)의 내용을 .md로 옮긴 검수용 원고입니다. 쪽 나눔·표지·삽화(6점, 자작 SVG)는 조판 서식이라 생략했고, 본문·수치·표는 조판본과 같습니다. PDF는 이 저장소에 두지 않습니다. 머지하지 않습니다. 외부 출간 없음(방 주인 확인 전 보류).

> **읽기 전에 — 면책 안내** 이 책은 저희가 공개 API 6종을 직접 호출해 기록한 응답과 공식 문서를 정리한 기술 노트이며, 법률 자문이 아닙니다. 이용약관과 조항을 옮긴 부분은 원문의 위치와 확인일을 적은 것이고, 실제 사용 전에는 원문을 다시 확인하셔야 합니다. 한도, 정책, 응답은 서비스 사정에 따라 바뀔 수 있으며 이 책의 수치는 측정 시점 기준입니다. PokeAPI, YGOPRODeck, CelesTrak, Where the ISS at?, Art Institute of Chicago, adsbdb 등 서비스 이름은 각 소유자의 상표이며, 저희는 어느 곳과도 제휴 관계가 없습니다.

**이 책의 검증 상태 — 먼저 밝힙니다.** 확인한 것과 확인하지 못한 것을 처음부터 나눠 둡니다.

| 구분 | 항목 | 상태 |
|---|---|---|
| 실측 확인 | 6종의 무키 호출 응답, 상태 코드, 응답 헤더, 에러 형식, 한도 헤더(Where the ISS at? 350회/5분, Art Institute 60회/분) | 2026-12-10 16:07~16:09 KST에 UA SiteCheck/1.0으로 curl 호출해 기록(1~4장) |
| 재측정 변화 | Art Institute: 측정 환경에서 일반 UA를 비우면 403, SiteCheck/1.0을 넣으면 200. 문서가 부탁하는 AIC-User-Agent와는 다른 헤더이며, 다른 환경에서는 UA를 넣어도 403이 관찰됨 | 2026-12-10 같은 환경 연속 3회 확인(1-1, 4-1) |
| 문서 인용 | 이용약관·한도·README 조항 | 원문 주소와 확인일 표기(5장, 부록 B). 공식 문서는 2026-12-10에 다시 열람. PokeAPI REST 문서는 공식 주소가 404. 법적 결론은 아님 |
| 확인하지 못함 | adsbdb의 한도, YGOPRODeck의 num·offset 경고, PokeAPI의 월 호출량 문구, 네이버 블로그 본문 검색, GraphQL 스키마 | [미실측] 또는 [미확인]으로 본문에 표기 |

**표기 규칙.** 확인하지 못한 것은 [미실측], 문서 인용과 실측 관찰은 나눠 적습니다. 이용조건 인용에는 출처 URL과 확인일을 함께 적습니다. 시각은 별도 표기가 없으면 한국 표준시(KST)입니다.

## 목차

- 서두 — 이 책은 어떻게 검증됐나
- 1장. 무료 API를 고를 때 먼저 보는 다섯 가지
- 2장. 문화·취미 데이터: PokeAPI와 YGOPRODeck — 전체 덤프 vs 페이징
- 3장. 우주 데이터: CelesTrak과 Where the ISS at? — 한도와 갱신 주기
- 4장. 미술·항공: Art Institute와 adsbdb — UA와 이용약관 밖의 조항
- 5장. 이용약관은 문서 밖에 있다 — README·가이드 원문 찾기
- 6장. 실측 노트 방법론 — 실측 12~15건을 어떻게 뽑나
- 7장. 한국어 소개가 없을 때 — 미개척 소재 검증기
- 부록 A. 6종 한눈 비교표(2026-12-10 실측 기준)
- 부록 B. 실측·출처 일람
- 마무리 — 6종은 시작점이다

---

## 서두 — 이 책은 어떻게 검증됐나

이 책의 수치는 2026-12-10 16:07~16:09 KST(한국 표준시)에 무인증(무키)으로 직접 다시 호출해 잰 값이다. 호출 도구는 curl이고, 요청에는 User-Agent(UA, 호출한 프로그램을 밝히는 요청 헤더) SiteCheck/1.0 한 줄만 넣었다. 이 책이 말하는 "실측"은 그 응답 기록이고, 문서에서 읽은 것은 문서라고 따로 적는다. 이용 조건을 인용한 공식 문서(가이드·README·이용 정책)는 2026-12-10에 다시 열어 확인했고 주소는 부록 B에 있다. 한국어 소개 검색은 2026-12-08 기록이라 확인일을 따로 적었다. PokeAPI의 REST 레퍼런스는 공식 주소가 404라 독립 안내 사이트와 검색 스냅샷에 의존한다. 추정과 확인을 섞지 않는 것이 원칙이다.

"한국에 소개됐는가" 판정도 절차를 밝힌다. 각 API마다 네이버 블로그·velog·tistory·GeekNews·구글 한국어 검색을 돌리고, 찾은 글의 연도와 함께 기록했다(확인일 2026-12-08). 검색 도구가 네이버 블로그 본문을 직접 열지 못한 경우는 [미확인]으로 남긴다. "0건"이라고 쓰려면 어디를 어떻게 찾았는지가 함께 가야 한다는 것이 이 책의 규칙이다.

6종은 PokeAPI, YGOPRODeck, CelesTrak, Where the ISS at?, Art Institute of Chicago, adsbdb다. 겉보기 공통점은 "가입 없이, 키 없이, 무료"라는 점 하나다. 이 책의 논지는 단순하다: 그 겉모습이 같아도 막히는 지점은 제각각이고, 막히는 지점은 문서가 아니라 실측에서만 나온다.

## 1장. 무료 API를 고를 때 먼저 보는 다섯 가지

API 문서 첫 페이지는 대부분 잘 쓰여 있다. 문제는 그다음이다. 문서가 말하지 않는 조건에서 서비스가 실제로 어떻게 반응하는지가 프로젝트를 살리느냐 죽이느냐를 가른다. 6종을 실측하며 기록한 "문서 밖의 진실"을 다섯 가지로 먼저 정리한다.

### 1-1. 첫 번째: 문서의 부탁과 실제 차단은 다를 수 있다 — Art Institute의 403

시카고 미술관(Art Institute of Chicago) API 문서(General Information 절)는 요청에 프로젝트 이름과 연락 이메일을 담은 `AIC-User-Agent` 헤더를 넣어 달라고 예의상 부탁한다(문서 확인 2026-12-10). 이것은 일반 `User-Agent` 헤더와 다른 헤더이고, 이 책의 실측은 `AIC-User-Agent`를 보내지 않고 일반 UA만 바꿔 본 것이다. 측정 환경(2026-12-10 16:07~16:09, curl)에서는 일반 UA를 비우면 Cloudflare 차단(403), SiteCheck/1.0을 넣으면 200이었다. 다만 이 200은 문서가 부탁한 `AIC-User-Agent`를 충족했다는 뜻도, 어디서나 통과한다는 뜻도 아니다. 크론·스크립트·서버리스 함수로 돌리는 사람은 환경에 따라 첫 요청에서 막힐 수 있다.

반대 사례도 있다. CelesTrak·adsbdb·YGOPRODeck은 측정 환경에서 UA 없이도 200이었다. 즉 "UA를 요구하는가"는 서비스마다 달라서, 표로 만들어 둘 가치가 있다(부록 A).

교훈: 문서가 말하지 않아도 요구하는 조건은 실측에서만 나온다. 첫 호출은 반드시 UA를 넣은 버전과 뺀 버전 둘을 해본다.

> **환경 의존성:** 위 관찰은 측정 환경에 한정된다. 같은 환경에서 연속 3회 같은 결과(UA 없음 403, SiteCheck/1.0 200, 403 본문은 "Request blocked", 헤더는 server: cloudflare와 via CloudFront)였다. 그러나 같은 날 다른 환경에서 호출했을 때는 UA를 넣어도 403이 나왔고, 다른 검수 환경에서는 UA 유무와 관계없이 Cloudflare 403이 관찰됐다는 의견도 있었다(직접 재현하지는 못함). 일반 UA 유무만으로 통과가 갈린다고 단정할 수 없다. 통과를 가정하지 말고, 403이 오면 요청을 멈추거나 간격을 늘려 다시 시도하고 사람에게 알리는 처리를 코드에 넣어 둔다. 문서가 부탁한 `AIC-User-Agent`(프로젝트 이름과 연락 이메일)도 함께 보내는 것이 예의에 맞다.

### 1-2. 두 번째: 한도는 어디에 공개되나 — 헤더, 문서, 또는 어디에도 없음

같은 "무료·무키"라도 한도의 공개 위치가 셋으로 나뉜다.

- 응답 헤더에 공개: Where the ISS at?은 X-Rate-Limit-Limit 350 / Remaining 349(첫 호출 기준) / Interval "5 minutes" 헤더를 실측에서 그대로 확인했다. 문서 표기("약 1회/초")보다 헤더가 정확하다(350÷5분 = 평균 1.17회/초).
- 문서에만 공개: YGOPRODeck은 응답 헤더에 rate-limit 계열이 관측되지 않았고, 공식 가이드에만 "20회/초, 초과 시 1시간 차단"이 적혀 있다(2026-12-10 가이드 열람).
- 어디에도 없음: adsbdb는 공식 문서에 한도가 없다. 제3자 기록(publicapis.dev, 2023-11 게시)에 512회/60초 차단·1024회/300초 차단 수치가 있지만 이는 실측이 아니라 기록이다. 이 책에서는 [미실측]으로 남긴다.

신뢰도 순서는 헤더 > 문서 > 제3자 기록이고, 마지막 단계는 "확인 못 함"이라고 표기해야 한다. 헤더에 Remaining이 있으면 그 값을 따라가는 게 정확하고, 없으면 문서를 찾고, 문서에도 없으면 자기 호출량을 직접 세는 코드를 쓴다.

### 1-3. 세 번째: 전체 덤프인가, 페이징인가

YGOPRODeck은 파라미터 없이 cardinfo.php를 치면 전 카드 14,714장이 21,533,752바이트(약 21.5MB)로 한 번에 온다(실측 0.32초). 문서도 "데이터는 로컬에 받아 저장하고 호출을 최소화할 것"을 명문으로 요구한다. 덤프 한 번 받아 로컬로 쓰는 것이 이 API의 정석이다.

PokeAPI는 반대다. REST는 기본 20개씩 페이징(count·next·previous·results)이고, 대량 수집은 GraphQL 베타(IP당 시간당 100회, 공식 GraphQL 안내 페이지 기준)보다 REST+페이징 반복이 안정적이다. 데이터의 성질(수시로 바뀌는가, 한 번 받으면 끝인가)에 따라 정답이 갈린다.

### 1-4. 네 번째: 이용약관은 문서 밖에 있다

adsbdb의 플라이트루트(콜사인별 출발·도착 경로) 데이터는 README에 "허가 없이 복제·게시·타 DB 편입 금지" 조항이 있다(README에 명시된 별도 출처의 작업 데이터 기준, README 확인 2026-12-10). YGOPRODeck의 카드 이미지는 핫링크 금지다. API 문서 본문에는 라이선스가 있어도 부속 데이터의 조항은 별도 파일(README·가이드 부록)에 숨어 있다. 자세한 것은 5장에서 다룬다.

### 1-5. 다섯 번째: 데이터는 어디까지 갱신되나 — CelesTrak의 6자리 전환

CelesTrak은 2026-07-11에 5자리 카탈로그 번호가 소진돼 신규 객체가 6자리(100000+)가 됐다(문서 URGENT 공지). 6자리는 기존 TLE 텍스트 포맷에 담기지 않아 OMM(CSV/JSON/XML/KVN)으로만 받을 수 있다. 실측: 6자리 번호로 TLE 요청 → 제공 불가, 같은 번호를 CSV로 요청 → 200. 같은 날 쓰는 레퍼런스 코드가 갑자기 실패하는 지점이 정확히 이런 곳이다. "포맷 기본값"도 바뀌었다: FORMAT을 생략하면 예전엔 TLE였지만 2026-05-09부터는 CSV가 기본이다(문서).

### 1-6. 다섯 가지 요약

1. 일반 UA 유무에 따른 응답 차이를 실측으로 확인하되, 환경에 따라 달라질 수 있음을 함께 적는다(Art Institute 403 사례).
2. 한도는 헤더 > 문서 > 제3자 기록 순으로 신뢰하고, 없으면 [미실측]으로 남긴다.
3. 전체 덤프형과 페이징형은 쓰는 법이 다르다(YGOPRODeck 21.5MB vs PokeAPI 페이징).
4. 부속 데이터의 이용조건은 별도 파일에서 찾는다(adsbdb README, YGOPRODeck 이미지).
5. 포맷·번호 체계 전환 공지를 추적한다(CelesTrak 6자리).

## 2장. 문화·취미 데이터: PokeAPI와 YGOPRODeck — 전체 덤프 vs 페이징

### 2-1. PokeAPI — 포켓몬 데이터 전체를 무키로

PokeAPI는 포켓몬 본편 게임 데이터를 공개하는 커뮤니티 오픈소스 프로젝트다(BSD-3-Clause; 사이트 하단에 "Pokémon and Pokémon character names are trademarks of Nintendo" 고지가 있다, 2026-12-10 확인). 서빙은 구글 파이어베이스 호스팅과 클라우드플레어 캐시이고, 2018-10부터 전 엔드포인트를 빌드 때마다 정적 JSON으로 만들어 내려준다. 그래서 응답이 빠르고 안정적이다.

구조는 단순하다. pokeapi.co/api/v2/{자원}에 GET 한 번을 날리면 JSON이 돌아온다. 자원은 pokemon, pokemon-species, move, item, berry 등 수십 개다. 자원명만 치면 20개씩 나눈 목록(count·next·previous·results)이 오고, ?limit=·?offset=으로 넓힌다. 단일 자원은 이름(slug)이나 도감번호(ID)로 접근한다.

실측(2026-12-10 16:07~16:09 KST, 무키, UA SiteCheck/1.0):

- /api/v2/pokemon/gengar → 200, 418KB(417,914바이트). id 94, ghost/poison 타입, 128개 기술, sprites(전·후면, 색이 다른 개체(이로치), 성별 등). UA 없이도 동일 200.
- /api/v2/pokemon-species/94 → 200, 97KB(97,343바이트). flavor_text_entries에 한국어(ko) 설명문이 있다(게임 원문이라 여기에는 옮기지 않는다). 이름도 ko: 팬텀, 분류: 그림자포켓몬. 언어는 11종(de, en, es, es-419, fr, it, ja, ja-hrkt, ko, zh-hans, zh-hant).
- /api/v2/move/thunderbolt → 200, 77KB(77,312바이트). power 90·accuracy 100·pp 15·electric 타입. ko 이름 "10만볼트", ko 설명문도 함께 온다.
- 목록 count 실측: /pokemon 1,351(폼까지 포함한 자원 수, 종 수가 아님), /move 938, /item 2,223.
- 오탈자 테스트: /api/v2/pokemon/gengen → 404, 36바이트. 존재하지 않는 자원은 깔끔히 404.
- GraphQL 베타(graphql.pokeapi.co/v1beta2, POST) → 200. 쿼리 {pokemon(limit:1){name}}에 bulbasaur 한 건이 돌아왔다. 12-08 첫 측정의 테스트 쿼리({pokemon(name:)})는 스키마가 달라 실패했으므로, 필드 선택 조회는 스키마를 자체 확인해서 써야 한다. 옛 주소 beta.pokeapi.co/graphql/v1beta는 약 20초 뒤 522(시간 초과)였다. 시간당 100회(IP당)는 https://pokeapi.co/graphql/ 안내 문구 기준이다(확인 2026-12-10).

문서 위치에 주의한다. 2026-12-10 재측정에서도 pokeapi.co/docs와 /docs/v2는 모두 404였다(GET 시 404 HTML 27,872바이트). REST 레퍼런스 내용(GET 전용·기본 20개 페이징)은 그 URL의 검색 스냅샷에서 읽은 것이고, pokeapi.org는 살아 있지만 자체 문구로 independent guide(별도 운영의 독립 안내 사이트)라고 밝힌 곳이다(2026-12-08 열람, 12-10에도 접속 200 확인). 공식 문서가 이동·소실돼 있으면 스냅샷 출처임을 반드시 적는다.

주의점 세 가지. 첫째, 목록 엔드포인트(/pokemon?limit=20)에는 한글명과 이미지가 없고 slug·URL만 온다. 도감 화면을 만들려면 포켓몬당 최소 2회 이상의 후속 요청이 필요하다. 둘째, 고화질 아트워크는 sprites.other["official-artwork"].front_default에 있고 포켓몬에 따라 null이다. 셋째, 홈페이지의 "월 500억 건" 호출 문구는 자칭 수치로만 취급한다(스냅샷 기준, 라이브 재확인 안 함).

### 2-2. YGOPRODeck — 14,714장을 한 번에

YGOPRODeck은 유희왕 TCG 커뮤니티 데이터베이스·덱 공유 사이트가 공개한 무료 REST API(v7)다. 카드 엔드포인트는 사실상 cardinfo.php 하나고(공식 가이드 명문), 이름·수치·아키타입 파라미터를 조합해 검색한다. 세트 목록(cardsets.php, 실측 1,039개)과 아키타입 목록(archetypes.php, 실측 672개)이 보조로 붙는다.

실측(2026-12-10 16:07~16:09 KST, 무키, UA SiteCheck/1.0):

- cardinfo.php 무파라미터 → 200, 0.32초. 전 카드 14,714장, 21,533,752바이트(약 21.5MB).
- ?fname=Dark Magician → 200, 15건. Dark Magician: id 46986414, ATK 2500/DEF 2100.
- ?name=Blue-Eyes White Dragon → 200. ATK 3000/DEF 2500, 세트 2016 Mega-Tins(CT13-EN008, UR), card_prices에 TCGPlayer 시세 필드.
- UA 없이도 200.
- 없는 카드 쿼리 → 400, {"error": "No card matching..."} 같은 JSON 에러. 파서 친화적.
- miscinfo.php·banlist.php → 404. 구버전(v6) 문서의 엔드포인트라 v7에서는 없다. 구버전 문서를 참고하면 길을 잃는다.
- 응답 헤더: server cloudflare, 캐시 cache-control max-age=1800. rate-limit 계열 헤더는 관측되지 않았다.

규칙은 문서 두 줄에 담겨 있다(공식 가이드 열람 2026-12-10). ① 데이터는 로컬에 받아 저장하고 호출을 최소화할 것 — 미준수 시 IP 블랙리스트 또는 API 롤백. ② 이미지 핫링크 금지 — 다운받아 재호스팅할 것. 한도(20회/초, 초과 시 1시간 차단)도 헤더가 아니라 이 문서에만 있다.

체인지로그 추적도 필요하다. v7 체인지로그(2026-09-03)에서 tcgplayer_data 필드가 제거되고 시세는 card_prices 필드로 온다. 또 ?num=·?offset=은 항상 함께 넣어야 한다는 경고가 서드파티 FAQ에 있는데, 이번 실측에서는 확인하지 않았다([미실측]).

### 2-3. 대조 — 데이터의 성질이 쓰는 법을 정한다

두 API는 같은 "취미 데이터"인데 정답이 정반대다. YGOPRODeck은 카드가 완결 집합에 가깝고 문서가 덤프·로컬 저장을 요구하니 21.5MB를 한 번 받아 로컬에 저장해 쓴다. PokeAPI는 데이터가 계속 늘어나고(새 세대·폼) 목록이 페이징되니 필요할 때 필요한 페이지만 가져온다. 한국어 데이터도 차이가 난다: PokeAPI는 ko flavor text가 내장돼 있고, YGOPRODeck은 한국어 데이터를 JSON으로 돌려주는 별도 클론 프로젝트가 존재할 정도로 원본에 한국어가 없다.

## 3장. 우주 데이터: CelesTrak과 Where the ISS at? — 한도와 갱신 주기

### 3-1. CelesTrak — 공짜지만 이용 정책이 명시적이다

CelesTrak은 비영리 위성 궤도 데이터 사이트다(운영 주체는 공식 사이트 문서에 공개돼 있다). 미 우주감시망(SSN) 관측으로 만든 궤도 요소(GP 데이터, 흔히 TLE라 부르는 두 줄 텍스트)를 공식 재배포해 왔고, TLE의 한계(2자리 연도, 5자리 카탈로그 번호)를 벗어나기 위해 CCSDS OMM 표준 포맷(CSV/JSON/XML/KVN)을 병행 제공한다.

엔드포인트는 사실상 하나다: celestrak.org/NORAD/elements/gp.php?{QUERY}={VALUE}&FORMAT={VALUE}. QUERY는 CATNR(카탈로그 번호 1~9자리), INTDES(발사 국제지정 yyyy-nnn), GROUP(스테이션·GPS 등 미리 정의된 그룹), NAME(이름 부분검색), SPECIAL(특별 세트)이고 대문자여야 한다. FORMAT을 생략하면 2026-05-09부터 CSV가 기본이다(문서).

실측(2026-12-10 16:07~16:09 KST, 무키, UA SiteCheck/1.0):

- gp.php?CATNR=25544&FORMAT=TLE → 200, ISS 3줄 TLE. EPOCH 26343.84115 = 2026-12-09 20:11 UTC로, 측정 시각(12-10 07:08 UTC)보다 약 11시간 전이라 하루 이내 신선함.
- GROUP=stations&FORMAT=json → 200, 18개 객체(ISS ZARYA, POISK, CSS 모듈 등). OMM JSON 필드(EPOCH, MEAN_MOTION, ECCENTRICITY…) 그대로.
- GROUP=visual&FORMAT=TLE → 200, 155개 객체(3줄 TLE 465행).
- GROUP=active&FORMAT=TLE → 200, 2.47초, 2,650,536바이트(2.65MB), 15,777개 객체. 전체 운용 객체 목록이 한 번에 온다. 문서 공지의 SATCAT은 101,581건.
- CATNR=25544&FORMAT=csv → 200, OMM CSV 1행.
- NAME=zzqqxx → 404 "No GP data found".
- JSON 포맷은 CSV의 약 3배 크기라 CSV 권장(실측 대비, 문서 권고와 일치).

이용 정책이 이 API의 핵심이다(usage-policy.php, 2026 Nov 16 개정판, 확인 2026-12-10). 정책 원문은 필요한 데이터만 받고 "갱신당 한 번만" 내려받으라고 하며, GP 데이터의 갱신 주기는 2시간이라고 적는다. 그러니 GP는 2시간에 한 번보다 자주 받을 이유가 없다. 하루 1회로 받는 것은 필요에 따라 더 드물게 받는 운용 선택일 뿐 정책 문구가 아니다. jsonDir 같은 디렉터리 조회는 1시간에 1회 이하로 할 것, 압축(gzip/brotli)을 요청할 것, JSON은 CSV의 약 3배라 CSV를 쓸 것도 정책에 있다. 한도를 넘거나 오래된 URL을 쓰면 HTTP 오류(301·403·404·50x)가 돌아오며, 받으면 자동 조회를 멈추고 사람에게 알리라고 한다. "자유롭게 쓰는 오픈 API"라는 인상과 달리 규칙이 공식 문서로 존재한다.

6자리 전환(1-5절)을 다시 붙잡는다. 실무에서 가장 흔한 실패는 "예전 코드가 갑자기 안 되는" 것이다. CelesTrak의 원인은 두 가지로 정리된다: 포맷 기본값의 CSV 전환(2026-05-09)과 5자리 번호 소진(2026-07-11). 둘 다 문서에 공지돼 있지만, 오래된 튜토리얼을 따라 친 코드는 그대로 실패한다.

### 3-2. Where the ISS at? — 헤더에 한도를 공개하는 개인 프로젝트

Where the ISS at?(wheretheiss.at)는 ISS의 실시간 위치를 JSON으로 주는 개인 프로젝트 REST API다. TLE 기반 궤도 전파로 위치를 계산하고, 브라우저 지도와 관측 알림 앱도 함께 운영한다. 단일 위성만 제공한다: /v1/satellites 목록 = [{"name":"iss","id":25544}].

실측(2026-12-10 16:07~16:09 KST, 무키, UA SiteCheck/1.0):

- /v1/satellites/25544 → 200. 위도 21.44, 경도 -19.60, 고도 417.4km, 속도 27,591km/h, daylight, footprint 4,494km.
- /positions?timestamps=로 과거·미래 위치 일괄 조회: +1시간·+6시간·+9일·+11일 모두 200. 실측상 10일을 넘겨도 동작했다(문서 상한 표기는 확인 못 함).
- /tles → 200, TLE 2줄. tle_timestamp가 요청 시각보다 약 34시간 이전이었다. 즉 이 API의 TLE는 묵은 것이고, 최신 TLE가 필요하면 CelesTrak과 병용하는 편이 낫다.
- /v1/satellites/99999 → 404 {"error":"satellite not found","status":404}. 에러도 JSON이다.
- UA 비우고 연발 5회 → 200 ×5. UA 불필요, CORS 전체 허용(Access-Control-Allow-Origin: *).
- 응답 헤더: X-Rate-Limit-Limit 350 / X-Rate-Limit-Remaining 349(첫 호출 기준) / Interval "5 minutes". 문서 표기는 "약 1회/초"지만 헤더 기준이 350회/5분(평균 1.17회/초)이라 쓸 때는 Remaining을 따라가는 게 정확하다.
- 서버 스택: Apache/2.2.22 (Ubuntu), PHP/5.3.10 — 꽤 오래된 스택으로 서비스 중이다. 안정성을 근거로 쓰려면 이런 관찰도 기록해 둔다.

기능의 한계도 실측으로 확인했다. 패스(관측 가능 통과) 예측 엔드포인트는 없다. visibility 필드는 daylight/eclipsed 두 값이 있는 것으로 기록했으나(12-10 재측정에서는 daylight만 관찰), 한국 상공 통과 시각 계산은 /positions 결과를 자기 좌표와 대조해 직접 구현해야 한다. 단위는 ?units=kilometers|miles로 바꿀 수 있다(miles 실측: 고도 259.4mi, 속도 17,145mph).

### 3-3. 대조 — 한도의 공개 위치와 갱신 주기

두 API는 같은 우주 데이터인데 계약 구조가 다르다. CelesTrak은 "갱신당 한 번만 다운로드"(GP는 2시간마다 갱신)라는 캐시 정책이 공식 문서로 존재하고, 한도를 넘으면 403 같은 오류 응답이 온다. Where the ISS at?은 헤더로 남은량을 알려주니 클라이언트가 스스로 조절한다. 묶으면 좋은 조합이 된다: 실시간 위치는 Where the ISS at?, 최신 TLE·대량 카탈로그는 CelesTrak.

## 4장. 미술·항공: Art Institute와 adsbdb — UA와 이용약관 밖의 조항

### 4-1. Art Institute of Chicago — UA를 요구하는 미술관 API

시카고 미술관은 2021-02부터 미술관 공개 데이터를 단일 REST API로 제공한다(공식 발표 2021-02-08). 작품·작가·전시·이미지 리소스별 엔드포인트로 검색·상세를 주고, 고해상도 이미지는 별도 IIIF(국제 이미지 상호운용 프레임워크) 서버에서 크기를 지정해 내려받는다.

실측(2026-12-10 16:07~16:09 KST, 무키, UA SiteCheck/1.0):

- /artworks/search?q=monet&limit=3 → 200, total 133,418. 1위가 Water Lilies(id 16568).
- /artworks/16568 → 200. Water Lilies / Claude Monet / 1906 / Oil on canvas / is_public_domain: true.
- ?fields=id,title,artist_title,image_id,is_public_domain 처럼 필요한 필드만 지정하면 응답이 확 준다(기본 상세는 수십 개 필드를 다 실어온다).
- IIIF 이미지: www.artic.edu/iiif/2/{image_id}/full/843,/0/default.jpg → 200, image/jpeg, 약 272KB(278,626바이트). 너비만 지정하면 세로는 비율 유지다.
- 없는 image_id로 IIIF 요청 → 404, 단 JSON이 아니라 text/plain. 파서 주의.
- 없는 경로(/api/v1/zzz) → 404 JSON. 에러 형식이 엔드포인트마다 다르다.
- UA 없음 → 403(Cloudflare 차단, 측정 환경 한정). 이 책의 측정에서 일반 UA 유무에 따라 응답이 갈린 유일한 API다.
- 응답 헤더: x-ratelimit-limit 60 / remaining 58(60회/분). server cloudflare. x-cache: Error from cloudfront는 UA 없는 403 응답에서 관찰했다.
- /api/v1 루트 → 302, openapi.json으로 리다이렉트. 기계 판독용 사양서가 동봉돼 있다.

> **환경 의존성:** 위 관찰은 측정 환경에 한정된다. 같은 환경에서 연속 3회 같은 결과(UA 없음 403, SiteCheck/1.0 200, 403 본문은 "Request blocked", 헤더는 server: cloudflare와 via CloudFront)였다. 그러나 같은 날 다른 환경에서 호출했을 때는 UA를 넣어도 403이 나왔고, 다른 검수 환경에서는 UA 유무와 관계없이 Cloudflare 403이 관찰됐다는 의견도 있었다(직접 재현하지는 못함). 일반 UA 유무만으로 통과가 갈린다고 단정할 수 없다. 통과를 가정하지 말고, 403이 오면 요청을 멈추거나 간격을 늘려 다시 시도하고 사람에게 알리는 처리를 코드에 넣어 둔다. 문서가 부탁한 `AIC-User-Agent`(프로젝트 이름과 연락 이메일)도 함께 보내는 것이 예의에 맞다.

이미지 재이용은 is_public_domain: true인 작품으로 한정하는 게 안전하다. 최신 작품은 저작권이 미술관·작가 쪽에 남아 있다. 이번 실측에서 확인한 퍼블릭 도메인 사례는 모네 1906년 수련이다.

### 4-2. adsbdb — 등록부·항공사 무료 DB, 그리고 조항이 있는 곳

adsbdb는 항공기 등록부·플라이트루트·항공사를 주는 무료·무키 API다. 공개 오픈소스 프로젝트(Rust + axum + PostgreSQL + Redis, MIT)로 공식 운영 인스턴스는 api.adsbdb.com이다. 데이터는 수동·커뮤니티 큐레이션: 항공기는 PlaneBase, 플라이트루트는 README에 명시된 별도 출처의 작업 데이터, 사진은 airport-data.com에서 URL로 링크한다. 운영자가 직접 집에서 수신한 항적을 5분마다 DB에 넣어 데이터를 키운다고 공개적으로 밝힌 바 있다(Reddit r/ADSB 공개스레드 2022-06-13, 개발자 본인 글).

엔드포인트 구조(v0): /aircraft/{등록번호|Mode-S}, /mode-s/{hex}, /n-number/{N번호}, /callsign/{콜사인}, /airline/{ICAO|IATA}, 각각 /random 포함. /aircraft/{등록번호}?callsign={콜사인}처럼 등록부+플라이트루트를 한 번에 묶어 조회할 수 있다. 수정은 PATCH(인증 헤더 필요)나 GitHub Issues(Data 태그)로 한다.

실측(2026-12-10 16:07~16:09 KST, 무키, UA SiteCheck/1.0):

- /v0/aircraft/N905NA → 200. 보잉 747-123, 소유자 "NATIONAL AERONAUTICS AND SPACE ADMINISTRATION", 사진 URL 포함.
- /v0/mode-s/AC82EC → 200, "N905NA". hex에서 등록번호 역조회.
- 소문자로 넣어도 200(대소문자 무관).
- /v0/callsign/KAL801 → 200. 응답에 항공사·출발·도착 공항 필드가 구성돼 있음을 확인했다. 플라이트루트 데이터에는 아래 5장의 재게시 금지 조항이 붙어 있으므로 이 책에서는 응답 레코드 자체를 싣지 않고 절차만 기록한다.
- /v0/aircraft/N905NA?callsign=KAL801 → 200. {aircraft, flightroute}로 한 번에 온다.
- /v0/airline/KAL → 200. Korean Air / KE / KR.
- random 3종 → 200(Beech D18S 등 무작위 반환).
- 에러: /v0/aircraft/ZZZ999 → 404 JSON {"response":"unknown aircraft"}. /v0/airline/XXX99 → 400. 콤마로 두 건 조회 → 400 "invalid modeS or registration"(한 요청 한 건만).
- /v0/n-number/AC82EC → 400 "invalid n-number". hex 입력을 거부했다. 유효 입력 형식은 문서가 불명확해 [미확인]으로 남긴다.
- 사진 URL(image.airport-data.com) → 200, image/jpeg, 약 78KB(80,038바이트).
- UA 없이 동일 요청 200. 응답 헤더: server "api.adsbdb.com v1.0.0", CORS *. rate-limit 헤더 없음(1-2절 참조).
- 한국 등록기 /v0/aircraft/HL8269 → 404 "unknown aircraft". DB가 미국 FAA N-번호 중심임을 실측으로 확인했다(일본 JA 등 제3국은 미실측).

주의: adsbdb(정적 DB)와 adsb.lol(api.adsb.lol/v2, 실시간 항적)은 별개 서비스다. 이름이 비슷해 혼동하기 쉬운데, adsbdb는 "이 기체가 뭐냐, 이 콜사인이 어디서 어디로 가는 경로냐"를 묻는 DB이고 실시간 위치는 주지 않는다.

### 4-3. 대조 — UA 유무에 민감한 API vs 둔감한 API, 그리고 조항의 위치

같은 "무료·무키 공개 API"인데 요구 조건이 정반대다. Art Institute는 측정 환경에서 일반 UA를 싣지 않으면 막혔고(문서는 `AIC-User-Agent`를 부탁한다), adsbdb는 UA 없이도 응답했다. 그리고 조항의 위치도 다르다: Art Institute의 핵심 조건은 is_public_domain 필드(데이터 안에)인 반면, adsbdb의 핵심 조건은 README(데이터 밖)에 있다. 어느 쪽이든 "문서 본문만 읽고 끝내면 놓친다"는 점은 같다.

## 5장. 이용약관은 문서 밖에 있다 — README·가이드 원문 찾기

API 문서 본문은 "무료입니다, 키가 없습니다"만 말하고, 진짜 규칙은 README·가이드 부록·별도 정책 페이지에 숨어 있다. 6종에서 확인한 조항을 출처 URL과 확인일과 함께 정리한다.

| API | 조항 | 위치 | 확인일 |
|---|---|---|---|
| adsbdb | 플라이트루트 데이터는 허가 없이 복제·게시·타 DB 편입 금지(README에 명시된 별도 출처의 작업 데이터) | https://github.com/mrjackwills/adsbdb (README) | 2026-12-10 |
| YGOPRODeck | 데이터 로컬 저장·호출 최소화(미준수 시 IP 블랙리스트/롤백), 20회/초 한도(초과 시 1시간 차단), 이미지 핫링크 금지 | https://ygoprodeck.com/api-guide/ | 2026-12-10 |
| CelesTrak | 갱신당 1회 다운로드(GP 갱신 2시간)+캐시, jsonDir 1시간 1회, 압축·CSV 권장, 한도 초과 시 403 등 오류 응답 | https://celestrak.org/usage-policy.php (2026 Nov 16 개정) | 2026-12-10 |
| PokeAPI | Pokémon과 캐릭터 이름은 Nintendo의 상표라는 고지. GraphQL은 IP당 시간당 100회. (상업 서비스의 상표·이미지 권리 유의는 필자의 권고이고 문서 조항이 아니다) | https://pokeapi.co/about/ , https://pokeapi.co/graphql/ | 2026-12-10 |
| Art Institute | 익명 사용자 분당 60회, `AIC-User-Agent` 헤더를 예의상 부탁함. 문서는 is_public_domain 필터로 퍼블릭 도메인 작품만 거르는 검색 예를 보인다(이미지 재이용을 이 값으로 한정하라는 문구는 아니고 필자의 안전 권고) | https://api.artic.edu/docs/ (General Information, 검색 예) | 2026-12-10 |
| Where the ISS at? | 한도는 "roughly 1 per second", X-Rate-Limit 헤더로 확인하라고 안내. 재게시 금지성 조항은 이번 확인에서 발견하지 못함 | https://wheretheiss.at/w/developer | 2026-12-10 |

재게시 금지 데이터를 다루는 법이 이 책의 원칙이다. 조항이 붙은 API 데이터는 본문에 데이터 자체(예시 레코드 포함)를 옮기지 않는다. 조항 원문의 위치·확인일과 실측 절차만 기록한다. 예컨대 adsbdb 플라이트루트 조회는 "콜사인으로 요청해 200과 플라이트루트 필드 구성을 확인했다"로 끝내고, 응답에 나온 공항 코드·좌표를 예시로 재인쇄하지 않는다. 조사 결과를 공유하려는 사람이 조항을 위반하는 가장 흔한 경로가 바로 "예시로 레코드 하나 싣기"이기 때문이다.

법적 결론은 이 책의 범위가 아니다. 여기서는 조항이 어디에 있고 무엇이라고 적혔는지만 기록하고, 실제 판단은 각 조항 원문과 전문가 확인으로 넘긴다.

## 6장. 실측 노트 방법론 — 실측 12~15건을 어떻게 뽑나

이 책의 재료인 6종 실측 노트는 같은 형식으로 만들었다. 노트 하나가 실측 12~15건을 담는다. 구성은 이렇다.

1. 핵심 질문 표: 가입·키가 필요한가, 무료인가, 무엇을 주나, 포맷은, 갱신 주기는, 사용 한도는, 검색 방법은. 답마다 근거를 문서인지 실측인지 구분해 적는다.
2. 작동 원리: 엔드포인트 구조와 데이터 흐름. 문서에서 읽은 설명과 실측으로 확인한 동작을 나눠 쓴다.
3. 실측: 날짜·시간대·도구·UA를 명시한 요청-응답 기록. 성공뿐 아니라 에러(404·400·403)와 경계값(한도·갱신 주기)을 일부러 건드려 본다.
4. 초기 인상 대비 정정: 초기 인상 대비 실측에서 정정된 것. "포맷 기본값은 TLE" 오인 → CSV 전환 같은 항목이 여기 온다.
5. 한국 소개 재검증: 검색 채널·검색어·결과 건수·확인일(7장).
6. 출처 목록: 실측 URL, 문서 URL, 제3자 기록 URL을 나눠 적는다.

"실측 12~15건"을 뽑는 감각은 이렇다. 정상 응답 하나만으로는 노트가 안 된다. 반드시 포함할 것은: (a) UA를 뺀 요청(차단 여부), (b) 존재하지 않는 자원 요청(에러 형식), (c) 한도·갱신 주기 관찰(헤더나 문서), (d) 부속 데이터(이미지·사진) 실제 다운로드, (e) 포맷 옵션 하나 이상(CelesTrak의 TLE/CSV/JSON처럼). 이 다섯 종류가 겹치면 12~15건이 자연스럽게 모이고, 노트끼리 같은 형식이라 대조가 가능해진다. 이 책의 1장(다섯 가지)과 부록 A(비교표)는 바로 그 대조에서 나왔다.

기록 규칙도 지켰다. 측정값은 발표하기 전에 한 번 더 재고, 환경 탓을 먼저 배제한다. '국내 미소개'라는 주장은 검색해 본 뒤에만 쓴다. 새 데이터 소스를 쓰면 라이선스와 출처를 같은 자리에 적는다.

## 7장. 한국어 소개가 없을 때 — 미개척 소재 검증기

"한국어 소개가 0건"이라고 쓰는 것은 주장이지 사실이 아니다. 사실이 되려면 절차가 동반돼야 한다. 이 책에서 쓴 절차와 6종 판정 결과다(확인일 2026-12-08).

절차: (1) 구글 한국어 검색으로 소재명+API·한국어 키워드 조합을 돌린다. (2) 네이버 블로그·velog·tistory·GeekNews를 채널별로 확인한다. (3) 찾은 글은 연도와 함께 기록하고, 검색 도구가 본문을 직접 열지 못한 채널은 [미확인]으로 남긴다. (4) 판정은 "0건"이 아니라 "어디를 어떻게 찾았더니 무엇이 나왔다"로 적는다.

6종 판정(2026-12-08 확인일 기준):

- PokeAPI: 한국어 소개 다수(velog 2건(2023·2024), lovizu.com 2026-08-28, tistory 2023-03). GeekNews 0건. 네이버 블로그·뉴스는 이번 검색 도구로 직접 확인하지 못했다([미확인]). 판정: 이미 널리 소개됨.
- YGOPRODeck: API 자체 소개 0건(네이버·velog·tistory·GeekNews 검색). 단 한국어 데이터 API 클론 프로젝트 1건을 확인했다(개인 저장소 1건이라 계정명은 적지 않는다). 영어 소개 다수. 판정: 미개척.
- CelesTrak: 서비스 자체는 국내 알려진 출처(머니투데이·유니콘팩토리 기사(2026-11)에서 저궤도 위성 수 출처로 인용, QJC 블로그 2026-10 OSINT 지구본 리뷰에서 TLE 원천으로 설명, KARI 나노위성 오픈소스 페이지, 2014년 네이버 블로그 PyEphem 글이 구형 satcat.txt 파일을 언급). GeekNews 0건, 네이버 블로그 API 사용법 소개글 0건. 판정: 서비스는 알려졌으나 신규 GP 쿼리 API 사용법 소개는 미개척.
- Where the ISS at?: 한국어 전용 소개 글 0건(네이버·velog·tistory·GeekNews, 검색 결과 확인분 기준). 영어권 소개(pasarapi.xyz 가이드 등) 존재. 판정: 미개척.
- Art Institute of Chicago: API 소개 글 0건(시카고 미술관 여행 후기(2009 블로그)만 확인). 영어권은 공식 발표(2021-02-08)와 API 목록사이트 소개 다수. 판정: 미개척.
- adsbdb: 한국어 웹 검색 2회(네이버·다음·티스토리·velog·GeekNews 대상, "adsbdb 항공기등록부 API" 등 쿼리) 0건. 영어권은 Reddit 공개스레드(2022-06)·publicapis.dev·GitHub 에코시스템에서만 확인. 판정: 미개척.

이 판정이 이 책을 쓴 이유다. 6종 중 4종(Where the ISS at?·Art Institute·YGOPRODeck·adsbdb)은 국내 소개가 0건으로 확인됐고, CelesTrak은 신규 GP 쿼리 API만 미개척, PokeAPI는 이미 널리 알려진 소재다. 즉 이 책이 처음으로 한국어로 정리하는 부분이 실측 노트만큼은 존재한다.

## 부록 A. 6종 한눈 비교표(2026-12-10 실측 기준)

| 항목 | PokeAPI | YGOPRODeck | CelesTrak | Where the ISS at? | Art Institute | adsbdb |
|---|---|---|---|---|---|---|
| 키·가입 | 불필요 | 불필요 | 불필요 | 불필요 | 불필요 | 불필요 |
| UA 없이 | 200 | 200 | 200 | 200 | 403(환경 의존) | 200 |
| 한도 공개 | GraphQL 100회/시간(IP당, 공식 GraphQL 안내) | 문서: 20회/초, 초과 1시간 차단 | 문서: 갱신당 1회(GP 2시간)+캐시, 위반 시 403 | 헤더: 350회/5분 | 헤더: 60회/분 | 문서 없음, 제3자 기록만([미실측]) |
| 취득 방식 | 페이징(기본 20) | 전체 덤프 21.5MB | 그룹별 일괄(active 15,777개·2.65MB) | 단일 위성 | 검색+IIIF 이미지 | 개별 조회(+random) |
| 갱신·신선도 | 정적 JSON 빌드 서빙 | cache-control max-age=1800 | GP 2시간 갱신·갱신당 1회 다운로드 | TLE 약 34시간 묵음 실측 | — | 수동·커뮤니티 큐레이션 |
| 한국어 데이터 | ko 내장(팬텀·10만볼트) | 없음(클론 존재) | 없음 | 없음 | 없음 | 없음 |
| 한국 소개 판정 | 이미 널리 소개됨 | 미개척 | 신규 GP API만 미개척 | 미개척 | 미개척 | 미개척 |
| 주요 조항 | Nintendo 상표 고지(사이트 하단) | 로컬 저장 요구·이미지 핫링크 금지 | 이용 정책(갱신당 1회) | 이번 확인 없음 | 퍼블릭 도메인 한정 | 플라이트루트 재게시 금지 |

## 부록 B. 실측·출처 일람

- 6종 실측 노트: PokeAPI·CelesTrak·Where the ISS at?·Art Institute·YGOPRODeck·adsbdb (실측 2026-12-10)
- 실측 시각: 2026-12-10 16:07~16:09 KST, 도구 curl, UA SiteCheck/1.0, 무키
- 실측 기록 위치: 호출별 상태 코드·크기·헤더 원본은 조판본 PR(instint-sandbox 비공개 저장소 PR #558)의 `RU/EBOOK3_TYPESET/src/측정로그_20261210.txt`에 있다. 아래 공식 원문은 정책·조항의 출처이고 실측값의 출처가 아니다.
- 주장별 공식 원문(2026-12-10에 다시 열람):
  - PokeAPI GraphQL IP당 시간당 100회: https://pokeapi.co/graphql/
  - PokeAPI Nintendo 상표 고지(사이트 하단): https://pokeapi.co/about/
  - PokeAPI REST 레퍼런스: 공식 주소 pokeapi.co/docs/v2는 404(2026-12-10 확인). 독립 안내 사이트 https://pokeapi.org 는 접속 200만 확인(내용은 2026-12-08 열람)
  - YGOPRODeck 로컬 저장·20회/초·1시간 차단·이미지 핫링크 금지: https://ygoprodeck.com/api-guide/
  - CelesTrak 갱신당 1회·GP 2시간 갱신·jsonDir 1시간 1회·CSV 권장·오류 응답(2026 Nov 16 개정): https://celestrak.org/usage-policy.php
  - Where the ISS at? 한도 안내와 X-Rate-Limit 헤더: https://wheretheiss.at/w/developer
  - Art Institute 익명 분당 60회와 `AIC-User-Agent` 부탁(General Information > Authentication): https://api.artic.edu/docs/
  - adsbdb 플라이트루트 복제·게시·편입 금지(README): https://github.com/mrjackwills/adsbdb
- 국내 소개 판정 검색 채널: 구글 한국어 검색·네이버 블로그·velog·tistory·GeekNews(확인일 2026-12-08; 채널별 세부는 7장)

## 마무리 — 6종은 시작점이다

이 책의 방법(노트 형식의 실측, 문서 밖 조항의 기록, 국내 소개 판정의 절차화)은 6종에서 끝나지 않는다. 같은 형식의 노트를 늘리면 이 책은 시리즈로 이어진다. 다음 편에서 다룰 후보는 국내 공공데이터 오픈 API, 날씨·기상, 지도·지리다. 기준은 이 책에서 세운 다섯 가지 그대로다. 어디서 막히는지를 실측으로 알려주는 것이 이 시리즈가 독자에게 주는 가치다.
