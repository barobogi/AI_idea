#!/usr/bin/env python3
"""New semester set processing (v4.4, adapted from White Day): v3 border flood-fill bg removal +
white decontamination + low-alpha noise removal + 7% canvas padding.
(v4.4: thr 252/10 + 9x9 closing + drop fg comps <40px; +v4.2 dark-pixel rule.)
Protects interior white/cream objects (only border-connected near-white
is removed) and detached foreground pieces (e.g. wd_fairy_stars pellets).
Output: 120dpi transparent PNG, both sides 700-9800px.
"""
import os, csv, json
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = os.path.expanduser('~/workspace/goals/20/hidden_files/sets/20261202_new_semester_hai')
SRC = os.path.join(BASE, 'out')
DST = os.path.join(BASE, 'processed')
os.makedirs(DST, exist_ok=True)

FEATHER = 2.5
MIN_ALPHA = 0.08   # below this -> fully transparent (noise removal)
PAD_FRAC = 0.07    # pad each side by 7% of bbox max dimension

def process(path):
    im = Image.open(path).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    mn = a.min(axis=2); mx = a.max(axis=2)
    bg_like = (mn >= 252) & ((mx - mn) <= 10)
    # (v4.4) Threshold 252 (not 240): the background is pure ~254 while
    # white subject shading dips to 222-249; at 240 the flood-fill ate
    # whole white regions (bow satin, dog ear/hat, marshmallow top).
    # (v4.3) 9x9 closing of the fg mask seals edge-contour gaps.
    fg0 = ~bg_like
    fg_closed = ndimage.binary_closing(fg0, structure=np.ones((9, 9), dtype=bool), iterations=1)
    bg_like = ~fg_closed
    lab, n = ndimage.label(bg_like)
    border_labels = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border_labels)) if border_labels else np.zeros_like(bg_like)
    fg = ~bg
    # drop isolated fg specks (<40px: JPEG noise in background; real detached
    # parts like fairy pellets are 1000px+)
    lab_fg, n_fg = ndimage.label(fg)
    if n_fg > 1:
        sizes = ndimage.sum_labels(fg, lab_fg, range(1, n_fg + 1))
        tiny = np.where(sizes < 40)[0] + 1
        fg = fg & ~np.isin(lab_fg, tiny)
        bg = ~fg
    d_fg = ndimage.distance_transform_edt(fg)
    d_bg = ndimage.distance_transform_edt(bg)
    signed = d_fg - d_bg
    alpha = np.clip(0.5 + signed / (2 * FEATHER), 0.0, 1.0)
    # --- white decontamination: observed = fg*alpha + 255*(1-alpha)
    # Un-premultiply ONLY where alpha is high enough for the division to
    # stay stable (alpha>=0.35). Bright low-alpha pixels are background
    # residue (JPEG/antialias fringe): make them transparent instead of
    # letting the division blow up to black (v4 bug: black blotches on
    # wd_dog_cake / wd_marshmallow / wd_marshmallow_cup / wd_white_gift_box).
    obs = a
    # Rule A (v4.2): pixels clearly darker than the white background
    # (min channel < 200) are object shading/outline, NOT background blend.
    # The distance-based alpha underestimates coverage in thin features
    # (bow folds, ear tips), so un-premultiplying them pushed them to
    # black. Keep them fully opaque with their observed colour.
    dark = obs.min(axis=2) < 200
    alpha = np.where(dark, 1.0, alpha)
    rgb = obs.copy()
    # Rule B: bright pixels are genuine white-background blends: un-premultiply
    # only where alpha is stable (>=0.35); bright low-alpha pixels are fringe
    # residue -> transparent.
    alpha3 = alpha[:, :, None]
    with np.errstate(divide='ignore', invalid='ignore'):
        fg_col = np.where(alpha3 > 1e-3, (obs - 255.0 * (1.0 - alpha3)) / np.maximum(alpha3, 1e-3), obs)
    fg_col = np.clip(fg_col, 0, 255)
    bright = ~dark
    stable = (alpha >= 0.35) & bright
    rgb = np.where(stable[:, :, None], fg_col, rgb)
    alpha = np.where(bright & (alpha < 0.35), 0.0, alpha)
    # low-alpha noise removal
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
    return out, pad

def qc_metrics(path, png):
    """Return margin px, opaque white px, semi-transparent bright px."""
    arr = np.asarray(png)
    alpha = arr[:, :, 3]
    ys, xs = np.where(alpha > 10)
    margin = min(ys.min(), xs.min(), png.height - 1 - ys.max(), png.width - 1 - xs.max())
    opaque = alpha >= 250
    rgb = arr[:, :, :3].astype(np.int32)
    white_opaque = int((opaque & (rgb.min(axis=2) >= 240)).sum())
    semi = (alpha > 10) & (alpha < 250)
    fringe = int((semi & (rgb.min(axis=2) >= 235)).sum())
    return margin, white_opaque, fringe

report = []
for f in sorted(os.listdir(SRC)):
    if not f.lower().endswith('.jpg'):
        continue
    stem = os.path.splitext(f)[0]
    out_path = os.path.join(DST, stem + '.png')
    res = process(os.path.join(SRC, f))
    if res is None:
        report.append({'file': stem, 'error': 'empty bbox'})
        print(stem, 'ERROR empty')
        continue
    out, pad = res
    out.save(out_path, dpi=(120, 120))
    margin, white_opaque, fringe = qc_metrics(os.path.join(SRC, f), out)
    report.append({'file': stem, 'size': list(out.size), 'pad': pad,
                   'margin_px': int(margin), 'white_opaque_px': white_opaque,
                   'semi_bright_px': fringe})
    print(f"{stem}: {out.size} pad={pad} margin={margin} white_opaque={white_opaque} semi_bright={fringe}")

with open(os.path.join(BASE, 'process_report.json'), 'w', encoding='utf-8') as fh:
    json.dump(report, fh, ensure_ascii=False, indent=1)
print('total:', len(report))
print('min margin:', min(r['margin_px'] for r in report if 'margin_px' in r))
print('max semi-bright:', max(r['semi_bright_px'] for r in report if 'semi_bright_px' in r))
print('items with zero white_opaque:', [r['file'] for r in report if r.get('white_opaque_px', 1) == 0])
