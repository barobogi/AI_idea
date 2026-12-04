# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
FB = "/workspace/.fonts/"
FBOLD = FB + "NanumGothic-Bold.ttf"
FREG  = FB + "NanumGothic-Regular.ttf"
def F(b, s): return ImageFont.truetype(FBOLD if b else FREG, s)
def wrap(s, f=None):
    f = f or F(False, 29)
    out, cur = [], ""
    for ch in s:
        if f.getlength(cur + ch) > W - 130 - 60:
            out.append(cur); cur = ch
        else: cur += ch
    out.append(cur)
    return out or [""]
W = 1080; BG = (17,18,23); CARD = (28,30,38); ACC = (255,214,10); SUB = (150,155,165); TXT = (235,237,240)
data = [
 ("헤더", "Threads 인기글 브리핑", "2026년 12월 5일 (토) 00시 KST · 수집 00:04~00:31 · 국가 6 · 검색 7건"),
 ("최고", "런 신규 최고", "@fabriziorom (영국, 1d) 맨유 연패 'Another defeat for Manchester United. Only one win in Premier League. It's December.' ♥2.7K·댓98 [DgdkvbdCGz6] — 21시 신규 최고 @mama.on.a.mission777 RIP 버핏 ♥437 대비 상향"),
 ("최고", "구 날짜 최고", "이번 런 신규 구 날짜 최고 없음 — 구 최고 @dnounygh (한국, 1d) ♥1.8K [DgbIiV6kg-L]·21시 구 최고 @jaykoon__ ♥670 모두 이번 Top 미관측"),
 ("한국 · 워런 버핏/제미나이", None, [
   "워런 버핏: @nolja119 60년 연평균 20%·향년 96세 정리 [DgfPuCpGfTO] · @wansook999 11/16 7조 3,000억 원 기부 발언 [DgbVrjck6AK] · @ps4_justdoit 버핏 3-point (1965년 버크셔·손실 금지·S&P500 인덱스+유산 90%) [DgbNZtanw_x·DgbNDCZnyp8]",
   "워런 버핏: @su4kay 1930~2026 연표·《예측의 기술》 [DgcuWo4CMJp] · @stockvest_02 누적 수익 550만%+·600억 달러 기부 서약 [DgbJpFXEuTW] · @eebarum 하워드 막스 발언 [DgeNOlYoQKM] — 좋아요 수 화면 기록 미보존",
   "제미나이: @sandwich.ai_ Gemini 4 Live (12/2 공개, 응답 0.39초, 정답률 65.1%→79.6%) [DgdlCiQSlW6] · @bstory_economy Google AI Pro 월 7,300원 [DgMncqGoLW_] · @posi_circle 대학생 Plus 1년 무료 [DgAiUT8H4-B] · @castleball17 200불 요금제 [Dft_H32kreD]",
 ]),
 ("미국 · Warren Buffett", None, [
   "재관측 상승: @bobeunlimited (22h) 버핏 2016 연차서신 인용 ♥2.5K·재168 [DgdEZMgG6RE] — 12/4 00시 ♥2.1K 관측 대비 상승",
   "신규: @cookievonstercookies (1d) ♥1.2K [DgbLkliGK66] · @tomwienner 부고 인용 ♥257 [DgcjLkcFQyK] · @robevac '화요일 오후 평화로이 별세' 버크셔 발표 인용 ♥97 [DgbJODUoGhn]",
   "신규: @budgetdog top 8 지혜 [DgdWgv5JaGQ] · @lynnegott 'anti Jensen Huang'·99% 기부 서약 [Dgbi_PXD2HT] · @chelseavonchaz Giving Tuesday $20M 격차 [Dgb8WilFPoo] · @apnews 최고·최악 투자 [Dgc0-UlFFvk] · @mohamed.el.erian The Economist 인용 [DgfLXFLAhMh] — 좋아요 수 미기재",
 ]),
 ("일본 · 워렌 버핏 (일본어 검색)", None, [
   "신규 최고: @jaken__seaside (2d) 일본어 추모 ♥59 [DgbXj_WEifc]",
   "@dalgrack (1d) 99% 기부·8시간 수면·3만 달러 집 68년 거주 ♥42 [DgfNyYZk8yk] · @detached_retsina (1d) 96세 마지막 인터뷰 경고 ♥30 [DghDboLpWgx] · @quotecatalog ♥12 [DghC0uMHA_7]",
   "재관측: @horangib (15h) 1958년 3만 1,500달러 집 반박 ♥2 [DggZIMBEnVt] · @ajbadiolaofficial 마지막 메시지·66조 달러 기부 ♥2 [DghUzOtE6Nb] · @41og4 ♥1 [DggR1kvmE77] · @windhope (40m) 워렌버핏 태그 [Dgh9VpNEwtx] — 일본어 원문 게시물 위주 한계 지속",
 ]),
 ("영국 · 스포츠 — 맨체스터 유나이티드 (태그, 멤버 20.7K)", None, [
   "런 신규 최고: @fabriziorom (1d) 연패 선언 ♥2.7K [DgdkvbdCGz6] · 같은 계정 12/2 20:36 UK 기준 최하위 표 ♥688 [Dgdbc8cCP49]",
   "@kevonstage (21h) '강등되면 새 팀 골라도 되나' 유머 ♥258·댓139 [Dgfq_LGGOdX] · @danielinnisscomedy (1d) 크리스마스 유머 ♥101 [Dgex1LVlO1Z] · @anning_cletus (19h) 공격진 비판 ♥92 [Dgf8E2EEcZB]",
   "추가: @ryanair (2h) ♥53 · @cepeblack (1d) ♥45 · @benfosters (1d) 뉴캐슬 실점 ♥24 [DgdcgmsgLpp] · @goal (52m) 루니 I'm a Celebrity 무관 ♥14 [Dgh8BLpCKzu] · @partuwr (16h) 리그 거꾸로 유머 ♥11 [DggSJtjgHa9]",
 ]),
 ("독일 · 스포츠 — 바이에른 뮌헨", None, [
   "이번 런 신규 확보 실패: 스크롤 중 미디어 로딩 실패로 게시물 기록 미확보 — 03시 런에서 재확보",
   "구 참고: @efawohoben_ (3d) 맨유-바이엘른 카운트다운 ♥805 [DgWOaS7jbsK]는 12/4 하루 종일 검색 Top 유지",
 ]),
 ("이탈리아 · 스포츠 — 세리에A (추가국 유지)", None, [
   "신규 최고 없음: @juvenewslive 스팔레티·콜로 무아니·맥케니 관련 [Dgh6koCCPaV] · @live2sport_tips 볼로냐-로마 승부예측(배당 1.85→1.73) [DghHPpTkTAp] · @sunderlandfan433 [Dgh7gkwCB-i] · @winwithwood [Dgh5YS3iFES] — 좋아요 수 화면 기록 미보존",
   "판정: 2연속 런 신규 최고 부재 — 다음 런에서 경기 일정 반영 재평가",
 ]),
 ("21시→00시 대조", None, [
   "21시 신규 최고 @mama.on.a.mission777 RIP 버핏 ♥437 [DgcQdBxlm1I]·구 최고 @jaykoon__ ♥670 모두 이번 런 Top 미관측 — 버핏 Top 순환",
   "주제 지속: 버핏 별세(12/1, 96세) 국면은 12/4 전 런(8개)에 이어 이번 00시 런까지 한국·미국·일본 최상위. 맨유는 부진·강등 논의로 확산(fabriziorom 2건 Top)",
 ]),
]
H = 150
for _, t, items in data:
    if t: H += 120
    if isinstance(items, list): H += 60 + len(items) * 46
    else: H += 130
H += 220
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
y = 70
d.rectangle([0, 0, W, 8], fill=ACC)
d.text((60, y), "Threads 인기글 브리핑", font=F(True, 56), fill=TXT); y += 84
d.text((60, y), data[0][2], font=F(False, 30), fill=SUB); y += 70
for sec, title, items in data[1:]:
    title = title or sec
    y += 26
    d.rectangle([60, y, 60 + 10, y + 44], fill=ACC)
    d.text((86, y - 2), title, font=F(True, 38), fill=TXT); y += 66
    if isinstance(items, str):
        for line in wrap(items):
            d.text((60, y), line, font=F(False, 30), fill=TXT); y += 46
        y += 22
    else:
        for it in items:
            for line in wrap(it):
                d.text((86, y), line, font=F(False, 29), fill=TXT); y += 44
            y += 8
d.text((60, y + 16), "출처: threads.com Top 정렬 · 로그인 @white_red_wine · FO 브리핑", font=F(False, 26), fill=SUB)
img.save("/workspace/AI_idea/cowork/threads_trend/threads_trend_2026-12-05_00시_카드.png")
img.save("/workspace/v20261205_00_card.png")
print("card", img.size)
