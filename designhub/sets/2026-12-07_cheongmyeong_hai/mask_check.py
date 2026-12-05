#!/usr/bin/env python3
"""Overlay removed-as-background pixels in red on the original (mask integrity check)."""
import os
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = os.path.expanduser('~/workspace/goals/20/hidden_files/sets/20261207_cheongmyeong_hai')
SRC = os.path.join(BASE, 'out')

def removed_mask(path):
    im = Image.open(path).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    mn = a.min(axis=2); mx = a.max(axis=2)
    bg_like = (mn >= 252) & ((mx - mn) <= 10)
    fg0 = ~bg_like
    fg_closed = ndimage.binary_closing(fg0, structure=np.ones((9, 9), dtype=bool), iterations=1)
    bg_like = ~fg_closed
    lab, n = ndimage.label(bg_like)
    border_labels = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border_labels)) if border_labels else np.zeros_like(bg_like)
    fg = ~bg
    lab_fg, n_fg = ndimage.label(fg)
    if n_fg > 1:
        sizes = ndimage.sum_labels(fg, lab_fg, range(1, n_fg + 1))
        tiny = np.where(sizes < 40)[0] + 1
        fg = fg & ~np.isin(lab_fg, tiny)
        bg = ~fg
    return im, bg

items = ['p_peach_blossom_branch', 'p_shepherds_purse', 'p_pansy', 'p_mugwort_bunch', 'p_doreup_jeon', 'p_cherry_plate', 'p_cheongmyeong_calendar', 'p_tree_nametag', 'cm_girl_peach_blossom', 'cm_couple_pear_photo', 'p_floral_parasol', 'p_willow_branch']
tiles = []
for stem in items:
    im, bg = removed_mask(os.path.join(SRC, stem + '.jpg'))
    arr = np.asarray(im).copy()
    # red overlay where removed
    arr[bg] = (255, 0, 0)
    ov = Image.fromarray(arr)
    ov.thumbnail((480, 480))
    tiles.append((stem, ov))

W = 480 * 4
H = 480 * 3 + 40
sheet = Image.new('RGB', (W, H), (255, 255, 255))
from PIL import ImageDraw
d = ImageDraw.Draw(sheet)
for i, (stem, ov) in enumerate(tiles):
    x = (i % 4) * 480 + (480 - ov.width) // 2
    y = (i // 4) * 500 + 10
    sheet.paste(ov, (x, y))
    d.text(((i % 4) * 480 + 8, (i // 4) * 500 + 480), stem, fill=(0, 0, 0))
sheet.save(os.path.join(BASE, 'mask_check.png'))
print('saved', sheet.size)
