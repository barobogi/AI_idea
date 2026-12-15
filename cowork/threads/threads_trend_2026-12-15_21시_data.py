# -*- coding: utf-8 -*-
# 21시 런 판독 데이터 — 2026-12-15, browser 실측 (threads.com 검색 Top 탭, 21:05~21:33 KST, epoch 38~50)
# 판정: 정상=오늘 화제/실제 상호작용, 낮음=신규·화력 약함, 구형=1주 이상 경과, 엉둥=검색어와 무관
# 하트 "-" = 판독 시점 수치 미수집(패널 미노출). URL "—" = 게시물 ID 미수집.
ROWS = [
    # 트럼프 (정치·사회) — epoch 38
    ("트럼프","정치·사회",1,"@atlblackstar","24m","-","G20 트럼프 관련 게시물(24m 신규)","—","낮음"),
    ("트럼프","정치·사회",2,"@mmsc.1022","11h","-","Jensen Huang Mar-a-Lago 만찬 거절 발언","—","낮음"),
    ("트럼프","정치·사회",3,"@ethan_is_green","7h","-","Mar-a-Lago에서 Altman·머스크·팀쿡 동석 행사 오픈 (G20 대신)","/post/Dg9MqnXkvQO","낮음"),
    ("트럼프","정치·사회",4,"@jmskroll","14h","-","G20 트럼프-시진 회담 관련","/post/Dg8fbOQh63k","낮음"),
    # 환율 (경제·기술) — 재판독
    ("환율","경제·기술",1,"@num_economy","7h","0","환율 7월 최고보다 222원 하락","/post/Dg88Pdao608","낮음"),
    ("환율","경제·기술",2,"@dodori.wong","2h","2","유로달러 1.07 돌파","/post/Dg9eQKzCB1u","낮음"),
    ("환율","경제·기술",3,"@yeopjip.tip","23h","1","엔화 19년만에 최저 822원, 일본여행","/post/Dg7LsyZEq4B","낮음"),
    # 손흥민 (스포츠) — epoch 47
    ("손흥민","스포츠",1,"@himsseulsimseun","7h","3","손흥민 화이팅 김민수 화이팅 (ㅋㅋ)","/post/Dg9MJ-tnRVk","낮음"),
    ("손흥민","스포츠",2,"@threekyong","12/06/26","40","맨체스터 유나이트를 포체티노 갔다고 응원하게 되네","/post/DgkvyVSGPLS","구형"),
    ("손흥민","스포츠",3,"@wanasist","12/07/26","11","손흥민 말고 아는 축구선수 한 명만... 난 이강인까지밖에 모름","/post/Dgpe6ZcGQ6R","구형"),
    ("손흥민","스포츠",4,"@unosangin","10/07/26","396","손흥민 아버지 옆에 이분 누구 (사진, 영끌야르)","/post/DeKGp79ky1B","구형"),
    # 아이유 (연예·가요) — epoch 48
    ("아이유","연예·가요",1,"@ache.windflower","4d","50","아이유 인스타 통째로 비었다 해킹 당했나?","/post/DgxbKLfmvv4","낮음"),
    ("아이유","연예·가요",2,"@um.viewtyy","4d","5","3,336만 팔로워 아이유 인스타 'Unknown Person' 6년만 정규앨범 티저?","/post/Dgya28DmEuV","낮음"),
    ("아이유","연예·가요",3,"@jivvvx404","5d","66","아이유 사극 드라마 관련 질문","/post/Dgu63K5kbf2","낮음"),
    ("아이유","연예·가요",4,"@jashingam.class","12/05/26","2.2K","아이유만 일반인이네 (2.2K 하트)","/post/DgjJ6FSmEzN","구형"),
    # NFL (스포츠) — epoch 49
    ("NFL","스포츠",1,"@ronaldfilipkowski","20m","144","NFL 팬들 트럼프 QB 칭찬 조롱 '가장 안전한 스포츠 베팅'","/post/Dg-ADa0keDB","정상"),
    ("NFL","스포츠",2,"@raiderposts","16h","61","레이더스 2003년 이후 252패, 33.6일 분량","/post/Dg8TnChEk3L","낮음"),
    ("NFL","스포츠",3,"@mattlombardonfl","9h","34","이번 주말 리그 전반 상황 판단 실망","/post/Dg9AC0xjR3S","낮음"),
    ("NFL","스포츠",4,"@vonmiller","1d","371","LFG Big Blue (빈 밀러 발신)","/post/Dg6nCc8HU6I","낮음"),
    # Taylor Swift (연예·가요) — epoch 50, 생일 12/13 물결
    ("Taylor Swift","연예·가요",1,"@darriongross_","8h","0","There was Brittany and then there was Taylor Swift","/post/Dg9KPdQG6jp","낮음"),
    ("Taylor Swift","연예·가요",2,"@nina_brmt","20h","0","아리아나가 발 부었을 때 테일러 우글스 빌렸냐는 조크","/post/Dg727eviEw4","낮음"),
    ("Taylor Swift","연예·가요",3,"@brilynn_fields25","1d","642","Kelce 득점 시 방송이 테일러 히트곡 트는 것에 대한 긍정 평","/post/Dg5q6XnklJy","낮음"),
    ("Taylor Swift","연예·가요",4,"@gemsview","1d","9.7K","나이 들수록 테일러는 과장이 아니라 여성 경험을 기록한 것 (9.7K 하트)","/post/Dg5DalrJceq","낮음"),
    # 大谷翔平 (스포츠) — epoch 39
    ("大谷翔平","스포츠",1,"@rozabellaeri_enri.wax","9h","-","大谷 관련 신규 게시물","—","낮음"),
    ("大谷翔平","스포츠",2,"@mdr726731","1d","43","자宅空撮 비판 게시물","—","낮음"),
    ("大谷翔平","스포츠",3,"@masa040625","1d","375","近藤健介 배팅폼 관련","—","낮음"),
    ("大谷翔平","스포츠",4,"@umekun65","12/07/26","16","宝くじ 1億円 관련","—","구형"),
    # 紅白歌合戦 (문화) — epoch 40
    ("紅白歌合戦","기타·문화",1,"@tamix51","20h","-","紅白 관련 신규 게시물","—","낮음"),
    ("紅白歌合戦","기타·문화",2,"@mm_momonster","4d","334","二宮和也·田中雅功 관련","—","낮음"),
    ("紅白歌合戦","기타·문화",3,"@shalom.naoco","12/06/26","-","昭和 歌手 관련","—","구형"),
    ("紅白歌合戦","기타·문화",4,"@nakayoku7","11/21/24","408","紅白 打ち切り 관련 (작년 게시물)","—","구형"),
    # Strictly (연예·가요) — epoch 41
    ("Strictly","연예·가요",1,"@ok_mag","1h","-","Dani Dyer 크리스마스 TV 특집 (ok.co.uk 기사 공유)","—","낮음"),
    ("Strictly","연예·가요",2,"@tricia_b85","2d","-","Strictly 관련 게시물","—","낮음"),
    ("Strictly","연예·가요",3,"@alex_acts_out","12/06/26","-","Strictly 관련 게시물","—","구형"),
    ("Strictly","연예·가요",4,"@voxterrier","12/07/26","-","Strictly 관련 게시물","—","구형"),
    # Premier League (스포츠) — epoch 42 (태그 페이지)
    ("Premier League","스포츠",1,"@rioferdinandpresents","16h","49","MU 강등 관련 경고 (리오 퍼디난드)","—","낮음"),
    ("Premier League","스포츠",2,"@centredevils","18h","42","Glazers 매각 관련","—","낮음"),
    ("Premier League","스포츠",3,"@fpl_trolls","1d","129","Jackson 관련 밈","—","낮음"),
    # Bundesliga (스포츠) — epoch 43
    ("Bundesliga","스포츠",1,"@dailysport.kr","9h","-","뮌헨 호펜하임전 1-3 패, 12경기 무패 깨짐, 승점 26 4위, 김민재 벤치","—","낮음"),
    ("Bundesliga","스포츠",2,"@soccerbank_analysis","15h","-","분데스리가 분석 게시물","—","낮음"),
    ("Bundesliga","스포츠",3,"@isidmohan","1d","7","Bayern 첫 패배 관련","—","낮음"),
    ("Bundesliga","스포츠",4,"@grapresido","03/21/26","-","분데스 관련 구형 게시물","—","구형"),
    # Weihnachtsmarkt (기타·문화) — epoch 44
    ("Weihnachtsmarkt","기타·문화",1,"@bulldogrealestate","17h","3","비엔나 크리스마스 마켓은 화요일 20시가 낫다","/post/Dg8LD5RkTxV","낮음"),
    ("Weihnachtsmarkt","기타·문화",2,"@sauerlandseifen","12/07/26","114","Gschichten vom Weihnachtsmarkt 영상","/post/DgnR2KTDJbt","구형"),
    ("Weihnachtsmarkt","기타·문화",3,"@attrice.kat","12/06/26","96","Weihnachtsmarkt In Erfurt 영상","/post/DglPT5yHxyu","구형"),
    ("Weihnachtsmarkt","기타·문화",4,"@schramm.rolf","11/26/26","64","Weihnachtsmarkt Paderborn 사진 (Rolf Schramm)","/post/DgLOeJnjRWf","구형"),
    # Ligue 1 (스포츠) — epoch 45
    ("Ligue 1","스포츠",1,"@barcelonalivefans","3h","0","FC Barca 태그 게시물 (라리가 잠식)","/post/Dg9pgCokaoa","낮음"),
    ("Ligue 1","스포츠",2,"@football.meets.data","3h","5","UECL 2026/27 나라별 본선 예상 클럽 수 지도 (덴마크 4 등)","/post/Dg9sPNzGwH3","낮음"),
    ("Ligue 1","스포츠",3,"@bigemptybrain","18h","139","Real Madrid 태그, 오사수나전 다른 득점자 5명","/post/Dg8DrEEDt7U","낮음"),
    ("Ligue 1","스포츠",4,"@jeff_yuvinalis","22h","1","We only have one football club in the world (라리가 무관)","/post/Dg7luRIETvq","엉둥"),
    # AFL (스포츠) — epoch 46, 오프시즌
    ("AFL","스포츠",1,"@maddingly","12/07/26","14","I fucking hate the AFL (비하 표현 게시물)","/post/DgpUTMkCMEV","구형"),
    ("AFL","스포츠",2,"@greg.baum","04/10/25","83","AFL 칼럼 (지난 4월)","/post/DIQ-4_JzB_0","구형"),
    ("AFL","스포츠",3,"@amtravellife","09/28/24","13","Melbourne 공휴일 SYDNEY vs BRISBANE (2024)","/post/DAcEURczS42","구형"),
    ("AFL","스포츠",4,"@that_dan_guy","09/28/24","96","AFL grand final vs Super Bowl (2024)","/post/DAclkVqSctK","구형"),
    # NRL (스포츠) — 재판독
    ("NRL","스포츠",1,"@zerotackle","8h","2","NRL 은퇴 소식 (zerotackle.com)","/post/Dg96dWpEqVL","낮음"),
    ("NRL","스포츠",2,"@pendleburycraig","1d","4","1998 Knights/Roosters 회고","/post/Dg8qVEEvTNL","낮음"),
    ("NRL","스포츠",3,"@jaesen556","9h","1","First NRL Hunter Games (검색어 무관)","/post/Dg93zKcWqVL","엉둥"),
    ("NRL","스포츠",4,"@charles.wallis.549","5d","0","선수 뉴스 게시물","/post/DgzKjTVnWQL","구형"),
]
