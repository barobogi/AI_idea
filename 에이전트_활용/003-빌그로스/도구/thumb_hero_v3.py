#!/usr/bin/env python3
"""런112 — a6 오버레이 도면 기반 크몽 썸네일 hero_v3 (1600x900)
--draw 원도면 세그먼트+오버레이 라벨을 그대로 렌더해 상단 타이틀 밴드와 우측 검증 패널을 얹는다."""
import re, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

font_manager.fontManager.addfont('/workspace/sculta_run/listing/NotoSansKR.ttf')
fam = font_manager.FontProperties(fname='/workspace/sculta_run/listing/NotoSansKR.ttf').get_name()
plt.rcParams['font.family'] = fam

svg = open('a6_blueprint.svg').read()
segs = []
for m in re.finditer(r'<line\s+([^>]*?)/?>', svg):
    g = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
    try: x1, y1, x2, y2 = float(g['x1']), float(g['y1']), float(g['x2']), float(g['y2'])
    except: continue
    c = g.get('stroke', '#0f172a'); da = g.get('stroke-dasharray', '')
    segs.append((x1, y1, x2, y2, c, da))
texts = []
for m in re.finditer(r'<text([^>]*)>([^<]*)</text>', svg):
    a, t = m.groups()
    x = float(re.search(r'x="([\d.]+)"', a).group(1)); y = float(re.search(r'y="([\d.]+)"', a).group(1))
    fs = float(re.search(r'font-size="([\d.]+)"', a).group(1)) if 'font-size' in a else 11
    fill = re.search(r'fill="([^"]*)"', a)
    texts.append((x, y, fs, fill.group(1) if fill else '#0f172a', t))

W, H = 1600, 900
fig = plt.figure(figsize=(16, 9), dpi=100)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
ax.add_patch(Rectangle((0, 0), W, H, fc='white', ec='none'))
# 타이틀 밴드
ax.add_patch(Rectangle((0, 0), W, 118, fc='#0f172a', ec='none'))
ax.text(40, 52, '3D 모델 → 치수 완비 도면 납품', color='white', fontsize=30, fontweight='bold', va='center')
ax.text(40, 92, 'sculta 파싱 + 실측 교차검증 · a6 플랜지 실측 예시', color='#93c5fd', fontsize=15, va='center')
# 원도면: 1200x900 → 축소 배치 (h=740 → s=0.822, w=987)
s = 740/900; ox, oy = 24, 148
def M(x, y): return ox + x*s, oy + y*s
for x1, y1, x2, y2, c, da in segs:
    a, b = M(x1, y1); cc, d = M(x2, y2)
    ls = (0, (3, 2)) if da else 'solid'
    ax.plot([a, cc], [b, d], color=c if c != '#0f172a' else '#1e293b', lw=0.9, ls=ls)
repl = {'PART: f': 'PART: a6 플랜지'}
for x, y, fs, fill, t in texts:
    t = repl.get(t, t)
    a, b = M(x, y)
    ax.text(a, b, t, fontsize=fs*s*1.15, color=fill, va='top')
# 오버레이(런111): PCD 점선원 + 리더 3본 — 같은 좌표계로 다시 계산
cx, cy, S = 286.8, 656.4, 6.5
def P(xmm, ymm): return M(cx + xmm*S, cy - ymm*S)
ax.add_patch(plt.Circle(P(0, 0), 20*S*s, fill=False, ec='#dc2626', lw=1.1, ls=(0, (6, 3))))
for (xmm, ymm), txt, (dx, dy) in (((0, 25), '외경 Ø50', (40, -28)), ((6, 0), '보어 Ø12 관통', (34, -34)), ((20, 0), '볼트홀 Ø5 ×6 · PCD 40', (26, 44))):
    a, b = P(xmm, ymm)
    ax.plot([a, a+dx], [b, b+dy], color='#dc2626', lw=0.9)
    ax.text(a+dx+3, b+dy, txt, color='#dc2626', fontsize=10.5)
# 우측 검증 패널
px0, pw = 1060, 516
ax.add_patch(Rectangle((px0, 148), pw, 740, fc='#f8fafc', ec='#e2e8f0'))
ax.text(px0+24, 190, '자동 검증 리포트', fontsize=17, fontweight='bold', color='#0f172a')
bullets = [
    '치수 5종 소스 파싱 + 메시 실측 교차',
    '외경 Ø50 · 보어 Ø12 · 볼트홀 Ø5 ×6',
    'PCD Ø40 · 두께 8 (단위 mm)',
    '볼트홀 좌표 정합 6/6 · PCD 원 확인',
    '해석 부피 13,772 mm³ · 겐스 7(관통 7)',
    '원도면 위 치수 오버레이 직접 병합',
]
for i, b in enumerate(bullets):
    ax.text(px0+24, 232+i*34, '· ' + b, fontsize=12.5, color='#334155')
ax.text(px0+24, 470, '납품 범위', fontsize=15, fontweight='bold', color='#0f172a')
for i, b in enumerate(['STL/STEP 소스 + 도면 SVG/PDF', '치수표 자동 생성 · 수정 1회 무료', '24~48시간 납품']):
    ax.text(px0+24, 508+i*30, '· ' + b, fontsize=12, color='#334155')
ax.text(24, 882, '예시 도면: a6 플랜지 · sculta --draw 원도면 + 자동 치수 주석 (런111 오버레이 병합본)', fontsize=10, color='#94a3b8')
fig.savefig('hero_v3.png', dpi=100)
print('hero_v3.png saved')
