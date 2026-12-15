#!/usr/bin/env python3
"""Ipha set processing (v4.5, same as soman process_v4t.py): Hi delivered
transparent RGBA PNGs directly (out_white JPGs present but not needed), so
v4.4's JPG thresholding step is skipped. Apply v4.4 decontamination rules
on the existing alpha + RGB, then crop bbox, 7% canvas padding, 120dpi.
If min side < 700px after padding, Lanczos-upscale so min side = 700.
Scene prefix renamed gg_* -> ih_* per selection list convention
(lists/2026-12-09_ipha.md: scenes ih_*, props p_*).
Rules (same as v4.4):
 - dark pixels (min channel < 200) are object shading -> keep fully opaque,
   observed colour (protects white/cream objects from being eaten).
 - bright pixels: un-premultiply only where alpha >= 0.35; bright low-alpha
   pixels are fringe residue -> transparent.
 - alpha < 0.08 -> 0 (low-alpha noise removal).
"""
import os, json
import numpy as np
from PIL import Image

BASE = os.path.expanduser('~/workspace/goals/20/hidden_files/sets/20261209_ipha_hai')
SRC = os.path.join(BASE, '20261209_ipha_hai')
DST = os.path.join(BASE, 'processed')
os.makedirs(DST, exist_ok=True)

MIN_ALPHA = 0.08
PAD_FRAC = 0.07
MIN_SIDE = 700


def out_name(fname):
    # gg_* (scene) -> ih_* per selection list; p_* unchanged
    if fname.startswith('gg_'):
        return 'ih_' + fname[3:]
    return fname


def process(path):
    im = Image.open(path).convert('RGBA')
    arr = np.asarray(im).astype(np.float32)
    obs = arr[:, :, :3]
    alpha = arr[:, :, 3] / 255.0
    dark = obs.min(axis=2) < 200
    alpha = np.where(dark, 1.0, alpha)
    alpha3 = alpha[:, :, None]
    with np.errstate(divide='ignore', invalid='ignore'):
        fg_col = np.where(alpha3 > 1e-3,
                          (obs - 255.0 * (1.0 - alpha3)) / np.maximum(alpha3, 1e-3), obs)
    fg_col = np.clip(fg_col, 0, 255)
    bright = ~dark
    stable = (alpha >= 0.35) & bright
    rgb = np.where(stable[:, :, None], fg_col, obs)
    alpha = np.where(bright & (alpha < 0.35), 0.0, alpha)
    alpha = np.where(alpha < MIN_ALPHA, 0.0, alpha)
    rgba = np.dstack([rgb, (alpha * 255).astype(np.uint8)]).astype(np.uint8)
    out = Image.fromarray(rgba, 'RGBA')
    bbox = out.getbbox()
    if bbox is None:
        return None
    out = out.crop(bbox)
    pad = max(1, round(PAD_FRAC * max(out.width, out.height)))
    padded = Image.new('RGBA', (out.width + 2 * pad, out.height + 2 * pad), (0, 0, 0, 0))
    padded.paste(out, (pad, pad))
    out = padded
    upscaled = False
    if min(out.size) < MIN_SIDE:
        scale = MIN_SIDE / min(out.size)
        out = out.resize((round(out.width * scale), round(out.height * scale)), Image.LANCZOS)
        upscaled = True
    return out, pad, upscaled


def qc_metrics(png):
    arr = np.asarray(png)
    alpha = arr[:, :, 3]
    ys, xs = np.where(alpha > 10)
    margin = min(ys.min(), xs.min(), png.height - 1 - ys.max(), png.width - 1 - xs.max())
    opaque = alpha >= 250
    rgb = arr[:, :, :3].astype(np.int32)
    white_opaque = int((opaque & (rgb.min(axis=2) >= 240)).sum())
    semi = (alpha > 10) & (alpha < 250)
    fringe = int((semi & (rgb.min(axis=2) >= 235)).sum())
    return int(margin), white_opaque, fringe


report = []
for f in sorted(os.listdir(SRC)):
    if not f.endswith('.png'):
        continue
    stem = f[:-4]
    res = process(os.path.join(SRC, f))
    if res is None:
        report.append({'file': stem, 'error': 'empty bbox'})
        print(stem, 'ERROR empty')
        continue
    out, pad, upscaled = res
    oname = out_name(f)
    out_path = os.path.join(DST, oname)
    out.save(out_path, dpi=(120, 120))
    margin, white_opaque, fringe = qc_metrics(out)
    report.append({'file': oname[:-4], 'src_file': stem, 'size': list(out.size),
                   'pad': pad, 'upscaled': upscaled, 'margin_px': margin,
                   'white_opaque_px': white_opaque, 'semi_bright_px': fringe})
    print(f"{oname[:-4]}: {out.size} pad={pad} up={upscaled} margin={margin} white_opaque={white_opaque} semi_bright={fringe}")

with open(os.path.join(BASE, 'process_report.json'), 'w', encoding='utf-8') as fh:
    json.dump(report, fh, ensure_ascii=False, indent=1)
print('total:', len(report))
print('min margin:', min(r['margin_px'] for r in report if 'margin_px' in r))
print('max semi-bright:', max(r['semi_bright_px'] for r in report if 'semi_bright_px' in r))
print('upscaled:', [r['file'] for r in report if r.get('upscaled')])
print('items with zero white_opaque:', [r['file'] for r in report if r.get('white_opaque_px', 1) == 0])
print('min side <700:', [r['file'] for r in report if min(r.get('size', [999, 999])) < 700])
