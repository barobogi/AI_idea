# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/workspace/threads_trend")
from _rows15 import R, COUNTRIES
from collections import Counter
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

pdfmetrics.registerFont(TTFont("NanumB", "/workspace/.fonts/NanumGothic-Bold.ttf"))
pdfmetrics.registerFont(TTFont("NanumR", "/workspace/.fonts/NanumGothic-Regular.ttf"))
try:
    pdfmetrics.registerFont(UnicodeCIDFont("HeiseiMin-W3"))
    JP_OK = True
except Exception:
    JP_OK = False

import re
CJK = re.compile(r"[\u2E80-\u9FFF\u3040-\u30FF\uFF00-\uFFEF]")
def fname(s):
    return "HeiseiMin-W3" if (JP_OK and CJK.search(s or "")) else "NanumR"

verdict = Counter(r[7] for r in R)
per_c = {c: Counter(r[7] for r in R if r[1] == c) for c in COUNTRIES}

doc_path = "/workspace/threads_trend/threads_trend_2026-12-14_15시_검증.pdf"
doc = BaseDocTemplate(doc_path, pagesize=A4,
                      leftMargin=36, rightMargin=36, topMargin=48, bottomMargin=40,
                      title="Threads 인기글 판독 검증 2026-12-14 15시", author="Fo (wajo.ai)")

def header_footer(canvas, d):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#132035"))
    canvas.rect(0, A4[1]-64, A4[0], 64, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("NanumB", 14)
    canvas.drawString(36, A4[1]-40, "Threads 인기글 판독 검증 · 2026-12-14 (월) 15시 런")
    canvas.setFont("NanumR", 9)
    canvas.drawRightString(A4[0]-36, A4[1]-40, "검색 15 · 판독 %d건" % len(R))
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.setFont("NanumR", 8)
    canvas.drawString(36, 24, "수집: 브라우저 실측 (threads.com 검색 Top 탭) · 판정: 정상/구형/엉둥/낮음")
    canvas.drawRightString(A4[0]-36, 24, "%d 페이지" % canvas.getPageNumber())
    canvas.restoreState()

frame = Frame(36, 40, A4[0]-72, A4[1]-112, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=header_footer)])

story = []
h1 = ParagraphStyle("h1", fontName="NanumB", fontSize=20, leading=26, spaceAfter=10)
h2 = ParagraphStyle("h2", fontName="NanumB", fontSize=14, leading=18, spaceBefore=10, spaceAfter=6)
p = ParagraphStyle("p", fontName="NanumR", fontSize=10, leading=15)
small = ParagraphStyle("s", fontName="NanumR", fontSize=8, leading=11)

story.append(Paragraph("Threads 인기글 판독 검증 보고서", h1))
story.append(Paragraph("2026-12-14 (월) 15시 런 · 수집 15:10~15:37 KST · 이탈리아 신규 편입(15 검색)", p))
story.append(Spacer(1, 10))

story.append(Paragraph("판독 요약", h2))
rows_sum = [["구분", "건수", "내용"],
            ["총 판독", str(len(R)), "15개 검색(한국6·미국2·일본2·영국2·독일2·이탈리아1)"],
            ["정상", str(verdict["정상"]), "주제 대조·최신(24시간 내) 게시물"],
            ["구형", str(verdict["구형"]), "1일 이전 게시물"],
            ["엉둥", str(verdict["엉둥"]), "다의어 낚시·무관 매칭"],
            ["낮음", str(verdict["낮음"]), "참여(좋아요·댓글) 낮은 게시물"]]
for c in COUNTRIES:
    rows_sum.append([c, str(len([r for r in R if r[1] == c])),
                     "정상 %d · 구형 %d · 엉둥 %d · 낮음 %d" % (per_c[c]["정상"], per_c[c]["구형"], per_c[c]["엉둥"], per_c[c]["낮음"])])
t = Table(rows_sum, colWidths=[70, 50, 380])
t.setStyle(TableStyle([
    ("FONTNAME", (0,0), (-1,0), "NanumB"), ("FONTNAME", (0,1), (-1,-1), "NanumR"),
    ("FONTSIZE", (0,0), (-1,-1), 9), ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#132035")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#bbbbbb")),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f2f5fa")]),
    ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3)]))
story.append(t)
story.append(Spacer(1, 10))

story.append(Paragraph("국가·검색어별 판독표", h2))
tbl = [["검색어","국가","계정","시간","좋아요","댓글","판정","요약/내용"]]
for (s,c,u,pid,age,l,cm,v,note) in R:
    txt = (note or "")
    if len(txt) > 90: txt = txt[:90] + "…"
    tbl.append([s, c, u, age, l or "-", cm or "-", v, txt])
data = [[Paragraph(x, ParagraphStyle("th", fontName="NanumB", fontSize=7.5, leading=9, textColor=colors.white)) for x in tbl[0]]]
for row in tbl[1:]:
    cells = [Paragraph(str(x), ParagraphStyle("c%d" % i, fontName=fname(str(x)), fontSize=7, leading=9)) for i, x in enumerate(row)]
    data.append(cells)
t2 = Table(data, colWidths=[52, 30, 62, 30, 28, 20, 24, 254], repeatRows=1)
t2.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#132035")),
    ("GRID", (0,0), (-1,-1), 0.3, colors.HexColor("#cccccc")),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f2f5fa")]),
    ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2),
    ("VALIGN", (0,0), (-1,-1), "TOP")]))
story.append(t2)

doc.build(story)
import os
print(doc_path, os.path.getsize(doc_path), "bytes")
