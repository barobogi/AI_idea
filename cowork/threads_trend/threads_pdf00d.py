# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('NanumB', '/workspace/.fonts/NanumGothic-Bold.ttf'))
pdfmetrics.registerFont(TTFont('NanumR', '/workspace/.fonts/NanumGothic-Regular.ttf'))
W, H = A4
c = canvas.Canvas("/workspace/AI_idea/cowork/threads_trend/threads_trend_2026-12-05_00시_검증.pdf", pagesize=A4)
y = H - 40
def head(txt, sz=16, font='NanumB'):
    global y
    c.setFont(font, sz); c.setFillColorRGB(0.1,0.1,0.15)
    c.drawString(40, y, txt); y -= sz + 8
def body(txt, sz=10.5):
    global y
    c.setFont('NanumR', sz); c.setFillColorRGB(0.25,0.25,0.25)
    maxw = W - 90
    lines = []; cur = ""
    for ch in txt:
        if c.stringWidth(cur + ch, 'NanumR', sz) <= maxw: cur += ch
        else: lines.append(cur); cur = ch
    if cur: lines.append(cur)
    for ln in lines:
        if y < 60: c.showPage(); y = H - 40
        c.drawString(45, y, ln); y -= sz + 4
    y -= 4
def sec(txt):
    global y
    if y < 80: c.showPage(); y = H - 40
    c.setFillColorRGB(0.87,0.19,0.39); c.rect(40, y-4, W-80, 20, fill=1, stroke=0)
    c.setFillColorRGB(1,1,1); c.setFont('NanumB', 12)
    c.drawString(48, y+1, txt); c.setFillColorRGB(0.25,0.25,0.25)
    y -= 30
