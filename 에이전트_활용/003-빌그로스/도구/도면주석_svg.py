#!/usr/bin/env python3
"""런110 — 소스 파싱 치수 → 자동 주석 도면 SVG (평면도+정면도 2뷰)
dim_v2.parse_part가 복원한 3D 기하 모델을 그대로 그려 외형 치수선과
홀 리더 라벨을 자동 배치한다. 벤치 13부품 전체 산출: dim_sheets/<부품>.svg
"""
import math, os, sys
sys.path.insert(0, '/workspace/bench2')
from dim_v2 import parse_part

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def collect(name, path):
    """기하 → 도형 원시목록(뷰 좌표 전 단계, 소스 단위)"""
    r = parse_part(open(path).read())
    X0, X1, Y0, Y1, Z0, Z1 = r['bb']
    prim = []   # (view, kind, args)
    holes_top = []  # (x, y, r) 소스 단위
    for it in r['pos']:
        p, pos = it['params'], it['pos']
        if it['kind'] == 'box':
            w, d, h = p
            prim += [('top', 'rect', (pos[0], pos[1], w, d)),
                     ('front', 'rect', (pos[0], pos[2], w, h))]
        elif it['kind'] == 'pipe':
            ro, ri, h = p
            z0 = pos[2] if it.get('anchor', 'base') == 'base' else pos[2]-h/2
            prim += [('top', 'circle', (pos[0], pos[1], ro)), ('top', 'circle', (pos[0], pos[1], ri)),
                     ('front', 'rect', (pos[0], z0+h/2, 2*ro, h))]
        elif it['kind'] == 'cyl':
            rad, h = p
            z0 = pos[2] if it.get('anchor') == 'base' else pos[2]-h/2
            prim += [('top', 'circle', (pos[0], pos[1], rad)),
                     ('front', 'rect', (pos[0], z0+h/2, 2*rad, h))]
        elif it['kind'] == 'gear':
            Z, m, h, bo = p
            ra = (Z/2+1)*m
            z0 = pos[2] if it.get('anchor', 'center') == 'base' else pos[2]-h/2   # 런132: 커널 gear 중심 앵커 실측(t08.stl z -4..4)
            prim += [('top', 'circle', (pos[0], pos[1], ra)), ('top', 'circle', (pos[0], pos[1], (Z/2)*m)),
                     ('front', 'rect', (pos[0], z0+h/2, 2*ra, h))]
        elif it['kind'] == 'extr2d':   # 런128: 2D 다각형 압출 — top은 폴리곤 변(line), front는 외접 rect
            pts_, ez0, ez1 = p
            zz0, zz1 = pos[2]+ez0, pos[2]+ez1
            for i2 in range(len(pts_)):
                x1, y1 = pts_[i2]; x2, y2 = pts_[(i2+1) % len(pts_)]
                prim.append(('top', 'polyline', ((x1, y1), (x2, y2))))
            xs = [q[0] for q in pts_]
            prim.append(('front', 'rect', ((min(xs)+max(xs))/2, (zz0+zz1)/2, max(xs)-min(xs), zz1-zz0)))
    for it in r['neg']:
        if it['kind'] != 'cyl': continue
        rad = it['params'][0]
        pts = it['holes'] or [(it['pos'][0], it['pos'][1])]
        for (hx, hy) in pts:
            holes_top.append((hx, hy, rad, it))
        zs = it['pos'][2] - (it['params'][1]/2 if it.get('anchor') == 'center' else 0)
        z1 = zs + it['params'][1]
        xs = [h[0] for h in (it['holes'] or [(it['pos'][0], it['pos'][1])])]
        for hx in xs:
            prim += [('front', 'holec', (hx, zs, z1, rad))]
    for it in r['neg']:   # 런131: neg box cut 도면 표기 (top·front 점선)
        if it['kind'] != 'box': continue
        w, d, h = it['params']
        p = it['pos']
        z0 = p[2] if it.get('anchor', 'base') == 'base' else p[2]-h/2
        prim += [('top', 'cutrect', (p[0], p[1], w, d)),
                 ('front', 'cutrect', (p[0], z0+h/2, w, h))]
    pcd = set()
    for it in r['neg']:
        if it.get('bolt_group') or it.get('bolts'):
            R = (it.get('bolt_group') or it.get('bolts'))[1]
            cx, cy = (it['pos'][0], it['pos'][1])
            if not it.get('bolt_group'):  # radial: 중심축 기준
                pcd.add((cx, cy, R))
            else:
                pcd.add((0.0, 0.0, R))
    return r, prim, holes_top, pcd, (X0, X1, Y0, Y1, Z0, Z1)

