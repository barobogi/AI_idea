#!/usr/bin/env python3
"""런124 — 오버레이 SVG 라벨 텍스트 충돌 자동 검사기.
눈검사(런122에서 3건 발견)를 프로그램으로 대체: 병합 SVG의 모든 <text>에 박스를
부여해(원도면 치수 포함) 서로 겹치는 쌍을 보고한다. 런122 눈검사 결론과 대조 검증.
박스 폭: CJK/전각 1.0*fs, 그 외 0.62*fs. 높이: baseline-0.8*fs ~ baseline+0.25*fs.
사용: python3 충돌검사.py a.svg b.svg ...  (각 파일별 겹침 쌍 목록 출력, 없으면 CLEAN)
"""
import sys, math
import xml.etree.ElementTree as ET

def is_wide(ch):
    o = ord(ch)
    return (0x1100 <= o <= 0x11FF or 0x2E80 <= o <= 0xA4CF or 0xAC00 <= o <= 0xD7A3
            or 0xF900 <= o <= 0xFAFF or 0xFF00 <= o <= 0xFF60 or 0xFFE0 <= o <= 0xFFE6)

def text_boxes(path):
    root = ET.parse(path).getroot()
    out = []
    for el in root.iter():
        if el.tag.split('}')[-1] != 'text' or el.text is None:
            continue
        x = float(el.get('x', 0)); y = float(el.get('y', 0))
        fs = float(el.get('font-size', 11))
        anch = el.get('text-anchor', 'start')
        w = sum((1.0 if is_wide(c) else 0.62) * fs for c in el.text)
        if anch == 'middle': x0 = x - w / 2
        elif anch == 'end':  x0 = x - w
        else:                x0 = x
        out.append((el.text, x0, y - 0.8 * fs, x0 + w, y + 0.25 * fs, x, y, fs))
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
