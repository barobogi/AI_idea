#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SVG -> 128x128 투명 PNG 랜더러 (1205_PA_07).

외부 이미지를 쓰지 않는다. 원본 SVG를 Chromium(Playwright)으로 그려
배경 투명(omitBackground) 상태로 128x128 픽셀을 PNG로 저장한다.
"""
import os
import sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR = os.path.join(HERE, 'svg')
PNG_DIR = os.path.join(HERE, '..', 'icons')


def main():
    os.makedirs(PNG_DIR, exist_ok=True)
    names = sorted(n[:-4] for n in os.listdir(SVG_DIR) if n.endswith('.svg'))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 128, 'height': 128}, device_scale_factor=1)
        for name in names:
            svg = open(os.path.join(SVG_DIR, name + '.svg'), encoding='utf-8').read()
            pg.set_content(
                '<html><head><style>html,body{margin:0;padding:0;background:transparent;'
                'width:128px;height:128px;overflow:hidden}svg{display:block}</style></head>'
                '<body>' + svg + '</body></html>')
            pg.wait_for_timeout(120)
            out = os.path.join(PNG_DIR, name + '.png')
            pg.screenshot(path=out, clip={'x': 0, 'y': 0, 'width': 128, 'height': 128},
                          omit_background=True, animations='disabled')
            print('rendered', out)
        b.close()
    print('done', len(names))


if __name__ == '__main__':
    main()
