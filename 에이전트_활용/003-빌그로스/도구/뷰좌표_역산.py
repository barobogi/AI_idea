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
    # 런126: rect/circle 요소 렌더러(런110 도면주석_svg) 지원 — stroke="black" 실루엣만.
    for m in re.finditer(r'<rect\s+([^>]*?)/?>', s):
        g = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
        if g.get('stroke') != 'black': continue
        try:
            x, y, w, h = float(g['x']), float(g['y']), float(g['width']), float(g['height'])
        except: continue
        segs += [(x, y, x+w, y), (x+w, y, x+w, y+h), (x, y+h, x+w, y+h), (x, y, x, y+h)]
    for m in re.finditer(r'<circle\s+([^>]*?)/?>', s):
        g = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
        if g.get('stroke') != 'black': continue
        try: cx, cy, r = float(g['cx']), float(g['cy']), float(g['r'])
        except: continue
        n = 36
        pts = [(cx + r*math.cos(2*math.pi*i/n), cy + r*math.sin(2*math.pi*i/n)) for i in range(n)]
        segs += [(pts[i][0], pts[i][1], pts[(i+1) % n][0], pts[(i+1) % n][1]) for i in range(n)]
    texts = []
    for m in re.finditer(r'<text([^>]*)>([^<]*)</text>', s):
        a, t = m.groups()
        x = float(re.search(r'x="([\d.]+)"', a).group(1)); y = float(re.search(r'y="([\d.]+)"', a).group(1))
        texts.append((x, y, t.strip()))
    return segs, texts

SEM_LABELS = {'FRONT (X-Z)': 'front', '정면도': 'front', 'RIGHT (Y-Z)': 'right',
              'TOP (X-Y)': 'top', '평면도': 'top'}

def quadrants(texts):
    """런126 일반화: 영문 4라벨(FRONT/RIGHT/TOP/ISO)은 기존 4분할, 한글 2뷰(평면도·정면도)나
    라벨 일부만 있는 도면은 라벨 좌표로 분할선을 추정하고 없는 뷰는 None을 돌려준다."""
    lab = {}
    for x, y, t in texts:
        for k, v in SEM_LABELS.items():
            if t.startswith(k) and v not in lab:
                lab[v] = (x, y)
    if 'front' in lab and 'right' in lab and 'top' in lab:
        rx = lab['right'][0]; ty = lab['top'][1]
        return {'front': (0, rx, 0, ty), 'right': (rx, 9999, 0, ty),
                'top': (0, rx, ty, 9999), 'iso': (rx, 9999, ty, 9999)}
    out = {'front': None, 'right': None, 'top': None, 'iso': None}
    if 'front' in lab and 'top' in lab:
        rx = lab['front'][0] - 30
        out['front'] = (rx, 9999, 0, 9999)
        out['top'] = (0, rx, 0, 9999)
    elif 'top' in lab:
        out['top'] = (0, 9999, 0, 9999)
    elif 'front' in lab:
        out['front'] = (0, 9999, 0, 9999)
    return out

def endpoints_in(segs, box, inset=10):
    x0, x1, y0, y1 = box
    eps = []
    for x1_, y1_, x2_, y2_ in segs:
        for (x, y) in ((x1_, y1_), (x2_, y2_)):
            if x0+inset < x < x1-inset and y0+inset < y < y1-inset: eps.append((x, y))
    return eps

def ransac_circles(eps, iters=4000, tol=1.6, seed=7):
    random.seed(seed)
    seen = set(); ueps = []  # 런121: 세그먼트 엔드포인트 중복 제거(공유 정점 2중 카운트·리더 1점 왜곡)
    for (x, y) in eps:
        k = (round(x, 1), round(y, 1))
        if k not in seen:
            seen.add(k); ueps.append((x, y))
    eps = ueps
    out = []
    n = len(eps)
    if n < 3: return []  # 런119: 원 후보 부족 시 크래시 대신 빈 결과(폴백 체인 유지)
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

VIEWS = {'front': ('front', 286.8, 226.4), 'right': ('right', 866.8, 226.4), 'top': ('top', 286.8, 656.4)}
"""뷰 표준(런116 확정): 뷰마다 사분면 키·중심 앵커가 정해져 있다.
매핑(t12 세그먼트 실측, 런115): x = cx + u·S, y = cy − v·S (RIGHT·TOP 반전 없음, 3뷰 bbox 중심 정렬).
원형 부품 TOP은 미러 페어가 없으므로 RANSAC 원 피팅으로 폴백한다."""

