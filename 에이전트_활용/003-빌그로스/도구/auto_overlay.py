#!/usr/bin/env python3
"""런117/118 — 오버레이 자동화 파이프라인 (원형 + 사각 부품)
parse_part(소스) → 뷰좌표_역산.view_scale_ortho(뷰 스케일·중심) → 표준 주석 자동 생성.
수작업 오버레이(런111 a6, 런115 t12)와 기하 비교로 검증. 런118: 사각 부품(t12형) 일반화 경로 추가.
"""
import importlib.util, math, re, sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def _mod(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
vc = _mod('뷰좌표_역산')
sys.path.insert(0, '/workspace/bench2')
from dim_v2 import parse_part as _pp128
import types
d2 = types.SimpleNamespace(parse_part=_pp128)  # 런128: bench2/dim_v2 최신판 직결(도구 내 구판 dim_annotate_v2 대체)

RED = '#dc2626'; MONO = 'ui-monospace, Menlo, monospace'

def classify(part):
    # 런127: pipe(ro,ri,h)도 원통류로 취급(런110 벤치 bushing·hub·house)
    cyls = [it for it in part['pos'] if it['kind'] in ('cyl', 'pipe')]
    if not cyls: return None
    def _rh(it):
        return (it['params'][0], it['params'][2]) if it['kind'] == 'pipe' else (it['params'][0], it['params'][1])
    # 런121: 몸체 원통 = 부피(r²·h) 최대. 기존 최대 반경 기준은 축+칼라에서 칼라를 몸체로 오판(bench2 구 t12: {'D':8,'H':5})
    body = max(cyls, key=lambda it: _rh(it)[0]**2 * _rh(it)[1])
    rad, h = _rh(body)
    bb_ = part['bb']  # 런119: 혼합(박스 포함)은 몸체 원통이 bbox x·y를 채워야 원형 경로
    if len(cyls) != len(part['pos']):
        for a in (0, 1):
            l_, h_ = body['pos'][a] - rad, body['pos'][a] + rad
            if abs(l_-bb_[2*a]) > 1e-6 + 1e-3*abs(bb_[2*a]) or abs(h_-bb_[2*a+1]) > 1e-6 + 1e-3*abs(bb_[2*a+1]):
                return None
    bore = [it for it in part['neg'] if it['kind'] == 'cyl' and math.hypot(it['pos'][0], it['pos'][1]) < 1e-9 and not it.get('bolt_group')]
    bolts = [it for it in part['neg'] if it.get('bolt_group')]
    n, R = bolts[0]['bolt_group'] if bolts else (0, 0.0)
    e = bolts[0]['params'][0] if bolts else 0.0
    bore_d = 2*bore[0]['params'][0] if bore else (2*body['params'][1] if body['kind'] == 'pipe' and body['params'][1] > 0 else None)
    return {'D': 2*rad, 'H': h, 'bore': bore_d,
            'bolt_n': n, 'bolt_d': e, 'pcd': 2*R, 'holes': [h_ for b in bolts for h_ in b['holes']],
            # 런121: D_out = pos 원통 중 최대 직경(TOP 외곽 실루엣 소유자가 몸체가 아닐 수 있음: 축+칼라)
            'D_out': 2*max(_rh(it)[0] for it in cyls), 'body_idx': part['pos'].index(body)}


def _txt_box(tx, ty, text):
    w = 7.5*len(text)
    return (tx-2, ty-13, tx+w+2, ty+3)

def _hits(box, boxes):
    return any(not (b[2] < box[0] or box[2] < b[0] or b[3] < box[1] or box[3] < b[1]) for b in boxes)

def _pick_anchor(px, py, du, dv, placed, bp_boxes, text, dy=0):
    """런122: 라벨 앵커 충돌 회피 — 기본 사분면이 기존 라벨/원도면 텍스트와 겹치면 사분면을 돌려 빈 자리를 고른다."""
    for du2, dv2, dy2 in ((du, dv, dy), (-du, dv, dy), (du, -dv, dy), (-du, -dv, dy)):
        tx, ty = px+du2*70, py+dv2*55+dy2
        box = _txt_box(tx+4, ty+4, text)
        if not _hits(box, placed) and not _hits(box, bp_boxes):
            placed.append(box)
            return tx, ty
    tx, ty = px+du*70, py+dv*55+dy+20*(len(placed)+1)
    placed.append(_txt_box(tx+4, ty+4, text))
    return tx, ty

def leader(px, py, tx, ty, text, font=None):
    f = font or MONO
    return (f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{RED}" stroke-width="0.8"/>'
            f'<text x="{tx+4:.1f}" y="{ty+4:.1f}" font-family="{f}" font-size="11" fill="{RED}">{text}</text>')

def annotate(part, S_top, cT, S_front, cF, W_mm=None, bp_texts=None):
    g = classify(part)
    if not g: return [], {}
    bp_boxes = [_txt_box(x, y, t) for x, y, t in (bp_texts or [])]
    placed = []
    cx, cy = cT; el = []; rec = {}
    sc = part['scale'] or 1.0  # 런120: 라벨은 mm 표기(m 부품은 ×1000, rect 경로와 동일)
    d = g['D']/2*S_top
    # 외경 리더(45° 우상단, 런122: 원도면 텍스트와 겹치면 사분면 회피)
    p = (cx + d*0.7071, cy - d*0.7071)
    tx, ty = _pick_anchor(p[0], p[1], 1, -1, placed, bp_boxes, f"D{g['D']*sc:g}", dy=-15)
    el.append(leader(*p, tx, ty, f"D{g['D']*sc:g}")); rec['outer'] = p
    if g['bore']:
        r = g['bore']/2*S_top
        el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{RED}" stroke-width="0.8"/>')
        p = (cx - r*0.7071, cy - r*0.7071); t = (cx - r*0.7071 - 70, cy - r*0.7071 - 40)
        el.append(leader(*p, *t, f"bore {g['bore']*sc:g}")); rec['bore'] = (cx, cy, r)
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
        el.append(leader(*p, *t, f"{g['bolt_n']}x d{g['bolt_d']*sc:g}")); rec['bolt0'] = (cx + u*S_top, cy - v*S_top, er)
        u, v = g['holes'][3] if len(g['holes']) > 3 else g['holes'][-1]
        p = (cx + u*S_top - R*0.5, cy - v*S_top + R*0.6)
        el.append(leader(*p, *t2 if False else (p[0] + 40, p[1] + 40), f"PCD{g['pcd']*sc:g}")); rec['pcd_label_from'] = p
    # FRONT 높이 치선은 기본 생략: 원도면이 외형 치수(W·H)를 이미 가지고 있어
    # 런114 이후 원칙(원도면 치수 유지, 없는 피처만 추가)에 맞춘다.
    return el, rec


def annotate_rect(part, views, only_idx=None, bp_texts=None):
    """런118 — 사각 부품(박스 조합) 일반화: 부재 실루엣 리더 + 오프셋 리더 자동 생성.
    규칙(부품별 하드코딩 없음, mm 라벨은 scale 반영):
      1) 각 뷰에서 bbox를 가득 채우지 않는 pos 아이템 = 가시 피처.
         - 한 축만 못 채우면(바): 못 채운 축 치수 '부재n 두께 W'.
         - 두 축 다 못 채우면(컴팩트): '부재n 폭 W x 두께 T'.
      2) 포함 규칙: 어떤 피처의 실루엣이 다른 피처 실루엣에 완전히 들어가면,
         몸체(idx 0)가 포함된 경우가 아니면 포함하는 쪽만 라벨링(중복 제거).
      3) 오프셋 리더: 피처 중심과 bbox 중심의 차이를 뷰 축 2개에 대해 계산,
         0이 아닌 성분만 라벨('오프셋 X+23'), 키가 같은 피처는 1본으로 병합,
         성분이 전부 0 이하(바닥 슬래브, 외형 치수가 이미 커버)면 생략.
    앵커는 피처 실루엣 중심(컴팩트) 또는 실루엣 중심(바), 뷰 중심 대비 바깥 45도."""
    sc = part['scale'] or 1.0
    bp_boxes = [_txt_box(x, y, t) for x, y, t in (bp_texts or [])]
    placed = []
    bb = part['bb']; ax3 = 'XYZ'
    bb0 = [bb[0], bb[2], bb[4]]; bb1 = [bb[1], bb[3], bb[5]]
    items = part['pos']
    def rng(i, a):
        it = items[i]; p = it['pos'][a]
        if it['kind'] == 'cyl':   # 런119: 원통은 x/y 축이 반경, z축이 높이(절반)
            half = it['params'][0] if a < 2 else it['params'][1]/2
        elif it['kind'] == 'extr2d':   # 런128: 폴리곤 압출 — 축별 외접 반폭
            pts_, ez0, ez1 = it['params']
            xs = [q[0] for q in pts_]; ys = [q[1] for q in pts_]
            half = (max(xs)-min(xs))/2 if a == 0 else (max(ys)-min(ys))/2 if a == 1 else (ez1-ez0)/2
        else:
            half = it['params'][a]/2
        return p - half, p + half
    def spans(i, a):
        l, h = rng(i, a)
        return abs(l-bb0[a]) < 1e-9 and abs(h-bb1[a]) < 1e-9
    el = []; rec = {'features': []}
    for vname, ent in views.items():
        if len(ent) == 6:
            Sx, Sy, cx, cy, ua, va = ent   # 런127: 비등방 도면(런110 판본)용
        else:
            S, cx, cy, ua, va = ent; Sx = Sy = S
        iu, iv = ax3.index(ua), ax3.index(va)
        feats = [i for i in range(len(items)) if (only_idx is None or i in only_idx) and not (spans(i,iu) and spans(i,iv))]
        # 포함 규칙: j의 실루엣이 i의 실루엣에 완전히 들어가면 j를 i로 커버
        drop = set()
        for i in feats:
            for j in feats:
                if i == j: continue
                li, hi_ = rng(j, iu); lj, hj = rng(j, iv)
                Li, Hi = rng(i, iu); Lj, Hj = rng(i, iv)
                if Li-1e-9 <= li and hi_ <= Hi+1e-9 and Lj-1e-9 <= lj and hj <= Hj+1e-9:
                    if not (items[j]['kind'] == 'cyl' and (ua, va) == ('X', 'Y')):  # 런119
                        drop.add(j if j != 0 else i)
        bc = [(bb0[a]+bb1[a])/2 for a in range(3)]
        seen_off = set()
        for i in feats:
            if i in drop: continue
            um, vm = sum(rng(i,iu))/2 - bc[iu], sum(rng(i,iv))/2 - bc[iv]
            px, py = cx + um*Sx, cy - vm*Sy   # 런127: x/y 축별 스케일
            du = 1 if um > 0 else -1
            dv = -1 if vm > 0 else 1  # 런119: SVG y축 하향 — 위쪽 앵커는 위로, 아래쪽은 아래로(중심 수렴 겹침 방지)
            su, sv = spans(i, iu), spans(i, iv)
            is_cyl = items[i]['kind'] == 'cyl'
            if is_cyl and ua == 'X' and va == 'Y':   # TOP 뷰 원통: 원 오버레이 + Ø 리더
                dia = 2*items[i]['params'][0]*sc
                rpx, rpy = items[i]['params'][0]*sc*Sx, items[i]['params'][0]*sc*Sy
                if abs(Sx - Sy) > 1e-9:
                    el.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{rpx:.1f}" ry="{rpy:.1f}" fill="none" stroke="{RED}" stroke-width="1.2"/>')
                else:
                    el.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rpx:.1f}" fill="none" stroke="{RED}" stroke-width="1.2"/>')
                tx, ty = _pick_anchor(px, py, du, dv, placed, bp_boxes, f"부재{i+1} Ø{dia:g}")
                el.append(leader(px, py, tx, ty, f"부재{i+1} Ø{dia:g}", font='Noto Sans KR'))
                rec['features'].append((vname.upper(), i+1, 'dia', dia))
                continue
            cyl_front_done = False
            if is_cyl and not (ua == 'X' and va == 'Y'):
                label = f"부재{i+1} Ø{2*items[i]['params'][0]*sc:g} x {items[i]['params'][1]*sc:g}"
                rec['features'].append((vname.upper(), i+1, 'cyl_front', (2*items[i]['params'][0]*sc, items[i]['params'][1]*sc)))
                cyl_front_done = True  # 런121: leader 출력은 공유 append가 담당(이중 출력 방지)
            if cyl_front_done: pass  # 런121: Ø 라벨 후에도 오프셋 리더 진행(축+칼라: 오프셋 Z+12.5)
            elif su and not sv:     # 가로 슬래브: 못 채운 축(v)이 두께 (런128: rng 폭 사용 — extr2d params가 점목록인 경우 대응)
                wv = (rng(i, iv)[1]-rng(i, iv)[0])*sc
                label = f"부재{i+1} 두께 {wv:g}"
                rec['features'].append((vname.upper(), i+1, 'thickness', wv))
            elif sv and not su:   # 세로 스트립: 못 채운 축(u)이 폭
                wu = (rng(i, iu)[1]-rng(i, iu)[0])*sc
                label = f"부재{i+1} 폭 {wu:g}"
                rec['features'].append((vname.upper(), i+1, 'width', wu))
            else:                 # 컴팩트: 두 축 다 못 채움
                wu, wv = (rng(i, iu)[1]-rng(i, iu)[0])*sc, (rng(i, iv)[1]-rng(i, iv)[0])*sc
                label = f"부재{i+1} {wu:g} x {wv:g}"
                rec['features'].append((vname.upper(), i+1, 'footprint', (wu, wv)))
            tx, ty = _pick_anchor(px, py, du, dv, placed, bp_boxes, label)
            el.append(leader(px, py, tx, ty, label, font='Noto Sans KR'))
            # 오프셋 리더
            offs = []
            for a, lbl in ((iu, ua), (iv, va)):
                d = items[i]['pos'][a] - bc[a]
                if abs(d) > 1e-9:
                    offs.append((lbl, d))
            if not offs: continue
            if all(d <= 0 for _, d in offs): continue  # 바닥 슬래브: 외형 치수가 커버
            key = '+'.join(f"{l}{'+' if d > 0 else '-'}{abs(d)*sc:g}" for l, d in offs)
            if key in seen_off: continue
            seen_off.add(key)
            tx, ty = _pick_anchor(px, py, du, dv, placed, bp_boxes, f"오프셋 {key}", dy=22)
            el.append(leader(px, py, tx, ty, f"오프셋 {key}", font='Noto Sans KR'))
            rec['features'].append((vname.upper(), i+1, 'offset', key))
    return el, rec



