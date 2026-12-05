#!/usr/bin/env python3
"""Cheongmyeong Tooldi versions: tight crop (subject bbox + 6px margin) from
processed/ DesignHub versions. Long side >= 1000px (Lanczos upscale if
needed), 120dpi, transparent PNG, <10MB."""
import os, json
import numpy as np
from PIL import Image

BASE = os.path.expanduser('~/workspace/goals/20/hidden_files/sets/20261207_cheongmyeong_hai')
SRC = os.path.join(BASE, 'processed')
DST = os.path.join(BASE, 'tooldi')
os.makedirs(DST, exist_ok=True)
MARGIN = 6
MIN_LONG = 1000

report = []
for f in sorted(os.listdir(SRC)):
    if not f.endswith('.png'):
        continue
    stem = f[:-4]
    im = Image.open(os.path.join(SRC, f)).convert('RGBA')
    arr = np.asarray(im)
    alpha = arr[:, :, 3]
    ys, xs = np.where(alpha > 10)
    y0, y1 = max(0, ys.min() - MARGIN), min(im.height, ys.max() + 1 + MARGIN)
    x0, x1 = max(0, xs.min() - MARGIN), min(im.width, xs.max() + 1 + MARGIN)
    crop = im.crop((x0, y0, x1, y1))
    # verify actual margin inside crop (alpha>10 bbox distance to edge)
    a2 = np.asarray(crop)[:, :, 3]
    ys2, xs2 = np.where(a2 > 10)
    margin = int(min(ys2.min(), xs2.min(), crop.height - 1 - ys2.max(), crop.width - 1 - xs2.max()))
    if max(crop.size) < MIN_LONG:
        scale = MIN_LONG / max(crop.size)
        crop = crop.resize((round(crop.width * scale), round(crop.height * scale)), Image.LANCZOS)
    out_path = os.path.join(DST, f)
    crop.save(out_path, dpi=(120, 120))
    size_kb = os.path.getsize(out_path) // 1024
    report.append({'file': stem, 'size': list(crop.size), 'margin_px': margin, 'kb': size_kb})
    print(f"{stem}: {crop.size} margin={margin} {size_kb}KB")

with open(os.path.join(BASE, 'tooldi_report.json'), 'w', encoding='utf-8') as fh:
    json.dump(report, fh, ensure_ascii=False, indent=1)
print('total:', len(report))
print('min long side:', min(max(r['size']) for r in report))
print('max KB:', max(r['kb'] for r in report))
print('min margin:', min(r['margin_px'] for r in report))