head("Threads 인기글 검증 리포트 — 2026-12-05 (토) 00시", 16)
body("수집 00:04~00:31 KST · Threads 검색 Top 정렬 (threads.com, 로그인 계정 @white_red_wine) · 검색 7건 (제미나이 검색, 워런 버핏, Warren Buffett, ウォーレン・バフェット, Bayern München, Serie A, Manchester United 태그[멤버 20.7K]) · 국가: 한국/미국/일본/영국/독일 + 추가국 이탈리아 (유지)")
body("검증 방식: 각 검색어 Top 결과를 브라우저로 직접 열람, 게시물마다 계정·게시 시각·좋아요 수를 화면에서 확인. 이번 런은 일부 국가(한국·이탈리아 등)에서 좋아요 수 화면 기록이 보존되지 않아 계정·게시 시각·내용만 기재한 항목이 있음(명시). 캐리오버·대조는 이전 런(12/4 21시, PR #400) 관측값과 비교. 버핏 별세(12/1, 향년 96세) 국면이 12/4 전 런(8개)에 이어 지속.")
y -= 6
sec("런 요약")
body("런 신규 최고: 영국/Manchester United 태그 @fabriziorom (1d 게시) 맨유 연패 선언 'Another defeat for Manchester United. Only one win in Premier League. It's December.' ♥2.7K·댓98·재91 [DgdkvbdCGz6] — https://www.threads.com/@fabriziorom/post/DgdkvbdCGz6 · 21시 신규 최고 @mama.on.a.mission777 RIP 버핏 ♥437 대비 상향 교체.")
body("구 날짜 최고: 이번 런 신규 관측 없음. 구 최고 @dnounygh (한국, 1d) ♥1.8K [DgbIiV6kg-L]와 21시 구 최고 @jaykoon__ ♥670 [구 날짜 05/01/26, 재관측 런] 모두 이번 런 Top에서 미관측.")
y -= 6
sec("한국")
body("워런 버핏: @nolja119 60년 연평균 20%·향년 96세 정리 [DgfPuCpGfTO] — https://www.threads.com/@nolja119/post/DgfPuCpGfTO · @wansook999 11/16 7조 3,000억 원 기부 발언 [DgbVrjck6AK] · @ps4_justdoit 버핏 3-point(1965년 버크셔 인수·손실 금지·S&P500 인덱스+아내 유산 90%) [DgbNZtanw_x, DgbNDCZnyp8] · @su4kay 1930~2026 연표·《예측의 기술》 [DgcuWo4CMJp] · @stockvest_02 누적 수익 550만%+·600억 달러 기부 서약 [DgbJpFXEuTW] · @eebarum 하워드 막스 발언 [DgeNOlYoQKM] — 이 섹션은 좋아요 수 화면 기록 미보존(계정·시각·내용만 검증).")
body("제미나이 검색: @sandwich.ai_ Gemini 4 Live 정리(12/2 공개, 응답 0.39초, 정답률 65.1%→79.6%) [DgdlCiQSlW6] · @bstory_economy Google AI Pro 월 7,300원 [DgMncqGoLW_] · @posi_circle 대학생 Plus 1년 무료·Pro 월 7,300원 [DgAiUT8H4-B] · @castleball17 200불 요금제 [Dft_H32kreD] — 좋아요 수 화면 기록 미보존.")
body("21시 대조: 21시 최고 @jaykoon__ (구 날짜) ♥670은 이번 런 Top에서 미관측.")
y -= 6
sec("미국")
body("Warren Buffett: 재관측 상승 @bobeunlimited (22h) 버핏 2016 연차서신 인용 ♥2.5K·댓5·재168 [DgdEZMgG6RE] — 12/4 00시 관측 ♥2.1K·재139 대비 상승 — https://www.threads.com/@bobeunlimited/post/DgdEZMgG6RE · @cookievonstercookies (1d) ♥1.2K [DgbLkliGK66] · @tomwienner 부고 인용 ♥257 [DgcjLkcFQyK] · @robevac 버크셔 '화요일 오후 평화로이 별세' 발표 인용 ♥97 [DgbJODUoGhn].")
body("신규(좋아요 수 미기재): @budgetdog 'died yesterday at age 96' top 8 지혜 [DgdWgv5JaGQ] · @lynnegott 'anti Jensen Huang'·99% 기부 서약 [Dgbi_PXD2HT] · @chelseavonchaz Giving Tuesday $20M 기부 격차 지적 [Dgb8WilFPoo] · @apnews 버핏 최고·최악 투자 정리 [Dgc0-UlFFvk] · @mohamed.el.erian The Economist 인용 [DgfLXFLAhMh].")
body("21시 대조: 21시 신규 최고 @mama.on.a.mission777 RIP 버핏 ♥437 [DgcQdBxlm1I]는 이번 런 Top에서 미관측 — 버핏 검색 3종 전 구간 스캔에서 재관측 없음(Top 순환).")
y -= 6
sec("일본")
body("ウォーレン・バフェット 검색: 신규 최고 @jaken__seaside (2d) 일본어 추모 ♥59 [DgbXj_WEifc] — https://www.threads.com/@jaken__seaside/post/DgbXj_WEifc · @dalgrack (1d) 99% 기부·8시간 수면·3만 달러 집 68년 거주 ♥42 [DgfNyYZk8yk] · @detached_retsina (1d) 96세 마지막 인터뷰 경고 ♥30 [DghDboLpWgx] · @quotecatalog ♥12 [DghC0uMHA_7].")
body("재관측: @horangib (15h) 1958년 3만 1,500달러 집 서사 반박 ♥2 [DggZIMBEnVt] · @ajbadiolaofficial 마지막 메시지·66조 달러 기부 ♥2 [DghUzOtE6Nb] · @41og4 ♥1 [DggR1kvmE77] · @windhope (40m) 워렌버핏 태그 게시물 [Dgh9VpNEwtx]. 일본어 원문 게시물 위주(한국어 추모 혼재) 한계 지속.")
y -= 6
sec("영국")
body("Manchester United (태그, 멤버 20.7K): 런 신규 최고 @fabriziorom (1d) ♥2.7K [DgdkvbdCGz6] · 같은 계정 12/2 20:36 UK 기준 20위(최하위) 표 ♥688 [Dgdbc8cCP49] — https://www.threads.com/@fabriziorom/post/DgdkvbdCGz6 · @kevonstage (21h) '강등되면 새 팀 골라도 되나' 유머 ♥258·댓139 [Dgfq_LGGOdX] · @danielinnisscomedy (1d) 크리스마스 놀이판 유머 ♥101 [Dgex1LVlO1Z] · @anning_cletus (19h) 공격진 비판 ♥92 [Dgf8E2EEcZB].")
body("추가 관측: @ryanair (2h) ♥53 · @cepeblack (1d) ♥45 · @benfosters (1d) 뉴캐슬 카운터 실점 비꼼 ♥24 [DgdcgmsgLpp] · @yoricks82 (1d) U21 스트라이커·세스코 부상 언급 ♥20 [DgdfdF_Dcqm] · @goal (52m) 루니 I'm a Celebrity 무관심 ♥14 [Dgh8BLpCKzu] · @partuwr (16h) '리그 거꾸로 보면 유나이티드 2위' 유머 ♥11 [DggSJtjgHa9].")
body("21시 대조: 21시 UK 최고 관측값과 비교해 @fabriziorom 2건이 Top으로 부상 — 맨유 부진·강등 논의 확산(패배 후 최하위 언급 증가).")
y -= 6
sec("독일")
body("Bayern München: 이번 런 신규 확보 실패 — 스크롤 중 미디어 로딩 실패로 게시물 기록 미확보. 03시 런에서 재확보 예정.")
body("구 참고: @efawohoben_ (3d) 맨유-바이엘른 카운트다운 그래픽 ♥805 [DgWOaS7jbsK]는 12/4 하루 종일 검색 Top 유지.")
y -= 6
sec("이탈리아 (추가국 유지)")
body("Serie A: 신규 최고 없음. @juvenewslive 스팔레티·콜로 무아니·맥케니 관련 정리 [Dgh6koCCPaV] · @live2sport_tips 볼로냐-로마 승부예측(배당 1.85→1.73) [DghHPpTkTAp] · @sunderlandfan433 [Dgh7gkwCB-i] · @winwithwood [Dgh5YS3iFES] — 좋아요 수 화면 기록 미보존.")
body("판정: 2연속 런 신규 최고 부재 — 다음 런에서 경기 일정(주말 라운드) 반영해 추가국 재평가.")
y -= 6
sec("판정")
body("① 이번 런 신규 최고는 @fabriziorom 맨유 연패 ♥2.7K (21시 최고 @mama.on.a.mission777 ♥437 대비 상향) — 버핏 국면에서 맨유 강등 논의로 화제 이동. ② 버핏 별세(12/1) 국면은 12/4 전 런(8개)에 이어 이번 00시 런까지 한국·미국·일본 최상위 주제 유지, 다만 Top 게시물은 순환(21시 최고 2건 모두 미관측). ③ 미국에서는 연차서신 인용(@bobeunlimited ♥2.5K, 상승)과 부고·유머가 공존. ④ 일본은 96세 마지막 인터뷰·추모 포맷으로 신규 최고 확보(@jaken__seaside ♥59). ⑤ 독일은 이번 런 기록 실패로 03시 재확보, 이탈리아는 2연속 신규 최고 부재로 재평가 예정.")
c.save()
import os
print("pdf done", os.path.getsize("/workspace/AI_idea/cowork/threads_trend/threads_trend_2026-12-05_00시_검증.pdf"))