def _entry(r, ua='X', va='Z'):
    """런127: vc 결과 → 뷰 튜플. 6튜플(Sx,Sy) 플럼빙은 annotate_rect가 받지만,
    실측 결과 vc scale_y 역산은 신뢰 불가(m01 top 7500 vs 실측 5000, 08 top 48 vs 실측 2.0,
    01 런110판 5.0 vs 실측 3.333) — bench2·런110 판본 모두 뷰당 등방이므로 기본 5튜플 유지."""
    sx = r.get('scale_x') or r.get('scale')
    cx, cy = r['center']
    return (sx, cx, cy, ua, va)

def _right_view(bp_path, W_mm, H_mm):
    """런126: RIGHT 뷰가 없는 2뷰 도면(TOP+FRONT만) 대응 — 없으면 None 반환."""
    try:
        r = vc.view_scale_ortho(bp_path, 'right', W_mm=W_mm, H_mm=H_mm)
        return None if (r is None or r.get('absent')) else r
    except Exception:
        return None

def _run110_layout(bp_path):
    """런127: 런110 도면주석_svg 판본 감지(평면도/정면도 프레임) → 정적 스케일·중심.
    렌더러는 s_top=200/max(W,D), s_front=200/max(W,H), 중심 (220,240)/(560,240) 등방 스케일로 그린다.
    vc 역산은 이 판본에서 오차를 낸다(01 top sx 5.0 vs 실측 3.333). 감지 실패 시 None."""
    try:
        t = open(bp_path).read()
    except Exception:
        return None
    if '평면도' not in t or '정면도' not in t:
        return None
    return 'run110'

