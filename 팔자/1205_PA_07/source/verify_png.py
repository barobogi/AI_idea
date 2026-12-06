#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""128x128 / RGBA / 투명 배경 검증 (1205_PA_07).

검사 항목(아이콘마다 전수):
 1. 파일이 PNG이고 크기가 정확히 128x128인가
 2. 색 모드가 RGBA(알파 채널 있음)인가
 3. 모서리 4점과 배경 영역의 알파가 0(완전 투명)인가
 4. 알파 0 픽셀이 실제로 존재하고, 완전 불투명 픽셀도 존재하는가
 5. 그려진 영역이 캔버스를 벗어나지 않고(잘림 없음) 여백이 남는가
 6. 꼬리(아래 중앙)가 불투명해 지도 위 하단 기준점이 성립하는가
결과는 JSON으로 저장한다.
"""
import json
import os
import sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_DIR = os.path.join(HERE, '..', 'icons')
OUT_JSON = os.path.join(HERE, '..', 'verify', 'png_verify.json')

EXPECTED = ['palace', 'temple', 'museum', 'library', 'campus', 'stadium', 'themepark',
            'spa', 'beach', 'bridge', 'market', 'viewpoint', 'park', 'station',
            'heritage']  # MK_RULES 15종
OPTIONAL = ['attraction']  # MK_RULES 밖 기본값(예비)


def check(path):
    r = {'file': os.path.basename(path), 'checks': {}}
    im = Image.open(path)
    r['format'], r['mode'], r['size'] = im.format, im.mode, list(im.size)
    im = im.convert('RGBA')
    w, h = im.size
    px = im.load()
    corners = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
    a = im.getchannel('A')
    hist = a.histogram()
    transparent = hist[0]
    opaque = hist[255]
    partial = sum(hist[1:255])
    bbox = im.getbbox()
    tail = px[64, 120]
    edge_touch = (bbox[0] <= 0 or bbox[1] <= 0 or bbox[2] >= w or bbox[3] >= h)
    c = r['checks']
    c['png'] = r['format'] == 'PNG'
    c['size_128'] = list(im.size) == [128, 128]
    c['rgba'] = r['mode'] == 'RGBA'
    c['corners_transparent'] = all(p[3] == 0 for p in corners)
    c['has_transparent_px'] = transparent > 0
    c['has_opaque_px'] = opaque > 0
    c['not_clipped'] = not edge_touch
    c['tail_opaque'] = tail[3] > 0
    r['stats'] = {'transparent_px': transparent, 'opaque_px': opaque, 'partial_px': partial,
                  'alpha_coverage_pct': round(100.0 * (w * h - transparent) / (w * h), 2),
                  'bbox': bbox, 'corner_alphas': [p[3] for p in corners],
                  'tail_alpha': tail[3]}
    r['pass'] = all(c.values())
    return r


def main():
    report = {'criterion': '128x128 PNG / RGBA / transparent background', 'icons': [],
              'required': EXPECTED, 'optional': OPTIONAL}
    for name in EXPECTED + OPTIONAL:
        p = os.path.join(PNG_DIR, 'icon_marker_%s.png' % name)
        if not os.path.exists(p):
            report['icons'].append({'file': os.path.basename(p), 'pass': False,
                                    'error': 'missing'})
            continue
        report['icons'].append(check(p))
    req = [i for i in report['icons'] if i.get('file', '').replace('icon_marker_', '').replace('.png', '') in EXPECTED]
    report['required_total'] = len(EXPECTED)
    report['required_pass'] = sum(1 for i in req if i.get('pass'))
    report['all_required_pass'] = report['required_pass'] == len(EXPECTED)
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    for i in report['icons']:
        print(('PASS' if i.get('pass') else 'FAIL'), i['file'], i.get('stats', {}).get('alpha_coverage_pct'))
    print('required', report['required_pass'], '/', report['required_total'],
          '->', 'ALL PASS' if report['all_required_pass'] else 'FAIL')
    return 0 if report['all_required_pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
