# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import sys
sys.path.insert(0, "/workspace/threads_trend")
from _rows15 import R, COUNTRIES
from collections import Counter

FD = "/workspace/.fonts/"
fm.fontManager.addfont(FD + "NanumGothic-Regular.ttf")
fm.fontManager.addfont(FD + "NanumGothic-Bold.ttf")
fm.fontManager.addfont(FD + "NotoSansJP.ttf")
FREG = fm.FontProperties(family=["Noto Sans JP", "NanumGothic"])
FBOLD = fm.FontProperties(family=["Noto Sans JP", "NanumGothic"], weight="bold")
BG, HEADER, ACCENT = "#0b1220", "#132035", "#7fb2ff"
TXT, SUB = "#eaf2ff", "#8fa3c4"
def clean(s):
    return "".join(ch for ch in (s or "") if not (0x1F000 <= ord(ch) <= 0x1FAFF or 0x2600 <= ord(ch) <= 0x27BF)).strip()
def likes_n(s):
    s = (s or "").replace(",", "").replace("K", "000").strip()
    try: return int(s)
    except: return -1

W, H = 1080, 1080
verdict = Counter(r[7] for r in R)
per_c = {c: Counter(r[7] for r in R if r[1] == c) for c in COUNTRIES}
def top2(c):
    sub = [r for r in R if r[1] == c and r[2] and r[2] != "(일정판넬)"]
    sub.sort(key=lambda r: likes_n(r[5]), reverse=True)
    return sub[:2]
run_top = sorted([r for r in R if r[2] and r[2] != "(일정판넬)"], key=lambda r: likes_n(r[5]), reverse=True)[0]

fig = plt.figure(figsize=(W/100, H/100))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
fig.patch.set_facecolor(BG)

ax.add_patch(plt.Rectangle((0, H-250), W, 250, color=HEADER))
ax.text(60, H-95, "Threads 인기글 브리핑", fontproperties=FBOLD, fontsize=44, color=TXT, va="center")
ax.text(60, H-165, "2026-12-14 (월) 15시 카드 · 이탈리아 신규 편입", fontproperties=FREG, fontsize=22, color=ACCENT, va="center")
ax.text(W-60, H-95, "15 검색", fontproperties=FBOLD, fontsize=22, color=TXT, va="center", ha="right")
ax.text(W-60, H-165, "브라우저 실측", fontproperties=FREG, fontsize=18, color=SUB, va="center", ha="right")

y = H - 320
ax.text(60, y, "판독 %d건  ·  정상 %d · 구형 %d · 엉둥 %d · 낮음 %d" % (len(R), verdict["정상"], verdict["구형"], verdict["엉둥"], verdict["낮음"]), fontproperties=FBOLD, fontsize=25, color=TXT, va="center")
y -= 44
ax.text(60, y, "국가별  " + " · ".join("%s %d" % (c, sum(per_c[c].values())) for c in COUNTRIES), fontproperties=FREG, fontsize=19, color=SUB, va="center")

# 런 Top
y0 = y - 70
ax.add_patch(plt.Rectangle((60, y0-120), W-120, 130, color=HEADER, alpha=0.9, lw=0))
ax.text(84, y0-10, "런 Top", fontproperties=FBOLD, fontsize=18, color=ACCENT, va="center")
ax.text(84, y0-44, "@%s  ♥%s%s" % (run_top[2], run_top[5], (" · 댓"+run_top[6]) if run_top[6] not in ("-","") else ""), fontproperties=FBOLD, fontsize=24, color=TXT, va="center")
ax.text(84, y0-84, clean(run_top[8] or run_top[0])[:46] + (" (%s)" % run_top[4]), fontproperties=FREG, fontsize=17, color=SUB, va="center")

# 국가별 Top: compact flat list, 6 rows x 54px
y = y0 - 168
ax.text(60, y, "국가별 Top", fontproperties=FBOLD, fontsize=18, color=ACCENT, va="center")
y -= 36
for c in COUNTRIES:
    tops = top2(c)
    (s,co,u,pid,t,l,cm,v,note) = tops[0]
    second = tops[1] if len(tops) > 1 else None
    lstr = ("♥"+l) if l not in ("-","") else "-"
    extra = ""
    if second and second[5] not in ("-",""):
        extra = "  ·  @%s ♥%s" % (second[2], second[5])
    ax.text(90, y, "%s %d건" % (c, sum(per_c[c].values())), fontproperties=FBOLD, fontsize=19, color=TXT, va="center")
    ax.text(330, y, "@"+u, fontproperties=FBOLD, fontsize=17, color=ACCENT, va="center")
    ax.text(W-84, y, lstr + extra, fontproperties=FBOLD, fontsize=15, color=TXT, va="center", ha="right")
    ax.text(330, y-24, clean(note or s)[:52], fontproperties=FREG, fontsize=14, color=SUB, va="center")
    y -= 56

ax.add_patch(plt.Rectangle((0,0), W, 110, color=HEADER))
ax.text(60, 70, "수집 15:10~15:37 KST · 판독 표 기준 요약", fontproperties=FREG, fontsize=16, color=SUB, va="center")
ax.text(60, 34, "검증 PDF + CSV 첨부 · PR은 이메일 본문 확인", fontproperties=FREG, fontsize=16, color=SUB, va="center")

out = "/workspace/threads_trend/threads_card_2026-12-14_15.png"
fig.savefig(out, dpi=100, facecolor=BG)
print(out)
