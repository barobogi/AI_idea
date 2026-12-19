#!/usr/bin/env python3
"""런125 — 오버레이 SVG 라벨 텍스트 충돌 자동 검사기 (transform 보정판).
런124 판을 확장: <text>와 조상 <g>/<svg>의 transform 체인(translate·scale·matrix·
rotate·skewX/skewY)을 합성해 페이지 좌표로 박스를 옮겨 판정한다. 런124 한계였던
<g transform> 미보정을 해소. rotate·skew는 회전 사각형의 축정렬 외접박스(AABB)로
판정하므로 보수적(실제보다 넓게 잡아 미탐지 없음, 회전문자 오탐 가능성은 문서화).
박스 폭: CJK/전각 1.0*fs, 그 외 0.62*fs. 높이: baseline-0.8*fs ~ baseline+0.25*fs.
사용: python3 충돌검사.py a.svg b.svg ...  (각 파일별 겹침 쌍 목록 출력, 없으면 CLEAN)
"""
import sys, math, re
import xml.etree.ElementTree as ET

def _mat(a=1.0, b=0.0, c=0.0, d=1.0, e=0.0, f=0.0):
    return (a, b, c, d, e, f)

def _mul(m1, m2):
    # apply m2 first, then m1
    a1, b1, c1, d1, e1, f1 = m1
    a2, b2, c2, d2, e2, f2 = m2
    return (a1*a2 + c1*b2, b1*a2 + d1*b2,
            a1*c2 + c1*d2, b1*c2 + d1*d2,
            a1*e2 + c1*f2 + e1, b1*e2 + d1*f2 + f1)

def _apply(m, x, y):
    a, b, c, d, e, f = m
    return (a*x + c*y + e, b*x + d*y + f)

def _parse_transform(s):
    """SVG transform 문자열 → 행렬 곱(기술 순서대로 적용). 미지원 함수는 건너뛰고 경고 문자열 반환."""
    mats = []
    warn = None
    for name, arg_s in re.findall(r'([a-zA-Z]+)\s*\(([^)]*)\)', s or ''):
        args = [float(v) for v in re.split(r'[\s,]+', arg_s.strip()) if v]
        if name == 'translate':
            tx = args[0]; ty = args[1] if len(args) > 1 else 0.0
            m = _mat(e=tx, f=ty)
        elif name == 'scale':
            sx = args[0]; sy = args[1] if len(args) > 1 else sx
            m = _mat(a=sx, d=sy)
        elif name == 'matrix' and len(args) == 6:
            m = _mat(*args)
        elif name == 'rotate':
            ang = math.radians(args[0])
            ca, sa = math.cos(ang), math.sin(ang)
            m = _mat(a=ca, b=sa, c=-sa, d=ca)
            if len(args) == 3:
                cx, cy = args[1], args[2]
                m = _mul(_mat(e=cx, f=cy), _mul(m, _mat(e=-cx, f=-cy)))
        elif name == 'skewX':
            m = _mat(c=math.tan(math.radians(args[0])))
        elif name == 'skewY':
            m = _mat(b=math.tan(math.radians(args[0])))
        else:
            warn = (warn or '') + name + ' '
            continue
        mats.append(m)
    out = _mat()
    for m in mats:
        out = _mul(out, m)
    return out, warn

IDENT = _mat()

def _near_identity(m, eps=1e-9):
    return all(abs(v - i) < eps for v, i in zip(m, (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)))

def is_wide(ch):
    o = ord(ch)
    return (0x1100 <= o <= 0x11FF or 0x2E80 <= o <= 0xA4CF or 0xAC00 <= o <= 0xD7A3
            or 0xF900 <= o <= 0xFAFF or 0xFF00 <= o <= 0xFF60 or 0xFFE0 <= o <= 0xFFE6)

def text_boxes(path):
    root = ET.parse(path).getroot()
    out = []
    def walk(el, m_acc):
        tag = el.tag.split('}')[-1]
        m_self, _w = _parse_transform(el.get('transform'))
        m_child = _mul(m_acc, m_self) if tag in ('g', 'svg', 'a', 'text', 'textPath') else m_acc
        if tag == 'text' and el.text is not None:
            x = float(el.get('x', 0)); y = float(el.get('y', 0))
            fs = float(el.get('font-size', 11))
            anch = el.get('text-anchor', 'start')
            w = sum((1.0 if is_wide(c) else 0.62) * fs for c in el.text)
            if anch == 'middle': x0 = x - w / 2
            elif anch == 'end':  x0 = x - w
            else:                x0 = x
            y0, y1 = y - 0.8 * fs, y + 0.25 * fs
            if _near_identity(m_child):
                px, py = x, y
                bx0, by0, bx1, by1 = x0, y0, x0 + w, y1
            else:
                px, py = _apply(m_child, x, y)
                corners = [_apply(m_child, X, Y) for X, Y in ((x0, y0), (x0 + w, y0), (x0, y1), (x0 + w, y1))]
                bx0 = min(c[0] for c in corners); bx1 = max(c[0] for c in corners)
                by0 = min(c[1] for c in corners); by1 = max(c[1] for c in corners)
            out.append((el.text, bx0, by0, bx1, by1, px, py, fs))
        for ch in el:
            walk(ch, m_child)
    walk(root, IDENT)
    return out

def overlaps(a, b, margin=1.0):
    ax0, ay0, ax1, ay1 = a[1], a[2], a[3], a[4]
    bx0, by0, bx1, by1 = b[1], b[2], b[3], b[4]
    return (min(ax1, bx1) - max(ax0, bx0) > margin and
            min(ay1, by1) - max(ay0, by0) > margin)

def check(path):
    boxes = text_boxes(path)
    hits = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if overlaps(boxes[i], boxes[j]):
                a, b = boxes[i], boxes[j]
                ov = (min(a[3], b[3]) - max(a[1], b[1])) * (min(a[4], b[4]) - max(a[2], b[2]))
                hits.append((ov, a[0], (a[5], a[6]), b[0], (b[5], b[6])))
    hits.sort(reverse=True)
    return hits

if __name__ == '__main__':
    for p in sys.argv[1:]:
        hits = check(p)
        name = p.rsplit('/', 1)[-1]
        if not hits:
            print(f"{name}: CLEAN (texts {len(text_boxes(p))})")
        else:
            print(f"{name}: {len(hits)}건")
            for ov, ta, pa, tb, pb in hits[:10]:
                print(f"  '{ta}'{pa} x '{tb}'{pb} 겹침 {ov:.0f}px^2")
