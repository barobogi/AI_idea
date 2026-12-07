#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1205_PA_07 전국 마커 재집계 — 앱과 같은 코드 경로로 센다.

- MK_RULES: mobile/app.html 에서 그대로 읽어 온다(손으로 옮겨 적지 않는다).
- 순서: 앱의 normalize() → window.PM73.order() → slice(0,40) (buildMarkers 가 그리는 범위).
- 선택 patch(/역$/)는 'station' 규칙 문자열만 바꾼 같은 계산을 한 번 더 돌려 비교한다.
출력: work/pa_final/pa07/recount.json
"""
import http.server, socketserver, threading, functools, sys, os, json, re

ROOT = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)

src = open(os.path.join(ROOT, 'mobile/app.html'), encoding='utf-8').read()
m = re.search(r'var MK_RULES=\[(.*?)\n\];', src, re.S)
if not m:
    raise SystemExit('MK_RULES not found')
rules_js = '[' + m.group(1) + ']'

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
h = functools.partial(Q, directory=ROOT)
s = socketserver.TCPServer(('127.0.0.1', 0), h); s.allow_reuse_address = True
threading.Thread(target=s.serve_forever, daemon=True).start()
port = s.server_address[1]

from playwright.sync_api import sync_playwright

JS = r"""
async (rulesSrc) => {
  const MK_RULES = eval(rulesSrc);
  /* 앱이 실제로 쓰는 순서 규칙(vendor/pm73_list.js)을 먼저 적재한다 */
  try { (0, eval)(await (await fetch('/vendor/pm73_list.js')).text()); } catch (e) {}
  const PATCH_RULES = MK_RULES.map(r => r[0] === 'station' ? ['station', /역$|교통|환승|지하철|터미널|공항|항구/] : r);
  const kind = (c, R) => { c = c || ''; for (const [k, rx] of R) { if (rx.test(c)) return k; } return 'attraction'; };
  const reg = (await (await fetch('/data/regions.json')).json()).regions;
  const open = reg.filter(r => r.status === 'open');
  const cnt = {}, cntP = {}, trans = {}, touched = {}, cats = {};
  let markers = 0, regions = 0, skipped = [];
  const examples = {};
  for (const r of open) {
    let b;
    try { b = await (await fetch('/_blocks/' + r.code + '.json')).json(); }
    catch (e) { skipped.push(r.code); continue; }
    regions++;
    let out = [];
    if (b.blocks) b.blocks.forEach((x, i) => { if (x.coords) out.push({ no: x.no || i + 1, name: x.name, cat: x.category || '', addr: x.address || '', c: x.coords }); });
    else if (b.landmarks) b.landmarks.forEach((x, i) => { if (x.coords) out.push({ no: i + 1, name: x.name, cat: '랜드마크', addr: (x.story || '').slice(0, 60), c: x.coords }); });
    if (window.PM73 && PM73.order) out = PM73.order(out);
    const mk = out.slice(0, 40);
    markers += mk.length;
    for (const x of mk) {
      const c = x.cat || '';
      const k = kind(c, MK_RULES), k2 = kind(c, PATCH_RULES);
      cnt[k] = (cnt[k] || 0) + 1; cntP[k2] = (cntP[k2] || 0) + 1;
      (cats[k] = cats[k] || new Set()).add(c);
      if (k2 !== k) {
        const key = k + '->' + k2; trans[key] = (trans[key] || 0) + 1;
        const ck = (c.split('/')[0] || '').trim(); touched[ck] = (touched[ck] || 0) + 1;
        examples[key] = examples[key] || [];
        if (examples[key].length < 6) examples[key].push(r.name + ' · ' + x.name + ' (' + c + ')');
      }
    }
  }
  const catList = {}; Object.keys(cats).forEach(k => catList[k] = cats[k].size);
  const order = MK_RULES.map(r => r[0]).concat(['attraction']);
  return { open_regions: open.length, regions_read: regions, skipped_regions: skipped,
           markers: markers,
           per_kind: Object.fromEntries(order.map(k => [k, cnt[k] || 0])),
           per_kind_optional: Object.fromEntries(order.map(k => [k, cntP[k] || 0])),
           distinct_categories: catList,
           transitions: trans, transitions_total: Object.values(trans).reduce((a, b) => a + b, 0),
           transition_by_category_prefix: touched, examples: examples,
           rules: MK_RULES.map(r => [r[0], r[1].source]),
           patch_rules: PATCH_RULES.map(r => [r[0], r[1].source]) };
}
"""

with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 412, 'height': 915}, service_workers='block')
    pg = ctx.new_page()
    pg.goto(f'http://127.0.0.1:{port}/_blocks/', wait_until='domcontentloaded')
    pg.wait_for_function('window.PM73 || true')
    pg.wait_for_timeout(800)
    res = pg.evaluate(JS, rules_js)
    b.close()
s.shutdown()

json.dump(res, open(os.path.join(OUT, 'recount.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: res[k] for k in ('open_regions', 'regions_read', 'markers', 'per_kind',
                                      'per_kind_optional', 'transitions', 'transitions_total',
                                      'transition_by_category_prefix')}, ensure_ascii=False, indent=1))