def render_svg(name, r, prim, holes_top, pcd, bb, out):
    X0, X1, Y0, Y1, Z0, Z1 = bb
    W3, D3, H3 = X1-X0, Y1-Y0, Z1-Z0
    scale = r['scale']; unit = 'mm' if scale == 1000 else 'mm'
    def fmt(v):
        s = f"{v*scale:.4g}"
        return s.rstrip('0').rstrip('.') if '.' in s else s   # 런127: 정수 0 보존(60→6 망가짐 수정)
    CX, CY, CZ = (X0+X1)/2, (Y0+Y1)/2, (Z0+Z1)/2
    s_top = 200/max(W3, D3); s_front = 200/max(W3, H3)
    ox, oy = 220, 240          # top view center
    fx, fy = 560, 240          # front view center
    def T2(x, y): return ox+(x-CX)*s_top, oy-(y-CY)*s_top
    def TF(x, z): return fx+(x-CX)*s_front, fy-(z-CZ)*s_front
    e = []
    e.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="560" font-family="Menlo,monospace" font-size="11">')
    e.append(f'<rect width="900" height="560" fill="white"/>')
    e.append(f'<text x="24" y="30" font-size="14" font-weight="bold">치수 주석 도면 — {esc(name)}</text>')
    e.append(f'<text x="24" y="46" font-size="10" fill="#555">소스 파싱 자동 생성 (런110) · 단위 mm · 좌: 평면도(x-y) 우: 정면도(x-z)</text>')
    # 뷰 프레임
    e.append('<rect x="60" y="90" width="320" height="300" fill="none" stroke="#ddd"/>')
    e.append('<rect x="400" y="90" width="320" height="300" fill="none" stroke="#ddd"/>')
    e.append('<text x="70" y="384" fill="#888">평면도</text>')
    e.append('<text x="410" y="384" fill="#888">정면도</text>')
    # 기하
    for (v, k, a) in prim:
        if v == 'top':
            if k == 'rect':
                x, y, w, d = a; px, py = T2(x, y)
                e.append(f'<rect x="{px-w/2*s_top:.1f}" y="{py-d/2*s_top:.1f}" width="{w*s_top:.1f}" height="{d*s_top:.1f}" fill="none" stroke="black" stroke-width="1.2"/>')
            elif k == 'circle':
                x, y, rad = a; px, py = T2(x, y)
                e.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad*s_top:.1f}" fill="none" stroke="black" stroke-width="1.2"/>')
            elif k == 'polyline':   # 런128: 폴리곤 변 — line 세그먼트(오버레이·충돌검사 파서 호환)
                (x1, y1), (x2, y2) = a
                px1, py1 = T2(x1, y1); px2, py2 = T2(x2, y2)
                e.append(f'<line x1="{px1:.1f}" y1="{py1:.1f}" x2="{px2:.1f}" y2="{py2:.1f}" stroke="black" stroke-width="1.2"/>')
            elif k == 'cutrect':   # 런131: neg box cut — 점선 (오버레이 파서 제외 색상)
                x, y, w, d = a; px, py = T2(x, y)
                e.append(f'<rect x="{px-w/2*s_top:.1f}" y="{py-d/2*s_top:.1f}" width="{w*s_top:.1f}" height="{d*s_top:.1f}" fill="none" stroke="#777" stroke-width="0.9" stroke-dasharray="4,2"/>')
        else:
            if k == 'rect':
                x, z, w, h = a; px, py = TF(x, z)
                e.append(f'<rect x="{px-w/2*s_front:.1f}" y="{py-h/2*s_front:.1f}" width="{w*s_front:.1f}" height="{h*s_front:.1f}" fill="none" stroke="black" stroke-width="1.2"/>')
            elif k == 'holec':   # 홀: 정면 은선 + 중심선
                x, z0, z1, rad = a; px, _ = TF(x, 0)
                _, py0 = TF(0, z0); _, py1 = TF(0, z1)
                e.append(f'<line x1="{px-rad*s_front:.1f}" y1="{py0:.1f}" x2="{px-rad*s_front:.1f}" y2="{py1:.1f}" stroke="#999" stroke-dasharray="3,2"/>')
                e.append(f'<line x1="{px+rad*s_front:.1f}" y1="{py0:.1f}" x2="{px+rad*s_front:.1f}" y2="{py1:.1f}" stroke="#999" stroke-dasharray="3,2"/>')
                e.append(f'<line x1="{px:.1f}" y1="{min(py0,py1)-6:.1f}" x2="{px:.1f}" y2="{max(py0,py1)+6:.1f}" stroke="#c33" stroke-dasharray="8,3,2,3" stroke-width="0.7"/>')
            elif k == 'cutrect':   # 런131: neg box cut 정면 점선
                x, z, w, h = a; px, py = TF(x, z)
                e.append(f'<rect x="{px-w/2*s_front:.1f}" y="{py-h/2*s_front:.1f}" width="{w*s_front:.1f}" height="{h*s_front:.1f}" fill="none" stroke="#777" stroke-width="0.9" stroke-dasharray="4,2"/>')
    # PCD 점선원
    for (cx, cy, R) in pcd:
        if R > 0:
            px, py = T2(cx, cy)
            e.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{R*s_top:.1f}" fill="none" stroke="#c33" stroke-width="0.7" stroke-dasharray="6,3"/>')
            e.append(f'<text x="{px+R*s_top+4:.1f}" y="{py-4:.1f}" font-size="9" fill="#c33">PCD {fmt(2*R)}</text>')
    # 홀(평면도) + 리더 라벨
    seen_g = {}
    li = 0
    for (hx, hy, rad, it) in holes_top:
        grp = it.get('bolt_group') or it.get('bolts')
        key = id(it)
        label = None
        if grp:
            if key in seen_g: continue
            seen_g[key] = True
            n = len(it['holes']) if it.get('bolt_group') else it['bolts'][0]
            label = f"볼트홀 Ø{fmt(2*rad)} ×{n} · PCD {fmt(2*grp[1])}"
        else:
            label = f"보어 Ø{fmt(2*rad)}"
        px, py = T2(hx, hy)
        lx, ly = 470, 110+li*22
        li += 1
        e.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad*s_top:.1f}" fill="none" stroke="#c33" stroke-width="1"/>')
        e.append(f'<line x1="{px+rad*s_top+2:.1f}" y1="{py:.1f}" x2="{lx-4:.1f}" y2="{ly-4:.1f}" stroke="#c33" stroke-width="0.7"/>')
        e.append(f'<circle cx="{lx-4:.1f}" cy="{ly-4:.1f}" r="1.5" fill="#c33"/>')
        e.append(f'<text x="{lx:.1f}" y="{ly:.1f}" fill="#c33">{esc(label)}</text>')
    # 외형 치수선
    tx0, ty0 = T2(X0, Y1); tx1, _ = T2(X1, Y1)
    dy = ty0-18
    e.append(f'<line x1="{tx0:.1f}" y1="{dy:.1f}" x2="{tx1:.1f}" y2="{dy:.1f}" stroke="black"/>')
    for x in (tx0, tx1):
        e.append(f'<line x1="{x:.1f}" y1="{dy-4:.1f}" x2="{x:.1f}" y2="{dy+4:.1f}" stroke="black"/>')
    e.append(f'<text x="{(tx0+tx1)/2:.1f}" y="{dy-5:.1f}" text-anchor="middle">W={fmt(W3)}</text>')
    tx0b, ty0b = T2(X0, Y0)
    dx = tx0b-18
    _, ty1b = T2(X0, Y1)
    e.append(f'<line x1="{dx:.1f}" y1="{ty0b:.1f}" x2="{dx:.1f}" y2="{ty1b:.1f}" stroke="black"/>')
    for y in (ty0b, ty1b):
        e.append(f'<line x1="{dx-4:.1f}" y1="{y:.1f}" x2="{dx+4:.1f}" y2="{y:.1f}" stroke="black"/>')
    e.append(f'<text x="{dx-6:.1f}" y="{(ty0b+ty1b)/2:.1f}" text-anchor="middle" transform="rotate(-90 {dx-6:.1f} {(ty0b+ty1b)/2:.1f})">D={fmt(D3)}</text>')
    fx0, fy0 = TF(X1, Z1); fx1, fy1 = TF(X1, Z0)
    hx2 = fx0+22
    e.append(f'<line x1="{hx2:.1f}" y1="{fy1:.1f}" x2="{hx2:.1f}" y2="{fy0:.1f}" stroke="black"/>')
    for y in (fy0, fy1):
        e.append(f'<line x1="{hx2-4:.1f}" y1="{y:.1f}" x2="{hx2+4:.1f}" y2="{y:.1f}" stroke="black"/>')
    e.append(f'<text x="{hx2+6:.1f}" y="{(fy0+fy1)/2:.1f}">H={fmt(H3)}</text>')
    # 치수표
    e.append('<rect x="730" y="60" width="158" height="470" fill="none" stroke="#ddd"/>')
    e.append('<text x="738" y="78" font-size="10" font-weight="bold">치수 라벨 (파싱+실측 교차)</text>')
    yy = 96
    for (l, v) in r['dims']:
        e.append(f'<text x="738" y="{yy}" font-size="10">{esc(l)} = {fmt(v)}</text>')
        yy += 15
    e.append('</svg>')
    open(out, 'w').write('\n'.join(e))

if __name__ == '__main__':
    parts = [(f't{i:02d}', f'/workspace/bench/t{i:02d}.sculta') for i in range(1, 13)]
    parts.append(('a6', '/workspace/bench2/a6.sculta'))
    os.makedirs('/workspace/bench2/dim_sheets', exist_ok=True)
    for name, path in parts:
        r = parse_part(open(path).read())
        _, prim, holes, pcd, bb = None, None, None, None, None
        rr, prim, holes_top, pcd, bb = collect(name, path)
        render_svg(name, rr, prim, holes_top, pcd, bb, f'/workspace/bench2/dim_sheets/{name}.svg')
        print(name, 'svg ok, labels', len(rr['dims']))
