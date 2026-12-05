#!/usr/bin/env python3
"""Dark-background contact sheet for visual QC of processed PNGs."""
import os
from PIL import Image, ImageDraw

BASE = os.path.expanduser('~/workspace/goals/20/hidden_files/sets/20261207_cheongmyeong_hai')
SRC = os.path.join(BASE, 'processed')
CELL = 300
COLS = 8
BG = (34, 34, 34)
files = sorted(f for f in os.listdir(SRC) if f.endswith('.png'))
rows = (len(files) + COLS - 1) // COLS
sheet = Image.new('RGB', (COLS * CELL, rows * CELL), BG)
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(os.path.join(SRC, f)).convert('RGBA')
    im.thumbnail((CELL - 16, CELL - 28))
    x = (i % COLS) * CELL + (CELL - im.width) // 2
    y = (i // COLS) * CELL + (CELL - 28 - im.height) // 2 + 4
    sheet.paste(im, (x, y), im)
    d.text(((i % COLS) * CELL + 8, (i // COLS) * CELL + CELL - 22), f[:-4], fill=(255, 255, 255))
sheet.save(os.path.join(BASE, 'contact_dark.png'))
print('saved', sheet.size, len(files), 'items')
