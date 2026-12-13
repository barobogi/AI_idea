# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import sys
sys.path.insert(0, "/workspace/threads_trend")
from _rows03 import R, COUNTRIES
from collections import Counter

FD = "/workspace/.fonts/"
reg = fm.FontProperties(fname=FD + "NanumGothic-Regular.ttf")
bold = fm.FontProperties(fname=FD + "NanumGothic-Bold.ttf")
jp = fm.FontProperties(fname=FD + "NotoSansJP.ttf")

BG, HEADER, ACCENT = "#0b1220", "#132035", "#7fb2ff"
def is_cjk(s):
    return any(0x2E80 <= ord(ch) <= 0x9FFF for ch in s)

def freg(s):  # regular font, CJK-aware
    return jp if is_cjk(s) else reg

def fbold(s):
    return jp if is_cjk(s) else bold

TXT, SUB = "#eaf2ff", "#8fa3c4"
GOOD, OLD, OFF, LOW = "#7fd8a0", "#f2b56b", "#e08a8a", "#5f738f"
VC = {"정상": GOOD, "구형": OLD, "엉둥": OFF, "낮음": LOW}

verdict = Counter(r[7] for r in R)
per_c = {c: len([r for r in R if r[1] == c]) for c in COUNTRIES}

# top 정상 per country (likes desc, numeric only)
def likes_n(s):
    s = (s or "").replace(",", "").replace("♥", "").strip()
    try: return int(s)
    except: return -1

tops = {}
for c in COUNTRIES:
    sub = [r for r in R if r[1] == c and r[7] == "정상"]
    sub.sort(key=lambda r: likes_n(r[5]), reverse=True)
    tops[c] = sub[:2]

W, H = 1080, 1900
fig = plt.figure(figsize=(W/100, H/100), dpi=100)
fig.patch.set_facecolor(BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")

# header
ax.add_patch(plt.Rectangle((0, H-250), W, 250, color=HEADER))
ax.text(60, H-95, "Threads 인기글 브리핑", fontproperties=bold, fontsize=44, color=TXT, va="center")
ax.text(60, H-165, "2026-12-14 (월) 03시 카드 · 이탈리아 신규 편입", fontproperties=reg, fontsize=22, color=ACCENT, va="center")
ax.text(W-60, H-95, "16 검색", fontproperties=bold, fontsize=22, color=TXT, va="center", ha="right")
ax.text(W-60, H-165, "브라우저 실측", fontproperties=reg, fontsize=18, color=SUB, va="center", ha="right")

y = H - 320
ax.text(60, y, "판독 218건  ·  정상 48 · 구형 47 · 엉둥 13 · 낮음 110", fontproperties=bold, fontsize=26, color=TXT, va="center")
y -= 46
ax.text(60, y, "국가별  한국 95 · 미국 29 · 일본 36 · 영국 20 · 독일 23 · 이탈리아 15", fontproperties=reg, fontsize=20, color=SUB, va="center")
y -= 80

# run top
ax.add_patch(plt.Rectangle((60, y-140), W-120, 150, color=HEADER, alpha=0.9, lw=0))
ax.text(84, y-30, "런 Top", fontproperties=bold, fontsize=20, color=ACCENT, va="center")
ax.text(84, y-70, "@depressedswiftie  ♥1.7K · 댓129", fontproperties=bold, fontsize=26, color=TXT, va="center")
ax.text(84, y-112, "Meloni: F1 드라이버 논란 총정리 (1d)", fontproperties=reg, fontsize=19, color=SUB, va="center")
y -= 190

# country panels
panel_h = (y - 210) / len(COUNTRIES)
for c in COUNTRIES:
    top = panel_h
    ax.add_patch(plt.Rectangle((60, y-panel_h+18), W-120, panel_h-38, color="#101b2e", lw=0))
    ax.add_patch(plt.Rectangle((60, y-panel_h+18), 8, panel_h-38, color=ACCENT, lw=0))
    ax.text(90, y-42, c, fontproperties=bold, fontsize=25, color=TXT, va="center")
    ax.text(90 + 30*len(c) + 40, y-44, "%d건 판독" % per_c[c], fontproperties=reg, fontsize=17, color=SUB, va="center")
    ty = y - 88
    for (s,co,u,pid,t,l,cm,v,note) in tops[c]:
        if not u: continue
        ax.text(90, ty, "@" + u, fontproperties=fbold("@" + u), fontsize=19, color=ACCENT, va="center")
        eng = ("♥" + l if l else "♥0") + (" · 댓" + cm if cm else "")
        ax.text(W-84, ty, eng, fontproperties=bold, fontsize=17, color=TXT, va="center", ha="right")
        ax.text(90, ty-30, (note or s)[:44], fontproperties=freg(note or s), fontsize=16, color=SUB, va="center")
        ty -= 68
    y -= panel_h

# footer
ax.add_patch(plt.Rectangle((0, 0), W, 150, color=HEADER))
ax.text(60, 92, "수집 03:15~03:31 KST · 판독 표 기준 요약", fontproperties=reg, fontsize=17, color=SUB, va="center")
ax.text(60, 52, "검증 PDF + CSV 첨부 · PR은 이메일 본문 확인", fontproperties=reg, fontsize=17, color=SUB, va="center")

out = "/workspace/threads_trend/threads_card_2026-12-14_03.png"
fig.savefig(out, dpi=100, facecolor=BG)
print(out)
