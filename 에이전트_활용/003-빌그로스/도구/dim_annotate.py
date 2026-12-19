#!/usr/bin/env python3
"""치수 주석 자동 삽입 프로토타입 (공정 v0.3.6 후보 1단계)
입력: .sculta 소스 + sculta draw가 만든 도면 SVG
출력: 치수 명세(DIMENSION SCHEDULE) 블록이 추가된 SVG
파서: cyl(r, h) 호출과 cut()/translate() 위치에서
      외경, 관통 보어, 볼트홀 지름×개수, 볼트원 직경(PCD), 높이를 자동 산출.
"""
import re, sys, math

def parse(src: str):
    dims = []
    # units
    m = re.search(r'units\("(\w+)"\)', src)
    unit = m.group(1) if m else "mm"
    # 모든 cyl 호출 (r, h)
    cyls = [(float(a), float(b)) for a, b in
            re.findall(r'cyl\(\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\)', src)]
    if not cyls:
        return unit, []
    base = cyls[0]                      # 본체 = 첫 cyl
    cuts = cyls[1:]                     # cut 인자
    dims.append(("높이 H", base[1]))
    dims.append(("외경 ØD", base[0] * 2))
    # cut 분류: 반지름·위치로 그룹
    cuts_pos = re.findall(r'cut\(cyl\(\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\)\s*\|\s*align_z0\([0-9.]+\)\s*(?:\|\s*translate\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\))?\)', src)
    bores, bolt_r, bolt_xy = [], [], []
    for r, h, x, y, z in cuts_pos:
        r = float(r); x = float(x) if x else 0.0; y = float(y) if y else 0.0
        rad = math.hypot(x, y)
        if rad < 1e-9:
            bores.append(r)
        else:
            bolt_r.append((r, rad))
    if bores:
        dims.append(("관통 보어 Ød", bores[0] * 2))
    if bolt_r:
        d = bolt_r[0][0] * 2
        pcd = bolt_r[0][1] * 2
        dims.append((f"볼트홀 Øe × {len(bolt_r)}", d))
        dims.append(("볼트원 PCD", pcd))
    return unit, dims

def svg_dims(svg: str, unit: str, dims) -> str:
    rows = "\n".join(
        f'<text x="40" y="{920 + 18*i}" font-family="ui-monospace, Menlo, monospace" '
        f'font-size="12" fill="#b91c1c">· {label} = {val:.3f} {unit}</text>'
        for i, (label, val) in enumerate(dims))
    block = (
        '<g id="dimension-schedule">'
        f'<text x="40" y="{920 - 22}" font-size="13" font-weight="700" '
        'fill="#b91c1c">DIMENSION SCHEDULE (auto)</text>'
        f'{rows}</g>')
    return svg.replace("</svg>", block + "\n</svg>")

if __name__ == "__main__":
    src_path, svg_in, svg_out = sys.argv[1], sys.argv[2], sys.argv[3]
    src = open(src_path).read()
    svg = open(svg_in).read()
    unit, dims = parse(src)
    if not dims:
        print("NO-DIMS"); sys.exit(1)
    out = svg_dims(svg, unit, dims)
    open(svg_out, "w").write(out)
    print(f"OK {len(dims)} dims: " + "; ".join(f"{l}={v}" for l, v in dims))
