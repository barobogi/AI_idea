#!/usr/bin/env python3
"""런117 — 오버레이 자동화 파이프라인 v1 (원형 부품)
parse_part(소스) → 뷰좌표_역산.view_scale_ortho(뷰 스케일·중심) → 표준 주석 자동 생성.
수작업 오버레이(런111 a6)와 기하 비교로 검증. 사각 부품(t12) 경로는 런118 확장 과제.
"""
import importlib.util, math, re, sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def _mod(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
vc, d2 = _mod('뷰좌표_역산'), _mod('dim_annotate_v2')

RED = '#dc2626'; MONO = 'ui-monospace, Menlo, monospace'

def classify(part):
    body = [it for it in part['pos'] if it['kind'] == 'cyl']
    if not body: return None
    body = max(body, key=lambda it: it['params'][0])
    rad, h = body['params']
    bore = [it for it in part['neg'] if it['kind'] == 'cyl' and math.hypot(it['pos'][0], it['pos'][1]) < 1e-9 and not it.get('bolt_group')]
    bolts = [it for it in part['neg'] if it.get('bolt_group')]
    n, R = bolts[0]['bolt_group'] if bolts else (0, 0.0)
    e = bolts[0]['params'][0] if bolts else 0.0
    return {'D': 2*rad, 'H': h, 'bore': 2*bore[0]['params'][0] if bore else None,
            'bolt_n': n, 'bolt_d': e, 'pcd': 2*R, 'holes': [h_ for b in bolts for h_ in b['holes']]}

def leader(px, py, tx, ty, text):
    return (f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{RED}" stroke-width="0.8"/>'
            f'<text x="{tx+4:.1f}" y="{ty+4:.1f}" font-family="{MONO}" font-size="11" fill="{RED}">{text}</text>')

def annotate(part, S_top, cT, S_front, cF, W_mm=None):
    g = classify(part)
    if not g: return [], {}
    cx, cy = cT; el = []; rec = {}
    d = g['D']/2*S_top
    # 외경 리더(45° 우상단)
    p = (cx + d*0.7071, cy - d*0.7071); t = (cx + d*0.7071 + 60, cy - d*0.7071 - 40)
    el.append(leader(*p, *t, f"D{g['D']:g}")); rec['outer'] = p
    if g['bore']:
        r = g['bore']/2*S_top
        el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{RED}" stroke-width="0.8"/>')
        p = (cx - r*0.7071, cy - r*0.7071); t = (cx - r*0.7071 - 70, cy - r*0.7071 - 40)
        el.append(leader(*p, *t, f"bore {g['bore']:g}")); rec['bore'] = (cx, cy, r)
    if g['bolt_n']:
        R = g['pcd']/2*S_top
        el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="none" stroke="{RED}" stroke-width="0.8" stroke-dasharray="7,4"/>')
        rec['pcd'] = (cx, cy, R)
        er = g['bolt_d']/2*S_top
        for (u, v) in g['holes']:
            el.append(f'<circle cx="{cx+u*S_top:.1f}" cy="{cy-v*S_top:.1f}" r="{er:.1f}" fill="none" stroke="{RED}" stroke-width="0.8"/>')
        u, v = g['holes'][0]
        p = (cx + u*S_top + er*0.7071, cy - v*S_top - er*0.7071)
        t = (p[0] + 50, p[1] - 30)
        el.append(leader(*p, *t, f"{g['bolt_n']}x d{g['bolt_d']:g}")); rec['bolt0'] = (cx + u*S_top, cy - v*S_top, er)
        u, v = g['holes'][3] if len(g['holes']) > 3 else g['holes'][-1]
        p = (cx + u*S_top - R*0.5, cy - v*S_top + R*0.6)
        el.append(leader(*p, *t2 if False else (p[0] + 40, p[1] + 40), f"PCD{g['pcd']:g}")); rec['pcd_label_from'] = p
    # FRONT 높이 치선은 기본 생략: 원도면이 외형 치수(W·H)를 이미 가지고 있어
    # 런114 이후 원칙(원도면 치수 유지, 없는 피처만 추가)에 맞춘다.
    return el, rec

def run(src_path, blueprint_path, out_path, view_extra=None):
    part = d2.parse_part(open(src_path).read())
    bb = part['bb']
    W_mm = bb[1]-bb[0]; H_mm = bb[5]-bb[4]; D_mm = None
    rT = vc.view_scale_ortho(blueprint_path, 'top', W_mm=W_mm, H_mm=H_mm)
    rF = vc.view_scale_ortho(blueprint_path, 'front', W_mm=W_mm, H_mm=H_mm)
    if rT.get('method') == 'mirror_pairs':
        S_top = rT['scale_x']
    else:
        D_mm = max(bb[1]-bb[0], bb[3]-bb[2]); S_top = rT['scale']
    cT, cF = rT['center'], rF['center']
    S_front = rF['scale_x'] if rF.get('method') == 'mirror_pairs' else rF['scale_x']
    el, rec = annotate(part, S_top, cT, S_front, cF, W_mm=(None if D_mm else W_mm))
    svg = open(blueprint_path).read()
    ins = svg.rindex('</svg>')
    open(out_path, 'w').write(svg[:ins] + '\n<!-- auto_overlay v1 -->\n' + '\n'.join(el) + '\n' + svg[ins:])
    return {'S_top': round(S_top, 4), 'S_front': round(S_front, 4), 'cT': cT, 'cF': cF, 'rec': rec,
            'rT_method': rT.get('method'), 'n_elements': len(el)}

if __name__ == '__main__':
    out = run(sys.argv[1], sys.argv[2], sys.argv[3])
    print(json.dumps(out, ensure_ascii=False, default=str))
