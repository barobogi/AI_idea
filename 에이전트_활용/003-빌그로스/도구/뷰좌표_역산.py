#!/usr/bin/env python3
"""런112 — --draw 원도면 뷰별 좌표 역산 일반화 모듈.
뷰 라벨(FRONT (X-Z) 등) 위치로 4분면을 정하고, TOP 사분면 엔드포인트에 RANSAC 원 피팅으로
뷰 중심·스케일(px/mm)을 구한 뒤, 파싱 치수(외경/보어/PCD/볼트홀)로 정합 검증한다."""
import re, math, random, sys, json

def load(svg_path):
    s = open(svg_path).read()
    segs = []
    for m in re.finditer(r'<line\s+([^>]*?)/?>', s):
        g = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
        try: segs.append((float(g['x1']), float(g['y1']), float(g['x2']), float(g['y2'])))
        except: pass
    texts = []
    for m in re.finditer(r'<text([^>]*)>([^<]*)</text>', s):
        a, t = m.groups()
        x = float(re.search(r'x="([\d.]+)"', a).group(1)); y = float(re.search(r'y="([\d.]+)"', a).group(1))
        texts.append((x, y, t.strip()))
    return segs, texts

def quadrants(texts):
    lab = {}
    for x, y, t in texts:
        for k in ('FRONT (X-Z)', 'RIGHT (Y-Z)', 'TOP (X-Y)', 'ISOMETRIC 3/4'):
            if t.startswith(k): lab[k] = (x, y)
    rx = lab['RIGHT (Y-Z)'][0]; ty = lab['TOP (X-Y)'][1]
    return {'front': (0, rx, 0, ty), 'right': (rx, 9999, 0, ty),
            'top': (0, rx, ty, 9999), 'iso': (rx, 9999, ty, 9999)}

def endpoints_in(segs, box, inset=10):
    x0, x1, y0, y1 = box
    eps = []
    for x1_, y1_, x2_, y2_ in segs:
        for (x, y) in ((x1_, y1_), (x2_, y2_)):
            if x0+inset < x < x1-inset and y0+inset < y < y1-inset: eps.append((x, y))
    return eps

def ransac_circles(eps, iters=4000, tol=1.6, seed=7):
    random.seed(seed)
    out = []
    n = len(eps)
    for _ in range(iters):
        p = random.sample(eps, 3)
        (ax, ay), (bx, by), (cx, cy) = p
        d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
        if abs(d) < 1e-9: continue
        ux = ((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
        uy = ((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
        r = math.hypot(ax-ux, ay-uy)
        if not (5 < r < 400): continue
        cnt = sum(1 for (x, y) in eps if abs(math.hypot(x-ux, y-uy)-r) < tol)
        if cnt < 12: continue
        out.append((cnt, ux, uy, r))
    out.sort(reverse=True)
    dedup = []
    for cnt, ux, uy, r in out:
        if all(abs(r-r0) > 4 or math.hypot(ux-x0, uy-y0) > 12 for _, x0, y0, r0 in dedup):
            dedup.append((cnt, ux, uy, r))
        if len(dedup) >= 6: break
    return dedup

def verify(svg_path, expect):
    """expect: {'outer_d':mm, 'bore_d':mm, 'pcd_d':mm, 'holes':[(x,y)mm], 'hole_d':mm}"""
    segs, texts = load(svg_path)
    q = quadrants(texts)
    eps = endpoints_in(segs, q['top'])
    cands = ransac_circles(eps)
    res = {'file': svg_path, 'endpoints': len(eps), 'candidates': []}
    for cnt, ux, uy, r in cands:
        res['candidates'].append({'n': cnt, 'cx': round(ux,1), 'cy': round(uy,1), 'r_px': round(r,2)})
    # 최외경 후보: inlier 수 상위 원 중 반경 최대
    best = max(cands, key=lambda c: c[3])
    S = best[3] / (expect['outer_d']/2)
    res['scale_px_per_mm'] = round(S, 4)
    res['center'] = (round(best[1],1), round(best[2],1))
    checks = []
    sb = S*expect['bore_d']/2
    cb = [c for c in cands if abs(c[3]-sb) < 3]
    checks.append(('bore', bool(cb), round(sb,1)))
    sp = S*expect['pcd_d']/2
    npcd = sum(1 for (x, y) in eps if abs(math.hypot(x-best[1], y-best[2])-sp) < 2.5)
    checks.append(('pcd', npcd >= 16, npcd))
    for hx, hy in expect['holes']:
        px, py = best[1]+hx*S, best[2]-hy*S
        n = sum(1 for (x, y) in eps if math.hypot(x-px, y-py) < S*expect['hole_d']/2 + 2.5)
        checks.append((f'hole({hx:g},{hy:g})', n >= 8, n))
    res['checks'] = [(k, ok, v) for k, ok, v in checks]
    res['pass'] = all(ok for _, ok, _ in checks)
    return res

if __name__ == '__main__':
    r = verify(sys.argv[1], json.loads(sys.argv[2]))
    print(json.dumps(r, ensure_ascii=False, indent=1))

def view_scale_ortho(svg_path, view='front', W_mm=None, H_mm=None, anchor_x=286.8, anchor_y=226.4):
    """직교 뷰(FRONT/RIGHT) 스케일 자동 산출: 뷰 사분면 세그먼트에서
    앵커(x=286.8/y=226.4, 부품 무관 동일) 기준 좌우·상하 대칭 쌍(미러 페어)인
    세로선/가로선만 남기고, 최외곽 페어 = 부품 외곽 윤곽으로 삼아 스케산출.
    치수선·연장선은 대칭 쌍이 아니어서 자동 제외된다."""
    segs, texts = load(svg_path)
    q = quadrants(texts)
    box = q['front'] if view == 'front' else q['right']
    ax_ = anchor_x if view == 'front' else 866.8
    sub = [s_ for s_ in segs if box[0]+8 < s_[0] and s_[2] < box[1]-8 and box[2]+8 < s_[1] and s_[3] < box[3]-8]
    vert = [s_ for s_ in sub if abs(s_[0]-s_[2]) < 0.5]
    horz = [s_ for s_ in sub if abs(s_[1]-s_[3]) < 0.5]
    vx = sorted(set(round(s_[0], 1) for s_ in vert))
    hy = sorted(set(round(s_[1], 1) for s_ in horz))
    def mirror_pairs(vals, anchor):
        out = []
        for v in vals:
            m = round(2*anchor - v, 1)
            if any(abs(o - m) < 1.2 for o in vals if abs(o - v) > 1.0):
                out.append(v)
        return sorted(set(out))
    mvx = mirror_pairs(vx, ax_)
    mhy = mirror_pairs(hy, anchor_y)
    if not mvx or not mhy:
        return {'error': 'no mirror pairs'}
    wpx = mvx[-1] - mvx[0]; hpx = mhy[-1] - mhy[0]
    r = {'view': view, 'width_px': round(wpx,1), 'height_px': round(hpx,1),
         'outline_x': (mvx[0], mvx[-1]), 'outline_y': (mhy[0], mhy[-1])}
    if W_mm: r['scale_x'] = round(wpx / W_mm, 4)
    if H_mm: r['scale_y'] = round(hpx / H_mm, 4)
    if W_mm and H_mm: r['isotropic'] = abs(r['scale_x'] - r['scale_y']) < 0.05
    return r
