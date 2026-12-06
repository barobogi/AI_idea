#!/usr/bin/env python3
# make_ground.py — 47130(경주) ground_m.json.gz 생성
# 지시: 1205_PO_08 (만복, 댓글 7429114036) — OSM(ODbL)에서 받아 ground_m 형식으로
# 출처: OpenStreetMap contributors (ODbL) — api.openstreetmap.org 0.6/map
# 형식 기준: b/11110/ground_m.json.gz 실측 (v=1, center, unit "m (east, north)",
#   layers 10종 ring 평면 [e,n,...] 정수 미터, center 기준 상대좌표, ±9000m)
# 사용: 아래 BBOX 4분할로 OSM API에서 받은 osm_{NW,NE,SW,SE}.xml.gz가 있어야 함
#   curl -H "Accept-Encoding: gzip" "https://api.openstreetmap.org/api/0.6/map?bbox=<b>" -o osm_NW.xml.gz
import gzip, json, math, os, sys
from xml.etree import ElementTree as ET

CODE = sys.argv[1] if len(sys.argv)>1 else '47130'
LON0, LAT0 = float(sys.argv[2]) if len(sys.argv)>2 else 129.2099, float(sys.argv[3]) if len(sys.argv)>3 else 35.8351
LIM = 9000  # 11110 실측: 좌표 범위 ±9000m (18km 사각)
KX = 111320.0*math.cos(math.radians(LAT0))
KY = 110540.0

PARTS = []
for name in ['NW','NE','SW','SE']:
    p = f'osm_{name}.xml.gz'
    if os.path.exists(p): PARTS.append(p)
assert PARTS, "osm_*.xml.gz 필요: OSM API 0.6/map 결과 4분할"

nodes = {}; ways = []
for p in PARTS:
    with gzip.open(p,'rb') as f:
        for ev, el in ET.iterparse(f, events=('end',)):
            if el.tag=='node': nodes[el.get('id')]=(float(el.get('lon')),float(el.get('lat'))); el.clear()
            elif el.tag=='way':
                refs=[]; tags={}
                for ch in el:
                    if ch.tag=='nd': refs.append(ch.get('ref'))
                    elif ch.tag=='tag': tags[ch.get('k')]=ch.get('v')
                ways.append((tags,refs)); el.clear()
            elif el.tag=='relation': el.clear()

def xy(lon, lat): return ((lon-LON0)*KX, (lat-LAT0)*KY)

def clip_poly(ring):
    # Sutherland-Hodgman: [-LIM,LIM] 사각 클리핑
    out = ring
    for ax in (0,1):
        for side in (LIM,-LIM):
            inp = out; out = []
            if not inp: return []
            for i in range(len(inp)):
                cur, prv = inp[i], inp[i-1]
                ci, pi = cur[ax], prv[ax]
                cin = ci<=side if side==LIM else ci>=side
                pin = pi<=side if side==LIM else pi>=side
                if cin != pin:
                    t=(side-pi)/(ci-pi); p=[prv[j]+(cur[j]-prv[j])*t for j in (0,1)]; p[ax]=side; out.append(p)
                if cin: out.append(cur)
    return out

POLY_LU = {'residential','commercial','industrial','retail','cemetery','religious','education','institutional','quarry','construction','military'}
GRN = lambda t: (('leisure' in t and t['leisure'] in {'park','garden','golf_course','playground','pitch'})
  or ('natural' in t and t['natural'] in {'grass','scrub','grassland','wetland','fell'})
  or ('landuse' in t and t['landuse'] in {'grass','village_green','meadow'}))
POLY_LAND = lambda t: 'landuse' in t and t['landuse'] in POLY_LU
WAT = lambda t: (('natural' in t and t['natural']=='water') or ('landuse' in t and t['landuse'] in {'reservoir','basin'}) or ('water' in t))
STREAMS = {'stream','river','canal','drain','ditch','wadi'}
MAJOR = {'motorway','trunk','primary','motorway_link','trunk_link','primary_link'}
ROADS = {'secondary','tertiary','secondary_link','tertiary_link'}
MINOR = {'residential','unclassified','living_street','pedestrian','road'}
SVC = {'service','track','footway','path','cycleway'}
SAND = lambda t: ('natural' in t and t['natural'] in {'sand','beach','bare_rock','scree','shingle'})
WOOD = lambda t: (('natural' in t and t['natural']=='wood') or ('landuse' in t and t['landuse']=='forest'))

layers = {k: [] for k in ['landuse','green','water','stream','major','road','minor','svc','sand','forest']}
seen = set()
for tags, refs in ways:
    wid = tuple(refs)
    if wid in seen: continue
    seen.add(wid)
    if not refs or any(r not in nodes for r in refs): continue
    coords = [xy(nodes[r][0], nodes[r][1]) for r in refs]
    closed = refs[0]==refs[-1] and len(refs)>3
    if closed:
        if WAT(tags): k='water'
        elif GRN(tags): k='green'
        elif POLY_LAND(tags): k='landuse'
        elif WOOD(tags): k='forest'
        elif SAND(tags): k='sand'
        else: k=None
        if k:
            src = coords[:-1]
            if len(src)<3: continue
            cp = clip_poly(src)
            if len(cp)<3: continue
            layers[k].append([int(round(c)) for p in cp for c in p])
    else:
        if 'waterway' in tags and tags['waterway'] in STREAMS: k='stream'
        elif 'highway' in tags:
            h=tags['highway']
            k = 'major' if h in MAJOR else 'road' if h in ROADS else 'minor' if h in MINOR else 'svc' if h in SVC else None
        else: k=None
        if k:
            vis=[(round(x),round(y)) for x,y in coords if -LIM<=x<=LIM and -LIM<=y<=LIM]
            if len(vis)>=2: layers[k].append([c for p in vis for c in p])

out = {"v":1, "center":[LON0, LAT0], "unit":"m (east, north)",
       "source":"OpenStreetMap contributors (ODbL)", "layers":layers}
blob = json.dumps(out, ensure_ascii=False, separators=(',',':'))
open(f'ground_m.json.gz','wb').write(gzip.compress(blob.encode()))
print("layers:", {k: len(v) for k,v in layers.items()})
