#!/usr/bin/env python3
# 1205_PO_10: 지역별 지형 고도 격자(terrain_m.json.gz) 생성 스크립트
# 원천: Copernicus DEM GLO-30 (30m) — AWS Open Data copernicus-dem-30m 버킷, 무인증 HTTPS.
# 라이선스: Copernicus 자유·개방 라이선스(PO_02에서 원문 실측, ATTRIBUTION.md §2 표기 대상).
# 형식: 기존 terrain_m.json.gz와 동일 (vendor/terrain3d.js 소비 형식)
#   {v,code,n=97,step=1/512°,lon0,lat0(격자 중심),base(격자 최저고도 m),unit='m',
#    h=base64(Int16 LE, 0.1m 상대고도, row0=북), source}
# 사용법: python3 make_terrain.py 11110 47130 ...
import json, math, base64, struct, gzip, sys

N = 97
STEP = 1.0/512.0          # 도 단위 격자 간격 (기존 형식과 동일)
SITE = "https://raw.githubusercontent.com/barobogi/korea-3d-map-site/main"

def region_center(code):
    d = json.loads(__import__('urllib.request',fromlist=['x']).urlopen(f"{SITE}/b/{code}/block.json",timeout=60).read())
    return d["center"][0], d["center"][1], d["name"]

def dem_path(lat, lon):
    ns = f"N{math.floor(lat):02d}" if lat>=0 else f"S{math.ceil(-lat):02d}"
    ew = f"E{math.floor(lon):03d}" if lon>=0 else f"W{math.ceil(-lon):03d}"
    t = f"Copernicus_DSM_COG_10_{ns}_00_{ew}_00_DEM"
    return f"https://copernicus-dem-30m.s3.amazonaws.com/{t}/{t}.tif"

def make(code):
    import numpy as np, rasterio
    from rasterio.windows import from_bounds
    from rasterio.merge import merge as rio_merge
    lon0, lat0, name = region_center(code)
    half = (N-1)/2*STEP
    lon_l, lon_r = lon0-half, lon0+half
    lat_b, lat_t = lat0-half, lat0+half
    # 격자가 1도 타일 경계를 넘으면 필요한 타일을 모두 열람(COG 필요 범위만, 전체 다운로드 아님)
    cols_tiles = sorted(set(int(math.floor(math.floor(x/1.0)*1.0)) for x in (lon_l, lon_r)))
    srcs = []
    for ce in cols_tiles:
        ns = f"N{math.floor(lat_b):02d}" if lat_b>=0 else f"S{math.ceil(-lat_b):02d}"
        ew = f"E{ce:03d}" if ce>=0 else f"W{abs(ce):03d}"
        t = f"Copernicus_DSM_COG_10_{ns}_00_{ew}_00_DEM"
        srcs.append(f"https://copernicus-dem-30m.s3.amazonaws.com/{t}/{t}.tif")
    if len(srcs)==1:
        with rasterio.open(srcs[0]) as ds:
            w = from_bounds(lon_l, lat_b, lon_r, lat_t, ds.transform)
            arr = ds.read(1, window=w).astype("float64")
            tr = ds.window_transform(w)
    else:
        dss = [rasterio.open(s) for s in srcs]
        m, tr0 = rio_merge(dss, bounds=(lon_l, lat_b, lon_r, lat_t))
        for d in dss: d.close()
        arr = m[0].astype("float64"); tr = tr0
    lo = (tr.c, tr.f); dxdy = tr.a, tr.e
    # 격자 좌표(경도 증가=동, 위도 감소=남)로 샘플
    cols = [lon0 - half + STEP*i for i in range(N)]     # u: 서→동
    rows = [lat0 + half - STEP*j for j in range(N)]     # v: 북→남
    fx = (np.array(cols)-lo[0])/dxdy[0]
    fy = (np.array(rows)-lo[1])/dxdy[1]
    assert fx.min()>=0 and fx.max()<=arr.shape[1], f"열 인덱스 범위 밖: {fx.min()}~{fx.max()}"
    assert fy.min()>=0 and fy.max()<=arr.shape[0], f"행 인덱스 범위 밖: {fy.min()}~{fy.max()}"
    i0 = np.floor(fx).astype(int).clip(0, arr.shape[1]-2); j0 = np.floor(fy).astype(int).clip(0, arr.shape[0]-2)
    tx = (fx-i0).clip(0,1); ty = (fy-j0).clip(0,1)
    A = arr[np.ix_(j0,i0)]; B = arr[np.ix_(j0,i0+1)]; C = arr[np.ix_(j0+1,i0)]; D = arr[np.ix_(j0+1,i0+1)]
    grid = (A*(1-ty)[:,None]*(1-tx)[None,:] + B*(1-ty)[:,None]*tx[None,:]
            + C*ty[:,None]*(1-tx)[None,:] + D*ty[:,None]*tx[None,:])
    base = float(grid.min())
    rel = np.clip(np.rint((grid-base)*10.0), -32768, 32767).astype("<i2")
    h = base64.b64encode(rel.tobytes()).decode()
    out = {"v":1, "code":code, "n":N, "step":STEP, "lon0":round(lon0,6), "lat0":round(lat0,6),
           "base":round(base,2), "unit":"m",
           "source":"Copernicus DEM GLO-30 (30m) via AWS copernicus-dem-30m (무인증 열람) — Copernicus 자유·개방 라이선스, ATTRIBUTION.md §2 표기",
           "h":h}
    blob = json.dumps(out, ensure_ascii=False, separators=(",",":")).encode()
    gz = gzip.compress(blob, 9)
    open(f"terrain_{code}.json.gz","wb").write(gz)
    print(f"{code} {name}: gz {len(gz)/1024:.1f} KB (150KB 제한 통과: {len(gz)<=150*1024}), base {base:.1f}m, 최고 {float(grid.max()):.1f}m")
    return grid, base

if __name__ == "__main__":
    for c in sys.argv[1:]:
        make(c)
