#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
1205_PO_12 · '물 명소인데 이동하면 물이 안 보임' 8곳 판정 스크립트
기준: korea-3d-map-site main 317049b6 (b/<코드>/ground_m.json.gz, block.json).
재판정 2026-12-06: 만복 수정 271c7409 이후 main aa4b72e84 기준 28720(2,027m→212m)·50130(14,674m→246m) 재측정.
입력: b/<코드>/ground_m.json.gz (layers.water · layers.stream) + OSM(ODbL, Overpass API)
지오코딩 API 미사용. Overpass 질의는 반경 5km(natural=coastline/water, waterway).
실행: python3 po12_water_audit.py <korea-3d-map-site 저장소 경로>
출력: 지역코드·명소·좌표·OSM 최근접 물 거리(m)·우리 데이터 거리(m)·판정 (TSV, stdout)
판정 기준(도구 산출물 판독용, 법적·지리적 단정 아님):
  - 좌표 오류: OSM에서도 물이 멂(여기선 표기 원칙: 지역 중심과의 이격 근거 병기)
  - 누락: OSM에는 물이 가까운데(≤500m) 우리 데이터에 없음(격차 >500m)
  - 정상: 두 거리가 유사하거나 우리 데이터에 물이 존재
"""
import json, gzip, math, sys, time, urllib.request, urllib.parse

TARGETS = [
    ("28185", 23, "인천신항"),
    ("28720", 8, "콩돌 해안"),
    ("12850", 16, "명사십리해수욕장"),
    ("50130", 2, "성산일출해양도립공원"),
    ("11215", 15, "군자교 생태공원 & 중랑천 산책로"),
    ("26170", 18, "부산항 전도등"),
    ("28710", 1, "강화도"),
    ("48125", 11, "청량산해양전망대"),
]
RADIUS = 5000

def seg_dist(px, py, ax, ay, bx, by):
    vx, vy = bx - ax, by - ay
    L2 = vx * vx + vy * vy
    if L2 <= 0:
        return math.hypot(px - ax, py - ay)
    t = max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / L2))
    return math.hypot(px - (ax + t * vx), py - (ay + t * vy))

def nearest_water_ours(g, lon, lat):
    """우리 데이터: water 폴리곤 + stream 세그먼트까지 최근접 거리(로컬 m)."""
    clon, clat = g["center"]
    kx = 111320.0 * math.cos(math.radians(clat))
    x = (lon - clon) * kx
    y = (lat - clat) * 110540.0
    best = None
    for key in ("water", "stream"):
        for f in g["layers"].get(key, []):
            pts = [(f[i], f[i + 1]) for i in range(0, len(f) - 1, 2)]
            for px, py in pts:
                d = math.hypot(px - x, py - y)
                if best is None or d < best:
                    best = d
            for i in range(len(pts) - 1):
                d = seg_dist(x, y, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1])
                if d < best:
                    best = d
    return best

def nearest_water_osm(lat, lon, radius=RADIUS):
    q = (f'[out:json][timeout:90];(way["natural"="coastline"](around:{radius},{lat},{lon});'
         f'way["natural"="water"](around:{radius},{lat},{lon});'
         f'way["waterway"](around:{radius},{lat},{lon}););out geom;')
    data = urllib.parse.urlencode({"data": q}).encode()
    last = None
    for ep in ("https://overpass-api.de/api/interpreter",
               "https://overpass.kumi.systems/api/interpreter"):
        try:
            req = urllib.request.Request(
                ep, data=data,
                headers={"User-Agent": "po12-water-audit/1.0 (ODbL attribution required)"})
            r = json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as e:  # 다음 엔드포인트로
            last = e
            time.sleep(5)
            continue
        kx = 111320.0 * math.cos(math.radians(lat))
        best, name = None, None
        for el in r.get("elements", []):
            if el.get("type") != "way":
                continue
            geo = el.get("geometry") or []
            if not geo:
                continue
            tags = el.get("tags", {})
            pts = [((g["lon"] - lon) * kx, (g["lat"] - lat) * 110540.0) for g in geo]
            closed = len(pts) > 2 and abs(pts[0][0] - pts[-1][0]) < 1e-9 and abs(pts[0][1] - pts[-1][1]) < 1e-9
            inside = False
            if closed and tags.get("natural") == "water":
                cnt = 0
                for i in range(len(pts) - 1):
                    (x1, y1), (x2, y2) = pts[i], pts[i + 1]
                    if (y1 > 0) != (y2 > 0):
                        tx = (x2 - x1) * (0 - y1) / (y2 - y1) + x1
                        if tx > 0:
                            cnt += 1
                inside = cnt % 2 == 1
            label = tags.get("name") or tags.get("natural") or tags.get("waterway")
            for i in range(len(pts)):
                d = math.hypot(pts[i][0], pts[i][1])
                if best is None or d < best:
                    best, name = d, label
            for i in range(len(pts) - 1):
                d = seg_dist(0, 0, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1])
                if d < best:
                    best, name = d, label
            if inside:
                return 0.0, label or "natural=water"
        if best is not None:
            return best, name
    raise RuntimeError(f"Overpass 질의 실패: {last}")

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    print("code\tno\tname\tlat,lon\tosm_m\tnearest_osm\tours_m\tjudgment")
    for code, no, name in TARGETS:
        with open(f"{root}/b/{code}/block.json", encoding="utf-8") as fh:
            blk = [b for b in json.load(fh)["blocks"] if b["no"] == no][0]
        lon, lat = blk["coords"]
        with gzip.open(f"{root}/b/{code}/ground_m.json.gz", "rt", encoding="utf-8") as fh:
            g = json.load(fh)
        ours = nearest_water_ours(g, lon, lat)
        try:
            osm, label = nearest_water_osm(lat, lon)
        except Exception as e:
            print(f"{code}\t{no}\t{name}\t{lat:.6f},{lon:.6f}\t(?)\t{e}\t{ours and round(ours)}\t(?)")
            continue
        if ours is None:
            judg = "누락"
        elif osm <= 500 and ours - osm > 500:
            judg = "누락"
        elif ours <= 500:
            judg = "정상"
        elif osm > 2000:
            judg = "좌표 오류(?)"
        else:
            judg = "정상(?)"
        print(f"{code}\t{no}\t{name}\t{lat:.6f},{lon:.6f}\t{round(osm)}\t{label}\t{round(ours)}\t{judg}")

if __name__ == "__main__":
    main()
