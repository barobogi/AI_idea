#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""명소 마커 아이콘 15종(+1 예비) 원본 벡터 소스 생성기 — 1205_PA_07.

외부 아이콘·폰트·이미지를 쓰지 않는다. 이 스크립트가 만드는 도형 값(SVG path,
circle, rect)만으로 128x128 아이콘을 구성한다. 결과: icons/svg/*.svg
랜더링은 render_png.py (Chromium)가 담당한다.

좌표계: viewBox 0 0 128 128. 핀 머리 중심 (64,50) r=40, 꼬리 끝 (64,123).
엠블럼 안전 영역: x 30..98, y 20..82 (흰색 단색, 선 두께 6~9).
"""
import os
import math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg')

# 분류별 핀 색(자체 지정). 모두 중간 명도라 흰 엠블럼 대비가 확보된다.
COLORS = {
    'palace':    '#4B4FA8',
    'temple':    '#8A4E9E',
    'museum':    '#A9762F',
    'library':   '#2C7A69',
    'campus':    '#3268BC',
    'stadium':   '#C4473C',
    'themepark': '#C14E93',
    'spa':       '#2D97A3',
    'beach':     '#3FA9D6',
    'bridge':    '#6D7684',
    'market':    '#C67A22',
    'viewpoint': '#3F4A57',
    'park':      '#3C8A4E',
    'station':   '#2A4E86',
    'heritage':  '#7C4A2F',
    'attraction': '#6B57B8',   # MK_RULES 밖 기본값(예비 1종)
}


def hex2rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(h, target, t):
    r, g, b = hex2rgb(h)
    tr, tg, tb = target
    return '#%02X%02X%02X' % (round(r + (tr - r) * t), round(g + (tg - g) * t), round(b + (tb - b) * t))


def lighter(h, t):
    return mix(h, (255, 255, 255), t)


def darker(h, t):
    return mix(h, (0, 0, 0), t)


def f(x):
    """자릿수 정리(파일 크기·가독성)."""
    s = ('%.2f' % x).rstrip('0').rstrip('.')
    return s if s else '0'


# ── 공통 조각 ────────────────────────────────────────────────────────────────
PIN_PATH = ('M64 123 C64 123 24 86 24 50 A40 40 0 1 1 104 50 C104 86 64 123 64 123 Z')


def rect(x, y, w, h, rx=0):
    r = ' rx="%s"' % f(rx) if rx else ''
    return '<rect x="%s" y="%s" width="%s" height="%s"%s/>' % (f(x), f(y), f(w), f(h), r)


def line(x1, y1, x2, y2, w):
    return ('<path d="M%s %s L%s %s" stroke="#FFFFFF" stroke-width="%s" '
            'stroke-linecap="round"/>' % (f(x1), f(y1), f(x2), f(y2), f(w)))


def poly(points):
    return '<polygon points="%s"/>' % ' '.join('%s,%s' % (f(x), f(y)) for x, y in points)


def path(d, fill=True, w=0):
    if fill:
        return '<path d="%s"/>' % d
    return ('<path d="%s" fill="none" stroke="#FFFFFF" stroke-width="%s" '
            'stroke-linecap="round" stroke-linejoin="round"/>' % (d, f(w)))


def circle(cx, cy, r):
    return '<circle cx="%s" cy="%s" r="%s"/>' % (f(cx), f(cy), f(r))


def ring(cx, cy, r, w):
    return ('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#FFFFFF" '
            'stroke-width="%s"/>' % (f(cx), f(cy), f(r), f(w)))


def ellipse(cx, cy, rx, ry, w=None):
    if w:
        return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="#FFFFFF" '
                'stroke-width="%s"/>' % (f(cx), f(cy), f(rx), f(ry), f(w)))
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s"/>' % (f(cx), f(cy), f(rx), f(ry))


def sector(cx, cy, r, a0, a1):
    """반지름 r의 부채꼴(중심에서 호까지) — 우산·부챗살용."""
    a0r, a1r = math.radians(a0), math.radians(a1)
    x0, y0 = cx + r * math.cos(a0r), cy + r * math.sin(a0r)
    x1, y1 = cx + r * math.cos(a1r), cy + r * math.sin(a1r)
    large = 1 if abs(a1 - a0) > 180 else 0
    return 'M%s %s L%s %s A%s %s 0 %d 1 %s %s Z' % (
        f(cx), f(cy), f(x0), f(y0), f(r), f(r), large, f(x1), f(y1))


# ── 분류별 엠블럼 ────────────────────────────────────────────────────────────
def e_palace():
    """궁·왕궁·행궁 — 겹처마 전각(기둥 3개)."""
    return ''.join([
        path('M38 33 Q50 25 64 25 Q78 25 90 33 L86 39 Q75 34 64 34 Q53 34 42 39 Z'),
        path('M24 49 C28 42 40 37 64 37 C88 37 100 42 104 49 L96 55 '
             'C88 47 77 45 64 45 C51 45 40 47 32 55 Z'),
        rect(40, 57, 8, 15, 2),
        rect(60, 57, 8, 15, 2),
        rect(80, 57, 8, 15, 2),
        rect(33, 73, 62, 6, 2.5),
    ])


def e_temple():
    """사찰·절·암자·성당·교회·향교·서원 — 보륜이 달린 다층 석탑."""
    return ''.join([
        line(64, 14, 64, 28, 5),
        circle(64, 13, 3.5),
        circle(64, 22, 2.6),
        poly([(36, 27), (92, 27), (86, 35), (42, 35)]),
        rect(55, 38, 18, 5, 1.5),
        poly([(41, 45), (87, 45), (81, 53), (47, 53)]),
        rect(56, 56, 16, 5, 1.5),
        poly([(46, 63), (82, 63), (76, 70), (52, 70)]),
        rect(51, 72, 26, 7, 2.5),
    ])


def e_museum():
    """박물관·미술관·기념관·전시관 — 고전 건축 파사드(박공 + 열주)."""
    return ''.join([
        poly([(64, 25), (99, 44), (29, 44)]),
        rect(31, 47, 66, 5, 2),
        rect(36, 55, 7, 17, 1.5),
        rect(50, 55, 7, 17, 1.5),
        rect(64, 55, 7, 17, 1.5),
        rect(78, 55, 7, 17, 1.5),
        rect(29, 74, 70, 6, 3),
    ])


def e_library():
    """도서관·북카페·책방 — 펼친 책."""
    return ''.join([
        path('M62 38 C53 31 44 29 34 30 L34 67 C44 65 54 67 62 73 Z'),
        path('M66 38 C75 31 84 29 94 30 L94 67 C84 65 74 67 66 73 Z'),
    ])


def e_campus():
    """대학·캠퍼스·학교 — 학사모와 술(맞은편 술)."""
    return ''.join([
        path('M44 51 L44 64 C44 72 84 72 84 64 L84 51 Z'),
        poly([(64, 27), (101, 43), (64, 59), (27, 43)]),
        line(90, 47, 90, 63, 4),
        circle(90, 67, 4.5),
    ])


def e_stadium():
    """경기장·체육관·운동장 — 관중석이 깊은 경기장 타원."""
    return ''.join([
        '<path fill-rule="evenodd" d="M64 28 C84 28 99 38 99 51 C99 65 84 74 64 74 '
        'C44 74 29 65 29 51 C29 38 44 28 64 28 Z '
        'M64 36 C50 36 39 42 39 51 C39 60 50 65 64 65 C78 65 89 60 89 51 '
        'C89 42 78 36 64 36 Z"/>',
    ])


def e_themepark():
    """테마파크·놀이공원·동물원·식물원·아쿠아리움 — 관람차."""
    parts = [ring(64, 44, 23, 7.5)]
    for k in range(6):
        a = math.radians(30 + 60 * k)
        parts.append(line(64, 44, 64 + 23 * math.cos(a), 44 + 23 * math.sin(a), 4.5))
    for k in range(6):
        a = math.radians(k * 60)
        parts.append(circle(64 + 23 * math.cos(a), 44 + 23 * math.sin(a), 5))
    parts.append(circle(64, 44, 6))
    parts += [line(64, 50, 51, 79, 6.5), line(64, 50, 77, 79, 6.5), line(47, 80, 81, 80, 5)]
    return ''.join(parts)


def e_spa():
    """온천·스파·찜질·사우나 — 김이 나는 욕조."""
    return ''.join([
        path('M50 53 C45 46 53 41 49 33 C47 28 50 25 53 23', fill=False, w=6),
        path('M64 49 C59 42 67 37 63 29 C61 24 64 21 67 19', fill=False, w=6),
        path('M78 53 C73 46 81 41 77 33 C75 28 78 25 81 23', fill=False, w=6),
        path('M38 62 L90 62 C90 74 79 80 64 80 C49 80 38 74 38 62 Z'),
    ])


def e_beach():
    """해수욕장·해변·백사장·해안 — 부챗살 파라솔과 파도."""
    parts = []
    cx, cy, r = 64, 42, 30
    for a0, a1 in [(-176, -124), (-120, -60), (-56, -4)]:
        parts.append(path(sector(cx, cy, r, a0, a1)))
    parts += [
        line(64, 40, 64, 70, 6),
        path('M26 81 C34 75 42 75 50 81 C58 87 66 87 74 81 C81 76 89 76 96 80',
             fill=False, w=5),
    ]
    return ''.join(parts)


def e_bridge():
    """대교·교량·다리·출렁다리 — 주탑과 케이블이 있는 다리."""
    return ''.join([
        path('M39 30 C50 48 78 48 89 30', fill=False, w=5),
        line(39, 30, 20, 58, 5),
        line(89, 30, 108, 58, 5),
        rect(35, 27, 8, 41, 2),
        rect(85, 27, 8, 41, 2),
        rect(18, 58, 92, 7, 2.5),
        line(52, 40, 52, 58, 3.5),
        line(64, 45, 64, 58, 3.5),
        line(76, 40, 76, 58, 3.5),
    ])


def e_market():
    """시장·전통시장·야시장·먹거리·상가 — 손잡이가 달린 장바구니."""
    return ''.join([
        path('M50 50 C50 31 78 31 78 50', fill=False, w=6),
        '<path fill-rule="evenodd" d="M30 50 H98 L89 78 H39 Z '
        'M39 58 H89 V62 H39 Z M42 66 H86 V70 H42 Z"/>',
    ])


def e_viewpoint():
    """전망대·타워·스카이·야경·정상 — 전망용 쌍안경."""
    return ''.join([
        '<path fill-rule="evenodd" d="M38 38 H54 A10 10 0 0 1 64 48 V62 A10 10 0 0 1 54 72 '
        'H38 A10 10 0 0 1 28 62 V48 A10 10 0 0 1 38 38 Z '
        'M43 45 A7 7 0 1 0 43 59 A7 7 0 1 0 43 45 Z"/>',
        '<path fill-rule="evenodd" d="M74 38 H90 A10 10 0 0 1 100 48 V62 A10 10 0 0 1 90 72 '
        'H74 A10 10 0 0 1 64 62 V48 A10 10 0 0 1 74 38 Z '
        'M85 45 A7 7 0 1 0 85 59 A7 7 0 1 0 85 45 Z"/>',
        rect(56, 46, 16, 14, 5),
    ])


def e_park():
    """공원·수변·생태·숲·산책·정원 — 나무."""
    return ''.join([
        circle(46, 49, 13),
        circle(82, 49, 13),
        circle(64, 40, 21),
        path('M57 58 L71 58 L71 74 C71 78 57 78 57 74 Z'),
        line(44, 80, 84, 80, 6),
    ])


def e_station():
    """역·교통·환승·지하철·터미널·공항·항구 — 정면에서 본 전동차."""
    body = ('<path fill-rule="evenodd" d="M52 26 H76 A14 14 0 0 1 90 40 V64 A8 8 0 0 1 82 72 '
            'H46 A8 8 0 0 1 38 64 V40 A14 14 0 0 1 52 26 Z '
            'M46 36 H58 A4 4 0 0 1 62 40 V48 A4 4 0 0 1 58 52 H46 A4 4 0 0 1 42 48 V40 '
            'A4 4 0 0 1 46 36 Z '
            'M70 36 H82 A4 4 0 0 1 86 40 V48 A4 4 0 0 1 82 52 H70 A4 4 0 0 1 66 48 V40 '
            'A4 4 0 0 1 70 36 Z"/>')
    return ''.join([
        body,
        line(50, 80, 78, 80, 5),
        line(54, 87, 74, 87, 4),
    ])


def e_heritage():
    """역사·문화재·유적·한옥·성곽·고택·능 — 기와지붕 한옥."""
    return ''.join([
        path('M24 49 Q30 34 46 31 Q55 29 64 29 Q73 29 82 31 Q98 34 104 49 L95 53 '
             'Q86 42 74 41 Q69 40 64 40 Q59 40 54 41 Q42 42 33 53 Z'),
        line(46, 31, 82, 31, 4),
        '<path fill-rule="evenodd" d="M40 58 H88 V75 H40 Z M55 65 H73 V75 H55 Z"/>',
        rect(34, 75, 60, 5, 2),
    ])


def e_attraction():
    """기본값(예비) — 별."""
    pts = []
    cx, cy, R, r = 64, 50, 27, 11.5
    for k in range(10):
        rr = R if k % 2 == 0 else r
        a = math.radians(-90 + 36 * k)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts)


EMBLEMS = {
    'palace': e_palace, 'temple': e_temple, 'museum': e_museum, 'library': e_library,
    'campus': e_campus, 'stadium': e_stadium, 'themepark': e_themepark, 'spa': e_spa,
    'beach': e_beach, 'bridge': e_bridge, 'market': e_market, 'viewpoint': e_viewpoint,
    'park': e_park, 'station': e_station, 'heritage': e_heritage, 'attraction': e_attraction,
}

# MK_RULES 순서(앱 정의와 동일). 15종 + 기본값 attraction.
ORDER = ['palace', 'temple', 'museum', 'library', 'campus', 'stadium', 'themepark',
         'spa', 'beach', 'bridge', 'market', 'viewpoint', 'park', 'station',
         'heritage', 'attraction']


def build(name):
    c = COLORS[name]
    gid = 'g_' + name
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
<defs>
<linearGradient id="{gid}" x1="0.34" y1="0.02" x2="0.66" y2="0.98">
<stop offset="0" stop-color="{lighter(c, 0.22)}"/>
<stop offset="0.46" stop-color="{c}"/>
<stop offset="1" stop-color="{darker(c, 0.20)}"/>
</linearGradient>
<linearGradient id="{gid}_rim" x1="0" y1="0" x2="0.3" y2="1">
<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.55"/>
<stop offset="0.55" stop-color="#FFFFFF" stop-opacity="0.12"/>
<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
</linearGradient>
</defs>
<path d="{PIN_PATH}" fill="url(#{gid})"/>
<path d="M64 11 C83 11 99 25 103 44 A40 40 0 0 0 26 47 C29 26 44 11 64 11 Z" fill="url(#{gid}_rim)"/>
<g fill="#FFFFFF">{EMBLEMS[name]()}</g>
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in ORDER:
        with open(os.path.join(OUT, f'icon_marker_{name}.svg'), 'w', encoding='utf-8') as fh:
            fh.write(build(name))
    print('wrote', len(ORDER), 'svg ->', OUT)


if __name__ == '__main__':
    main()
