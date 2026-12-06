#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MK_RULES 15종 매핑 실측 (1205_PA_07).

barobogi/korea-3d-map-site 공개 data/regions.json의 status=open 지역 전체의
b/<code>/block.json을 읽어, 앱의 mkKind()와 같은 첫 일치 규칙으로 분류한다.
결과: 팔자/1205_PA_07/mapping/MK_RULES_15_mapping.csv, mapping_coverage.json
"""
import json, os, re, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_svg import COLORS as COLOR
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

LIVE = 'https://barobogi.github.io/korea-3d-map-site/'
CACHE = '/workspace/work/pa07/probe_regions'
OUT = '/workspace/work/pa07/pkg/mapping'
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)

RULES = [
    ('palace', r'궁|왕궁|행궁|경복|창덕|덕수|창경|경희'),
    ('temple', r'사찰|절|암자|불교|성당|교회|향교|서원'),
    ('museum', r'박물관|미술관|기념관|전시관|과학관|아카이브'),
    ('library', r'도서관|북카페|책방'),
    ('campus', r'대학|캠퍼스|학교|고교|중학|초등'),
    ('stadium', r'경기장|스타디움|체육관|운동장|아레나|돔|야구|축구'),
    ('themepark', r'테마파크|놀이공원|랜드|아쿠아리움|동물원|식물원|워터파크'),
    ('spa', r'온천|스파|찜질|사우나|족욕'),
    ('beach', r'해수욕장|해변|백사장|모래사장|해안'),
    ('bridge', r'대교|교량|다리|출렁다리|구름다리'),
    ('market', r'시장|전통시장|야시장|먹거리|상가|아케이드'),
    ('viewpoint', r'전망대|타워|스카이|야경|정상|봉우리|루프탑'),
    ('park', r'공원|수변|생태|숲|산책|정원|호수'),
    ('station', r'역|교통|환승|지하철|터미널|공항|항구'),
    ('heritage', r'역사|문화재|유적|전통|한옥|성곽|고택|능|묘'),
]
COMPILED = [(k, re.compile(p)) for k, p in RULES]


def kind(cat, rules=COMPILED):
    cat = cat or ''
    for k, rx in rules:
        if rx.search(cat):
            return k
    return 'attraction'


def load(code):
    p = os.path.join(CACHE, f'{code}.json')
    if os.path.exists(p):
        return json.load(open(p, encoding='utf-8'))
    for attempt in range(3):
        try:
            d = urllib.request.urlopen(LIVE + f'b/{code}/block.json', timeout=30).read()
            open(p, 'wb').write(d)
            return json.loads(d)
        except Exception:
            time.sleep(0.8)
    return None


reg = json.load(urllib.request.urlopen(LIVE + 'data/regions.json'))['regions']
open_regions = [r for r in reg if r.get('status') == 'open']
print('open regions', len(open_regions))

with ThreadPoolExecutor(max_workers=4) as ex:
    data = list(ex.map(lambda r: (r, load(r['code'])), open_regions))

count_all = Counter(); count_markers = Counter(); examples = defaultdict(list)
cat_examples = defaultdict(set); rows = 0; skipped = []
reorder_changes = Counter(); reorder_examples = []
rules_fix = [('heritage', re.compile(RULES[14][1]))] + [x for x in COMPILED if x[0] != 'heritage']


def kmarkers(b):
    """앱은 LM.slice(0,40)만 마커로 그린다."""
    if not b:
        return []
    items = b.get('blocks')
    if items:
        return [x for x in items if x.get('coords')][:40]
    items = b.get('landmarks')
    if items:
        return [x for x in items if x.get('coords')][:40]
    return []


for r, b in data:
    if b is None:
        skipped.append(r['code']); continue
    mk = kmarkers(b)
    rows += len(mk)
    for x in mk:
        cat = x.get('category') or x.get('cat') or ''
        k = kind(cat)
        count_all[k] += 1; count_markers[k] += 1
        cat_examples[k].add(cat)
        if len(examples[k]) < 3:
            examples[k].append(f"{r['name']} · {x.get('name')} ({cat})")
        k2 = kind(cat, rules_fix)
        if k2 != k:
            reorder_changes[(k, k2)] += 1
            if len(reorder_examples) < 12:
                reorder_examples.append(f"{r['name']} · {x.get('name')} ({cat}): {k} -> {k2}")

total = sum(count_all.values())
with open(os.path.join(OUT, 'MK_RULES_15_mapping.csv'), 'w', encoding='utf-8') as f:
    f.write('순서,분류키,정규식(mobile/app.html MK_RULES),아이콘(128x128 PNG),핀 색,전국 마커 수(상위40),비중 %,예시(지역·명소·category)\n')
    for i, (k, rx) in enumerate(RULES, 1):
        n = count_all[k]
        f.write('"%d","%s","/%s/","icons/marker_v2/icon_marker_%s.png","%s","%d","%.2f","%s"\n' % (
            i, k, rx.replace('"', '""'), k, COLOR.get(k, ''), n, (100.0 * n / total if total else 0),
            ' / '.join(examples[k])))
    n = count_all['attraction']
    f.write('"%d","attraction(기본값, MK_RULES 밖)","-","icons/marker_v2/icon_marker_attraction.png","%s","%d","%.2f","%s"\n' % (
        len(RULES) + 1, COLOR.get('attraction', ''), n, (100.0 * n / total if total else 0), ' / '.join(examples['attraction'])))

summary = {
    'site': 'barobogi/korea-3d-map-site',
    'open_regions_total': len(open_regions),
    'regions_read': len(open_regions) - len(skipped),
    'skipped_regions': skipped,
    'markers_counted': rows,
    'per_kind': {k: count_all[k] for k, _ in RULES},
    'attraction_fallback': count_all['attraction'],
    'kinds_with_zero': [k for k, _ in RULES if count_all[k] == 0],
    'distinct_categories_per_kind': {k: len(cat_examples[k]) for k, _ in RULES},
    'sample_categories': {k: sorted(cat_examples[k])[:6] for k, _ in RULES},
    'reorder_heritage_before_station': {
        'changed_markers': sum(reorder_changes.values()),
        'by_transition': {f'{a}->{b}': n for (a, b), n in reorder_changes.items()},
        'examples': reorder_examples,
    },
}
json.dump(summary, open(os.path.join(OUT, 'mapping_coverage.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print(json.dumps({k: summary[k] for k in ('regions_read', 'markers_counted', 'per_kind',
                                           'attraction_fallback', 'kinds_with_zero')},
                 ensure_ascii=False, indent=1))
print('reorder', summary['reorder_heritage_before_station']['changed_markers'],
      summary['reorder_heritage_before_station']['by_transition'])