def view_scale_ortho(svg_path, view='front', W_mm=None, H_mm=None, D_mm=None, anchor_x=None, anchor_y=None):
    """직교 뷰(FRONT/RIGHT/TOP) 스케일 자동 산출: 뷰 사분면 세그먼트에서
    뷰 중심 앵커(VIEWS) 기준 좌우·상하 대칭 쌍(미러 페어)인 세로선/가로선만 남기고,
    최외곽 페어 = 부품 외곽 윤곽으로 삼아 스케일을 산출한다.
    치수선·연장선은 대칭 쌍이 아니어서 자동 제외된다.
    미러 페어가 없으면(원형 실루엣) RANSAC 원 피팅으로 폴백(D_mm 필요)."""
    segs, texts = load(svg_path)
    q = quadrants(texts)
    key, cx0, cy0 = VIEWS.get(view, ('front', 286.8, 226.4))
    ax_ = anchor_x if anchor_x is not None else cx0
    ay_ = anchor_y if anchor_y is not None else cy0
    box = q.get(key)
    if box is None:
        return {'view': view, 'absent': True}
    sub = [s_ for s_ in segs if box[0]+8 < s_[0] and s_[2] < box[1]-8 and box[2]+8 < s_[1] and s_[3] < box[3]-8]
    if not sub:
        return {'view': view, 'absent': True, 'reason': 'no segments'}
    if not any(t.strip().startswith('RIGHT (Y-Z)') for _, _, t in texts):
        # 런126: 벤치2 4라벨 레이아웃이 아닌 도면 — 앵커를 미러 페어 수 최대 후보로 탐색
        vx_all = sorted(set(round(s_[0], 1) for s_ in sub if abs(s_[0]-s_[2]) < 0.5))
        hy_all = sorted(set(round(s_[1], 1) for s_ in sub if abs(s_[1]-s_[3]) < 0.5))
        def _pc(vals, a):
            return sum(1 for v in vals if any(abs(o-(2*a-v)) < 1.2 for o in vals if abs(o-v) > 1.0))
        # 후보: 선 좌표 + 좌표 쌍의 중점(2선 실루엣 rect의 대칭축은 중점에 있음)
        cx_ = sorted(set(vx_all) | {(a+b)/2 for i, a in enumerate(vx_all) for b in vx_all[i+1:]})
        cy_ = sorted(set(hy_all) | {(a+b)/2 for i, a in enumerate(hy_all) for b in hy_all[i+1:]})
        best = None
        for ax in cx_:
            for ay in cy_:
                sc = _pc(vx_all, ax) + _pc(hy_all, ay)
                if best is None or sc > best[0]:
                    best = (sc, ax, ay)
        if best:
            ax_, ay_ = best[1], best[2]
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
    mhy = mirror_pairs(hy, ay_)
    # 원형 실루엣(D_mm 지정)은 미러 페어가 내부 원호의 접선 세그먼트를 잡을 수 있어
    # RANSAC 원 피팅을 우선한다(런116 회귀에서 확인).
    if D_mm is not None:
        eps = endpoints_in(segs, box)
        cands = ransac_circles(eps)
        if cands:
            best = max(cands, key=lambda c: c[3])
            # 런121: 3점 RANSAC 후보를 인라이어로 정밀화(중심=질심, 반경=평균거리 — 대칭 원에서 정확해)
            inl = [(x, y) for (x, y) in eps if abs(math.hypot(x-best[1], y-best[2])-best[3]) < 1.6]
            if len(inl) >= 3:
                bx = sum(p[0] for p in inl)/len(inl); by = sum(p[1] for p in inl)/len(inl)
                br = sum(math.hypot(p[0]-bx, p[1]-by) for p in inl)/len(inl)
                best = (best[0], bx, by, br)
            return {'view': view, 'method': 'ransac_circle',
                    'center': (round(best[1],1), round(best[2],1)),
                    'radius_px': round(best[3],2),
                    'scale': round(best[3] / (D_mm/2), 4)}
    r = {'view': view, 'method': 'mirror_pairs'}
    if mvx and mhy:
        wpx = mvx[-1] - mvx[0]; hpx = mhy[-1] - mhy[0]
        r.update({'width_px': round(wpx,1), 'height_px': round(hpx,1),
                  'outline_x': (mvx[0], mvx[-1]), 'outline_y': (mhy[0], mhy[-1]),
                  'center': (round((mvx[0]+mvx[-1])/2,1), round((mhy[0]+mhy[-1])/2,1))})
        if W_mm: r['scale_x'] = round(wpx / W_mm, 4)
        if H_mm: r['scale_y'] = round(hpx / H_mm, 4)
        if W_mm and H_mm: r['isotropic'] = abs(r['scale_x'] - r['scale_y']) < 0.05
        return r
    # 폴백: 원형 실루엣(원형 부품 TOP 등) — RANSAC 원 피팅
    eps = endpoints_in(segs, box)
    cands = ransac_circles(eps)
    if not cands:
        return {'view': view, 'method': 'none', 'error': 'no mirror pairs, no circle'}
    best = max(cands, key=lambda c: c[3])
    r.update({'method': 'ransac_circle', 'center': (round(best[1],1), round(best[2],1)),
              'radius_px': round(best[3],2)})
    if D_mm: r['scale'] = round(best[3] / (D_mm/2), 4)
    return r
