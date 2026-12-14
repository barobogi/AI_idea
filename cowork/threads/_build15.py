# -*- coding: utf-8 -*-
import sys, csv
sys.path.insert(0, "/workspace/threads_trend")
from _rows15 import R, COUNTRIES

OUT = "/workspace/threads_trend/threads_trend_2026-12-14_15시.csv"
with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["검색어","국가","계정","게시물ID","시간표기","좋아요","댓글","판정","요약","URL"])
    for (s,c,u,pid,t,l,cm,v,note) in R:
        url = "https://www.threads.com/@%s/post/%s" % (u, pid) if (u and pid) else ""
        w.writerow([s,c,u,pid,t,l,cm,v,note,url])
import os
print(OUT, os.path.getsize(OUT), "bytes", len(R), "rows")