def run(src_path, blueprint_path, out_path, view_extra=None):
    part = d2.parse_part(open(src_path).read())
    bb = part['bb']
    W_mm = bb[1]-bb[0]; H_mm = bb[5]-bb[4]; D_mm = None
    g = classify(part)  # 런120: 분류를 스케일 산출 전에 — 원형이면 TOP을 D_mm(RANSAC)로 재산출
    D_bb = bb[3]-bb[2]
    if _run110_layout(blueprint_path):
        # 런127: 런110 판본 정적 스케일(렌더러 상수 그대로) — 역산 오차 제거
        S_top, cT = 200.0/max(W_mm, D_bb), (220.0, 240.0)
        S_front, cF = 200.0/max(W_mm, H_mm), (560.0, 240.0)
        rT = {'method': 'run110_static', 'scale_x': S_top, 'center': cT}
        rF = {'method': 'run110_static', 'scale_x': S_front, 'center': cF}
    else:
        rT = vc.view_scale_ortho(blueprint_path, 'top', W_mm=W_mm, H_mm=H_mm,
                                 **({'D_mm': g['D_out']} if g else {}))  # 런121: TOP 외곽 원 기준
        rF = vc.view_scale_ortho(blueprint_path, 'front', W_mm=W_mm, H_mm=H_mm)
        if rT.get('method') == 'mirror_pairs':
            S_top = rT['scale_x']
        else:
            D_mm = g['D'] if g else max(bb[1]-bb[0], bb[3]-bb[2]); S_top = rT['scale']
        cT, cF = rT['center'], rF['center']
        S_front = rF['scale_x'] if rF.get('method') == 'mirror_pairs' else rF['scale_x']
    import re as _re
    _bp = open(blueprint_path).read()
    bp_texts = [(float(a['x']), float(a['y']), _t) for a, _t in
                ((dict(_re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1))), m.group(2))
                 for m in _re.finditer(r'<text\b([^>]*)>([^<]*)</text>', _bp))]
    if g:
        el, rec = annotate(part, S_top, cT, S_front, cF, W_mm=(None if D_mm else W_mm), bp_texts=bp_texts)
        # 런120/121: 몸체 외 pos 피처(박스·부 원통)를 사각 피처 규칙으로 라벨링
        feat_idx = [i for i in range(len(part['pos'])) if i != g['body_idx']]
        if feat_idx:
            rR = _right_view(blueprint_path, W_mm, H_mm)
            views = {'front': _entry(rF, ua='X', va='Z'), 'top': _entry(rT, ua='X', va='Y')}
            if rR:
                views['right'] = _entry(rR, ua='Y', va='Z')
            el2, rec2 = annotate_rect(part, views, only_idx=feat_idx, bp_texts=bp_texts)
            el += el2
            rec['box_features'] = rec2['features']
            if rR:
                rec['S_right'] = round(rR['scale_x'], 4); rec['cR'] = rR['center']
            else:
                rec['S_right'] = None; rec['right_view'] = 'absent(2-view blueprint)'
    else:
        rR = _right_view(blueprint_path, W_mm, H_mm)
        views = {'front': _entry(rF, ua='X', va='Z'), 'top': _entry(rT, ua='X', va='Y')}
        if rR:
            views['right'] = _entry(rR, ua='Y', va='Z')
        el, rec = annotate_rect(part, views, bp_texts=bp_texts)
        if rR:
            rec['S_right'] = round(rR['scale_x'], 4); rec['cR'] = rR['center']
        else:
            rec['S_right'] = None; rec['right_view'] = 'absent(2-view blueprint)'
    svg = open(blueprint_path).read()
    ins = svg.rindex('</svg>')
    open(out_path, 'w').write(svg[:ins] + '\n<!-- auto_overlay v2 (circle+rect) -->\n' + '\n'.join(el) + '\n' + svg[ins:])
    return {'S_top': round(S_top, 4), 'S_front': round(S_front, 4), 'cT': cT, 'cF': cF, 'rec': rec,
            'rT_method': rT.get('method'), 'n_elements': len(el)}

if __name__ == '__main__':
    out = run(sys.argv[1], sys.argv[2], sys.argv[3])
    print(json.dumps(out, ensure_ascii=False, default=str))
