#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1205_PA_08 첫 실행 안내·지역 선택 카드·하단 패널 개선 — 최신 main(6ac3c606)에 적용."""
import sys, os

ROOT = sys.argv[1]
p = os.path.join(ROOT, 'mobile/app.html')
s = open(p, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit(f'expected 1, got {n}: {old[:110]!r}')
    s = s.replace(old, new)

# ── 1) 목록·지역 카드 CSS ────────────────────────────────────────────────────
rep(""".nm{font-size:14px;font-weight:700}.mt{font-size:12px;color:var(--sub);margin-top:2px}
.rg{display:flex;align-items:center;gap:12px;padding:10px 12px;border:1px solid var(--line);border-radius:14px;margin-bottom:8px;background:#fff;min-height:74px;text-decoration:none;color:inherit}
.rg:active{background:#f0f9ff}
.rg-th{width:80px;height:54px;border-radius:8px;object-fit:cover;flex:0 0 80px;background:#e2e8f0;display:block}
.rg-info{flex:1;min-width:0}
.rg b{font-size:15px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.tag{font-size:12px;padding:4px 9px;border-radius:10px;font-weight:700;white-space:nowrap;flex-shrink:0}
.tag.open{background:#dcfce7;color:#166534}.tag.soon{background:#f1f5f9;color:#64748b}
.rg-flt{display:flex;gap:6px;margin:0 0 8px}""",
"""/* ── 1205_PA_08 하단 패널·지역 카드 ── */
.it-tx{flex:1;min-width:0}
.nm{font-size:14px;font-weight:700;line-height:1.32;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.mt{font-size:12px;color:var(--sub);margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#sh-body{overscroll-behavior:contain}
/* 필터 칩은 목록을 스크롤해도 위에 붙어 있게(분류를 바꾸려고 매번 위로 올리지 않도록) */
.rg-flt{position:sticky;top:0;z-index:2;background:var(--panel);padding:4px 0 8px}
/* 첫 실행 안내 카드가 떠 있는 동안 자동비행 바가 카드와 겹치지 않게 숨긴다 */
body.ob-open #autotour-bar,body.ob-open #autotour-card{display:none!important}
/* 키보드 사용자에게 현재 위치를 보여 준다 */
button:focus-visible,a:focus-visible,[role=button]:focus-visible,input:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
@media(prefers-reduced-motion:reduce){#sheet,#ob-card{transition:none}}
.rg{display:flex;align-items:center;gap:12px;padding:10px;border:1px solid var(--line);border-radius:16px;margin-bottom:8px;background:#fff;min-height:78px;text-decoration:none;color:inherit;box-shadow:0 1px 2px rgba(23,34,47,.04)}
.rg:active{background:#f6fafc}
/* 지역 사진처럼 보이던 지형 일러스트를 쓰지 않고, regions.json의 실제 값(지형 구분·이름)만으로 만든 타일 */
.rg-th{position:relative;width:84px;height:60px;border-radius:12px;flex:0 0 84px;overflow:hidden;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#8fb4cf,#cfe0ea)}
.rg .rg-th b{position:relative;z-index:1;font-size:26px;font-weight:900;line-height:1;color:#fff;text-shadow:0 1px 3px rgba(23,34,47,.32);letter-spacing:-1px}
.rg-th:after{content:"";position:absolute;inset:0;border-radius:12px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.13) 0 1px,transparent 1px 14px),repeating-linear-gradient(0deg,rgba(255,255,255,.13) 0 1px,transparent 1px 14px);pointer-events:none}
.rg-th[data-terrain=city]{background:linear-gradient(135deg,#7fa9c9,#c3d9e8)}
.rg-th[data-terrain=river]{background:linear-gradient(135deg,#5e9fc0,#a8cfe3)}
.rg-th[data-terrain=mountain]{background:linear-gradient(135deg,#6e9b72,#a9c79a)}
.rg-th[data-terrain=forest]{background:linear-gradient(135deg,#5c8f62,#9cc08a)}
.rg-th[data-terrain=sea],.rg-th[data-terrain=coast]{background:linear-gradient(135deg,#3e8fa8,#8fc6d6)}
.rg-th[data-terrain=island]{background:linear-gradient(135deg,#4e93a6,#9bcbd6)}
.rg-th[data-terrain=plain],.rg-th[data-terrain=farmland]{background:linear-gradient(135deg,#8fa86a,#c6d6a2)}
.rg-th[data-terrain=port],.rg-th[data-terrain=industrial]{background:linear-gradient(135deg,#6c7f8c,#aebec8)}
.rg-th[data-terrain=newtown],.rg-th[data-terrain=basin]{background:linear-gradient(135deg,#8d9dbb,#c9d3e4)}
.rg-info{flex:1;min-width:0}
.rg .rg-info b{font-size:15px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rg-meta{display:block;font-size:12px;color:var(--sub);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tag{font-size:12px;padding:5px 9px;border-radius:10px;font-weight:800;white-space:nowrap;flex-shrink:0}
.tag.open{background:#e7f6ec;color:#146c43}.tag.soon{background:#f1f5f9;color:#64748b}
.rg-flt{display:flex;gap:6px;margin:0 0 8px}""")

# ── 2) 첫 실행 안내 CSS: 전체 화면 → 하단 코치 카드 ─────────────────────────
rep("""#ob{position:fixed;inset:0;z-index:90;background:#eef6fc;display:none;flex-direction:column;align-items:center;justify-content:center;padding:20px 24px;text-align:center}
#ob img{width:min(62vw,260px);height:auto;border-radius:20px}#ob h2{margin:16px 0 4px;font-size:19px}#ob p{margin:0 0 14px;font-size:14px;color:#475569;line-height:1.5}""",
"""/* ── 1205_PA_08 첫 실행 안내: 화면을 덮지 않는 하단 코치 카드(지도는 위로 보이고 그대로 조작 가능) ── */
#ob{position:fixed;inset:0;z-index:90;display:none;flex-direction:column;align-items:center;justify-content:flex-end;padding:0 12px calc(72px + env(safe-area-inset-bottom,0px));background:transparent;pointer-events:none}
#ob:before{content:"";position:fixed;inset:0;background:rgba(23,34,47,.12);pointer-events:none}
#ob-card{position:relative;width:100%;max-width:460px;background:rgba(255,255,255,.98);border:1px solid var(--line);border-radius:20px;box-shadow:0 14px 34px rgba(23,34,47,.22);padding:14px;pointer-events:auto;display:grid;grid-template-columns:76px 1fr;gap:4px 12px;text-align:left;animation:obUp .22s ease-out}
@keyframes obUp{from{transform:translateY(12px);opacity:.4}to{transform:none;opacity:1}}
#ob img{width:76px;height:76px;border-radius:14px;object-fit:cover;grid-row:1/3;background:#e2e8f0}
#ob h2{margin:0 0 2px;font-size:16px;line-height:1.3}
#ob p{margin:0;font-size:13px;color:#475569;line-height:1.45}""")

rep("""#ob button{min-height:48px;min-width:160px;border:0;border-radius:24px;background:var(--accent2);color:#fff;font-size:16px;font-weight:800}
#ob .skip{background:#fff;border:1.5px solid #94a3b8;color:#334155;font-size:15px;min-height:46px;margin-top:10px}""",
"""#ob .dots{display:flex;gap:6px;margin:7px 0 0;grid-column:2}
#ob .dots i{width:6px;height:6px;border-radius:3px;background:#cbd5e1}#ob .dots i.on{background:var(--accent2);width:18px}
#ob-act{grid-column:1/3;display:flex;gap:8px;margin-top:10px}
#ob button{flex:1;min-height:46px;border:0;border-radius:23px;background:var(--accent2);color:#fff;font-size:15px;font-weight:800}
#ob .skip{background:#fff;border:1.5px solid #94a3b8;color:#334155;flex:0 0 38%}
#ob :focus-visible{outline:3px solid var(--accent);outline-offset:2px}
#ob #obn:focus-visible{outline:3px solid #ffffff !important;outline-offset:-3px !important;border-radius:23px}
#ob-card:focus{outline:none}""")

# ── 3) 첫 실행 안내 HTML ─────────────────────────────────────────────────────
rep("""<div id="ob" role="dialog" aria-modal="true" aria-labelledby="obh" aria-describedby="obp"><img id="obi" src="ui/ob_1.jpg" alt=""><h2 id="obh"></h2><p id="obp"></p><div class="dots"><i></i><i></i><i></i></div><button id="obn">다음</button><button class="skip" id="obs">건너뛰기</button></div>""",
"""<div id="ob" role="dialog" aria-modal="false" aria-labelledby="obh" aria-describedby="obp"><div id="ob-card" aria-live="polite"><img id="obi" src="ui/ob_1.jpg" alt=""><div><h2 id="obh"></h2><p id="obp"></p><div class="dots" aria-hidden="true"><i></i><i></i><i></i></div></div><div id="ob-act"><button id="obn" type="button">다음</button><button class="skip" id="obs" type="button">건너뛰기</button></div></div></div>""")

# ── 4) 패널 열림 상태를 화면 낭독기·자동비행 바에 알린다 ──────────────────────
rep("""function sheet(s){$('sheet').setAttribute('data-s',s);$('sh-hint').textContent=s==='peek'?'▲ 올려서 보기':'▼ 내려서 닫기';""",
"""function sheet(s){var e=$('sheet');e.setAttribute('data-s',s);
  var h=$('sh-head');if(h)h.setAttribute('aria-expanded',s!=='peek'?'true':'false');
  document.body.classList.toggle('sheet-open',s!=='peek');
  $('sh-hint').textContent=s==='peek'?'▲ 올려서 보기':'▼ 내려서 닫기';""")

# ── 5) 목록: 접힌 패널 요약 + 제목 2줄 + 주소 1줄 ─────────────────────────────
rep("""  $('sh-title').textContent=(REG?REG.name:'')+' 명소';$('sh-sub').textContent=L.length+'곳';""",
"""  $('sh-title').textContent=(REG?REG.name:'')+' 명소';
  /* 1205_PA_08: 접힌 패널에서도 무엇이 많은 동네인지 보이게 상위 분류 2개를 요약 */
  var _c={};L.forEach(function(l){var k=String(l.cat||'').split('/')[0];if(k)_c[k]=(_c[k]||0)+1;});
  var _top=Object.keys(_c).sort(function(a,b){return _c[b]-_c[a];}).slice(0,2).map(function(k){return k+' '+_c[k];}).join(' · ');
  $('sh-sub').textContent=L.length+'곳'+(_top?' · '+_top:'');""")

rep("""<div><div class="nm">'+esc(l.name)+'</div><div class="mt">'+esc(l.cat)+(l.addr?' · '+esc(l.addr):'')+'</div></div></div>';}).join('')""",
"""<div class="it-tx"><div class="nm">'+esc(l.name)+'</div><div class="mt">'+esc(l.cat)+(l.addr?' · '+esc(l.addr):'')+'</div></div></div>';}).join('')""")

# ── 6) 지역 카드: 사진 요청 제거, 실제 값만으로 타일 구성 ─────────────────────
rep("""  $('sh-sub').textContent='전국 '+REGIONS.length+'곳 · 3D 지원 '+openCnt+'곳'+(q||REG_FLT!=='all'?' ('+list.length+'곳 표시)':'');""",
"""  $('sh-sub').textContent=(openCnt===REGIONS.length?'전국 '+REGIONS.length+'곳 모두 3D':'전국 '+REGIONS.length+'곳 · 3D 지원 '+openCnt+'곳')+(q||REG_FLT!=='all'?' ('+list.length+'곳 표시)':'');""")

rep("""    var tr=inferTerrain(r),src='ui/region/region_'+tr+'.png';
    var sub=esc(r.province||'')+(r.buildings?' · 건물 '+Number(r.buildings).toLocaleString()+'동':'');
    return '<a class="rg" href="?r='+esc(r.code)+'" data-code="'+esc(r.code)+'" data-terrain="'+esc(tr)+'">'
      +'<img class="rg-th" width="80" height="54" loading="lazy" decoding="async" data-src="'+esc(src)+'" src="'+LAZY_BLANK+'" alt="'+esc(r.name)+'">'
      +'<span class="rg-info"><b>'+esc(r.name)+'</b><div class="mt">'+sub+'</div></span>'""",
"""    /* 1205_PA_08: 지역 사진처럼 보이던 지형 일러스트 대신, regions.json의 실제 값(지형·건물 수)만으로
       만든 카드 타일을 쓴다. 실제 데이터가 없는 풍경·건물을 그리지 않는다. */
    var tr=inferTerrain(r),mono=String(r.name||'?').slice(0,1);
    var sub=esc(r.province||'')+(r.buildings?' · 건물 '+Number(r.buildings).toLocaleString()+'동':'');
    return '<a class="rg" href="?r='+esc(r.code)+'" data-code="'+esc(r.code)+'" data-terrain="'+esc(tr)+'" aria-label="'+esc(r.name)+' '+(r.status==='open'?'3D 지도 열기':'준비 중')+'">'
      +'<span class="rg-th" data-terrain="'+esc(tr)+'" aria-hidden="true"><b>'+esc(mono)+'</b></span>'
      +'<span class="rg-info"><b>'+esc(r.name)+'</b><span class="rg-meta">'+sub+'</span></span>'""")

# ── 7) 첫 실행 안내 동작 ─────────────────────────────────────────────────────
rep("""  var S=[['ob_1.jpg','건물이 3D로 서 있어요','내 동네를 입체 지도로 둘러보세요'],['ob_2.jpg','두 손가락으로 돌려 보세요','돌리고 확대하며 구석구석 살펴봐요'],['ob_3.jpg','명소를 눌러 이동해요','목록에서 명소를 고르면 바로 날아가요']],i=0,o=$('ob');""",
"""  /* 1205_PA_08: 지도를 덮던 전체 화면 안내를 지도 위 하단 코치 카드로 바꾼다.
     저장 키(hm_ob_v1)와 3단계 내용은 그대로라 이미 본 사용자에게는 다시 나오지 않는다. */
  var S=[['ob_1.jpg','건물이 3D로 서 있어요','내 동네를 입체 지도로 둘러보세요'],['ob_2.jpg','두 손가락으로 돌려 보세요','돌리고 확대하며 구석구석 살펴봐요'],['ob_3.jpg','명소를 눌러 이동해요','목록에서 명소를 고르면 바로 날아가요']],i=0,o=$('ob');""")

rep("""  function draw(){$('obi').src='ui/'+S[i][0];$('obh').textContent=S[i][1];$('obp').textContent=S[i][2];Array.prototype.forEach.call(o.querySelectorAll('.dots i'),function(d,k){d.className=k===i?'on':'';});$('obn').textContent=i===2?'시작하기':'다음';}
  function done(){o.style.display='none';try{localStorage.setItem(K,'1');}catch(e){}}
  $('obn').onclick=function(){if(i<2){i++;draw();}else done();};$('obs').onclick=done;o.style.display='flex';draw();})();""",
"""  function draw(){$('obi').src='ui/'+S[i][0];$('obh').textContent=S[i][1];$('obp').textContent=S[i][2];Array.prototype.forEach.call(o.querySelectorAll('.dots i'),function(d,k){d.className=k===i?'on':'';});$('obn').textContent=i===2?'지도 보기':'다음';$('obn').setAttribute('aria-label',(i===2?'안내를 닫고 지도 보기':'다음 안내'));}
  function done(){o.style.display='none';document.body.classList.remove('ob-open');try{localStorage.setItem(K,'1');}catch(e){}}
  $('obn').onclick=function(){if(i<2){i++;draw();}else done();};$('obs').onclick=done;
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&o.style.display!=='none')done();});
  o.style.display='flex';document.body.classList.add('ob-open');draw();})();""")

open(p, 'w', encoding='utf-8').write(s)
print('patched mobile/app.html (PA_08)')
