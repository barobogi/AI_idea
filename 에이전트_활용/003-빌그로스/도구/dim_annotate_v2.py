#!/usr/bin/env python3
"""런109 — 치수 주석 자동화 일반화 실험 (공정 v0.3.6 후속 1단계 판정)
13개 벤치 부품(bench t01~t12 + a6 플랜지) 소스 파싱 → 치수 라벨 자동 추출.
검증 게이트(3중): ① 파싱 모델 bbox vs sculta inspect --json 실측 bbox
② 해석 부피 vs 실측 부피 ③ 홀(보어·볼트홀) 인식 대조 vs sculta 기하 분류.
기하 모델: box=center 앵커, cyl/pipe=base 앵커(align_z0)·at=center, 기본 다각형 segs=32(내접).
"""
import re, math, subprocess, json

def P(n): return n/2*math.sin(2*math.pi/n)
DEF_N = 32
def nums(s): return [float(x) for x in re.findall(r'-?\d+\.?\d*(?:[eE]-?\d+)?', s)]

def split_chain(s):
    parts, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(': depth += 1
        elif ch == ')': depth -= 1
        if ch == '|' and depth == 0: parts.append(cur.strip()); cur = ''
        else: cur += ch
    if cur.strip(): parts.append(cur.strip())
    return parts

def call(tok):
    m = re.match(r'(\w+)\s*\((.*)\)\s*$', tok.strip().rstrip(', ').strip(), re.S)
    return (m.group(1), m.group(2)) if m else None

def parse_part(src):
    dims, notes = [], []
    vars_, last_var = {}, None
    shell_t = None; unit = 'm'
    mu = re.search(r'units\("(\w+)"\)', src)
    if mu: unit = mu.group(1)
    scale = 1000.0 if unit == 'm' else 1.0

    def mk(kind, args, role):
        it = dict(role=role, kind=kind, pos=[0.,0.,0.], segs=DEF_N, bolts=None, anchor='base', holes=None)
        if kind == 'box':
            it['params'] = tuple(nums(args)[:3]); it['anchor'] = 'center'
        elif kind == 'cyl':
            v = nums(args); it['params'] = (v[0], v[1])
            ms = re.search(r'segs\s*=\s*(\d+)', args)
            if ms: it['segs'] = int(ms.group(1))
        elif kind == 'pipe':
            it['params'] = (float(re.search(r'ro\s*=\s*([\d.]+)', args).group(1)),
                            float(re.search(r'ri\s*=\s*([\d.]+)', args).group(1)),
                            float(re.search(r'h\s*=\s*([\d.]+)', args).group(1)))
        elif kind == 'gear':
            v = nums(args)
            it['params'] = (int(v[0]), float(re.search(r'm\s*=\s*([\d.]+)', args).group(1)),
                            float(re.search(r'h\s*=\s*([\d.]+)', args).group(1)),
                            float(re.search(r'bore\s*=\s*([\d.]+)', args).group(1)))
        return it

    def apply_transforms(it, toks):
        for t2 in toks:
            c2 = call(t2)
            if not c2: continue
            n2, a2 = c2
            if n2 == 'align_z0': it['pos'][2] = nums(a2)[0]
            elif n2 in ('translate', 'move'):
                d3 = nums(a2)[:3]; it['pos'] = [it['pos'][0]+d3[0], it['pos'][1]+d3[1], it['pos'][2]+d3[2]]
            elif n2 == 'radial':
                it['bolts'] = (int(nums(a2)[0]), float(re.search(r'r\s*=\s*([\d.]+)', a2).group(1)))

    for line in src.splitlines():
        line = line.strip()
        if not line or line.startswith('units') or '=' not in line: continue
        var, rhs = [x.strip() for x in line.split('=', 1)]
        new = []
        for tok in split_chain(rhs):
            c = call(tok)
            if c is None:
                new += [dict(x) for x in vars_.get(tok.strip(), [])]
                continue
            name, args = c
            if name in ('box', 'cyl', 'pipe', 'gear'):
                new.append(mk(name, args, 'body'))
            elif name in ('add', 'cut'):
                at = re.search(r'at\s*=\s*\(([^)]*)\)', args)
                main = args[:at.start()] if at else args
                sub = split_chain(main)
                first = call(sub[0])
                if first is None:                    # 변수 참조 (add(boss) 등)
                    for src_it in vars_.get(sub[0].strip(), []):
                        it2 = dict(src_it); it2['role'] = name
                        new.append(it2)
                    continue
                it = mk(first[0], first[1], name)
                apply_transforms(it, sub[1:])
                if at:
                    it['pos'] = nums(at.group(1))[:3]; it['anchor'] = 'center'
                new.append(it)
            elif name == 'align_z0':
                if new: new[-1]['pos'][2] = nums(args)[0]
            elif name in ('translate', 'move'):
                if new:
                    d3 = nums(args)[:3]
                    new[-1]['pos'] = [new[-1]['pos'][0]+d3[0], new[-1]['pos'][1]+d3[1], new[-1]['pos'][2]+d3[2]]
            elif name == 'radial':
                if new: new[-1]['bolts'] = (int(nums(args)[0]), float(re.search(r'r\s*=\s*([\d.]+)', args).group(1)))
            elif name == 'shell':
                shell_t = nums(args)[0]
        vars_[var] = new; last_var = var
    items = vars_.get(last_var, [])

    pos_items = [i for i in items if i['role'] != 'cut']
    neg_items = [i for i in items if i['role'] == 'cut']

    # 홀 중심 목록 확정: radial → 각도 균등 배치, 비-radial 동패턴 3개 이상 → 볼트 그룹화
    for it in neg_items:
        if it['kind'] != 'cyl': continue
        if it['bolts']:
            n, R = it['bolts']
            it['holes'] = [(it['pos'][0]+R*math.cos(2*math.pi*k/n), it['pos'][1]+R*math.sin(2*math.pi*k/n)) for k in range(n)]
    used = [False]*len(neg_items)
    for i, it in enumerate(neg_items):
        if used[i] or it['kind'] != 'cyl' or it['holes']: continue
        rad = math.hypot(it['pos'][0], it['pos'][1])
        if rad < 1e-12: continue
        mem = [i]
        for j in range(i+1, len(neg_items)):
            it2 = neg_items[j]
            if used[j] or it2['kind'] != 'cyl' or it2['holes']: continue
            if abs(it2['params'][0]-it['params'][0]) < 1e-9 and abs(math.hypot(it2['pos'][0], it2['pos'][1])-rad) < 1e-3:
                mem.append(j)
        if len(mem) >= 3:
            for k, j in enumerate(mem):
                neg_items[j]['holes'] = [(neg_items[j]['pos'][0], neg_items[j]['pos'][1])]
                neg_items[j]['bolt_group'] = (len(mem), rad)
                neg_items[j]['leader'] = (k == 0)
                used[j] = True

    def span(it):
        k, p, pos = it['kind'], it['params'], it['pos']
        if k == 'box':
            w, d, h = p
            return (pos[0]-w/2, pos[0]+w/2, pos[1]-d/2, pos[1]+d/2, pos[2]-h/2, pos[2]+h/2), w*d*h
        if k == 'pipe':
            ro, ri, h = p
            return (pos[0]-ro, pos[0]+ro, pos[1]-ro, pos[1]+ro, pos[2], pos[2]+h), P(DEF_N)*(ro*ro-ri*ri)*h
        if k == 'cyl':
            r, h = p
            z0 = pos[2] if it['anchor'] == 'base' else pos[2]-h/2
            return (pos[0]-r, pos[0]+r, pos[1]-r, pos[1]+r, z0, z0+h), P(it['segs'])*r*r*h
        return None, 0.0

    bb = None
    for it in pos_items:
        s, _ = span(it)
        if it['kind'] == 'cyl' and it['segs'] != DEF_N:
            r = it['params'][0]; n = it['segs']
            xs = [r*math.cos(2*math.pi*k/n) for k in range(n)]
            ys = [r*math.sin(2*math.pi*k/n) for k in range(n)]
            s = (min(xs), max(xs), min(ys), max(ys), s[4], s[5])
        bb = s if bb is None else tuple((min, max)[j % 2](bb[j], s[j]) for j in range(6))
    gear = next((i for i in items if i['kind'] == 'gear'), None)
    if gear is not None:
        Z, m, h, bo = gear['params']
        ra = (Z/2+1)*m
        bb = (-ra, ra, -ra, ra, 0.0, h)
    vol = None
    if gear is None:
        sp = [span(i)[0] for i in pos_items]
        vol = sum(span(i)[1] for i in pos_items)
        for i in range(len(sp)):
            for j in range(i+1, len(sp)):
                a, b = pos_items[i], pos_items[j]
                L = min(sp[i][5], sp[j][5]) - max(sp[i][4], sp[j][4])
                if L <= 0: continue
                if a['kind'] == 'box' and b['kind'] == 'box':
                    ov = max(0., min(sp[i][1], sp[j][1])-max(sp[i][0], sp[j][0])) * max(0., min(sp[i][3], sp[j][3])-max(sp[i][2], sp[j][2]))
                    vol -= ov * L
                else:
                    ra_ = a['params'][0]; rb_ = b['params'][0]
                    vol -= P(min(a['segs'], b['segs'])) * min(ra_, rb_)**2 * L
        for it in neg_items:
            s, _ = span(it)
            if it['kind'] == 'box':
                for t in sp:
                    L = min(s[5], t[5]) - max(s[4], t[4])
                    if L <= 0: continue
                    ov = max(0., min(s[1], t[1])-max(s[0], t[0])) * max(0., min(s[3], t[3])-max(s[2], t[2]))
                    if ov > 0: vol -= ov * L
                continue
            if it['kind'] != 'cyl': continue
            holes = it['holes'] or [(it['pos'][0], it['pos'][1])]
            r = it['params'][0]
            for t, tp in zip(sp, pos_items):
                L = min(s[5], t[5]) - max(s[4], t[4])
                if L <= 0: continue
                if tp['kind'] == 'box':
                    for (hx, hy) in holes:
                        if (hx-t[0] >= r-1e-9) and (t[1]-hx >= r-1e-9) and (hy-t[2] >= r-1e-9) and (t[3]-hy >= r-1e-9):
                            vol -= P(it['segs']) * r*r * L
                else:
                    Rpos = tp['params'][0] if tp['kind'] == 'cyl' else tp['params'][0]
                    for (hx, hy) in holes:
                        if math.hypot(hx-tp['pos'][0], hy-tp['pos'][1]) <= Rpos - r + 1e-9:
                            vol -= P(it['segs']) * r*r * L
        if shell_t is not None:
            w, d, h = pos_items[0]['params']
            vol = w*d*h - (w-2*shell_t)*(d-2*shell_t)*(h-shell_t)
    # ---- 치수 라벨 ----
    if any(i['kind'] == 'pipe' for i in items):
        ro, ri, h = [i for i in items if i['kind'] == 'pipe'][0]['params']
        dims += [("외경 ØD", 2*ro*scale), ("내경 Ød", 2*ri*scale), ("벽두께 t", (ro-ri)*scale), ("높이 H", h*scale)]
    elif gear is not None:
        Z, m, h, bo = gear['params']
        dims += [("잇수 Z", Z), ("모듈 m", m*scale), ("외경 Øa", (Z+2)*m*scale), ("높이 H", h*scale), ("보어 Ø(실측 2×bore)", 2*bo*scale)]
    else:
        if bb:
            dims += [("가로 W", (bb[1]-bb[0])*scale), ("세로 D", (bb[3]-bb[2])*scale), ("높이 H", (bb[5]-bb[4])*scale)]
        cys = [i for i in pos_items if i['kind'] == 'cyl']
        if cys:
            dims += [("본체 외경 ØD", 2*cys[0]['params'][0]*scale), ("본체 높이", cys[0]['params'][1]*scale)]
            for c in cys[1:]:
                dims += [("보스 Ø", 2*c['params'][0]*scale), ("보스 두께", c['params'][1]*scale), ("보스 하단 z", c['pos'][2]*scale)]
        bx = [i for i in pos_items if i['kind'] == 'box']
        if len(bx) > 1:
            for k, b in enumerate(bx, 1):
                w, d, h = b['params']
                dims += [(f"부재{k} 폭", w*scale), (f"부재{k} 세로", d*scale), (f"부재{k} 높이", h*scale)]
        seg6 = [i for i in items if i['kind'] == 'cyl' and i['segs'] == 6]
        if seg6: dims += [("6각 대변", seg6[0]['params'][0]*math.sqrt(3)*scale)]
        if shell_t is not None: dims += [("벽두께 t", shell_t*scale)]
        zs_all = [span(p)[0] for p in pos_items]
        for it in neg_items:
            if it['kind'] != 'cyl': continue
            r = it['params'][0]
            if it.get('bolt_group') and not it.get('leader'):
                continue
            if it['holes'] and (it['bolts'] or it.get('bolt_group')):
                n = it['bolts'][0] if it['bolts'] else it['bolt_group'][0]
                R = it['bolts'][1] if it['bolts'] else it['bolt_group'][1]
                dims += [(f"볼트홀 Øe × {n}", 2*r*scale), ("볼트원 PCD", 2*R*scale)]
            else:
                s = span(it)[0]
                through = all((min(s[5], t[5])-max(s[4], t[4])) >= (t[5]-t[4])-1e-9 for t in zs_all)
                dims += [("관통 보어 Ød" if through else "보어 Ød(비관통)", 2*r*scale)]
        for it in neg_items:
            if it['kind'] == 'box':
                w, d, h = it['params']
                dims += [("홈/슬롯 폭", w*scale), ("홈 세로", d*scale), ("홈 높이", h*scale)]
    # 홀 등록(교차검증용): pipe 내공·기어 보어 포함
    reg = []
    for it in neg_items:
        if it['kind'] == 'cyl':
            r = it['params'][0]
            for (hx, hy) in (it['holes'] or [(it['pos'][0], it['pos'][1])]):
                reg.append((r, hx, hy))
    pip = next((i for i in items if i['kind'] == 'pipe'), None)
    if pip: reg.append((pip['params'][1], pip['pos'][0], pip['pos'][1]))
    if gear is not None: reg.append((gear['params'][3], 0.0, 0.0))  # 실측: bore 파라미터=홀 반지름
    return dict(scale=scale, bb=bb, vol=vol, dims=dims, reg=reg, pos=pos_items, neg=neg_items)

def inspect_json(path):
    out = subprocess.run(['/workspace/sculta/sculta', 'inspect', '--json', path], capture_output=True, text=True).stdout
    d = json.loads(out)
    f = d.get('features', {})
    return dict(size=f.get('size') or d['invariants']['size'],
                vol=d['invariants']['volume'],
                cyls=f.get('cylinders', []))

if __name__ == '__main__':
    parts = [(f't{i:02d}', f'/workspace/bench/t{i:02d}.sculta', f'/workspace/bench/t{i:02d}.stl') for i in range(1, 13)]
    parts.append(('a6', '/workspace/bench2/a6.sculta', '/workspace/bench2/a6.stl'))
    nb = nv = dcount = hm = hx = 0
    for name, sp, ip in parts:
        r = parse_part(open(sp).read()); g = inspect_json(ip); sc = r['scale']
        eb = [(r['bb'][1]-r['bb'][0])*sc, (r['bb'][3]-r['bb'][2])*sc, (r['bb'][5]-r['bb'][4])*sc] if r['bb'] else None
        ms = [x*sc for x in g['size']]
        bok = eb is not None and all(abs(a-b) <= max(0.02, 0.002*max(abs(a), abs(b))) for a, b in zip(eb, ms))
        vok = None
        if r['vol'] is not None: vok = abs(r['vol']-g['vol']) <= 0.02*g['vol']
        nb += bok; nv += bool(vok); dcount += len(r['dims'])
        sc_holes = [(c['radius'], c['center'][0], c['center'][1]) for c in g['cyls'] if c.get('kind') == 'bore']
        matched = 0
        for (rr, xx, yy) in r['reg']:
            if any(abs(rr-c[0]) <= 0.02*max(rr, c[0]) and math.hypot(xx-c[1], yy-c[2]) <= 0.05*max(rr, 1e-9)+1e-6 for c in sc_holes):
                matched += 1
        hm += matched; hx += len(r['reg'])
        hnote = f" 홀 {matched}/{len(r['reg'])}(sculta {len(sc_holes)})" if sc_holes or r['reg'] else ""
        print(f"{name}: 라벨 {len(r['dims'])}개 bbox={'OK' if bok else 'NG '+str([round(a,2) for a in (eb or [])])+' vs '+str([round(b,2) for b in ms])} vol={'OK' if vok else ('NG' if vok is False else 'n/a')}" + (f" (기대 {r['vol']:.4g} / 실측 {g['vol']:.4g})" if vok is not None else '') + hnote)
        print("   " + "; ".join(f"{l}={v:.4g}" for l, v in r['dims']))
    print(f"\n요약: 치수 라벨 총 {dcount}개(v1: a6 1부품 5개), 외형 bbox 일치 {nb}/13, 해석 부피 일치 {nv}/12(gear 미검증), 홀 인식 일치 {hm}/{hx}")
