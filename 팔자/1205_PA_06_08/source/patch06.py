#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1205_PA_06 디자인 사양 v1 — 최신 main(6ac3c606)에 토큰을 넣는다.

문서 DESIGN_SPEC_V1.md의 HEX 표와 **같은 값**을 쓴다(문서↔patch 불일치 해소).
"""
import sys, os

ROOT = sys.argv[1]

def edit(rel, reps):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding='utf-8').read()
    for old, new in reps:
        n = s.count(old)
        if n != 1:
            raise SystemExit(f'{rel}: expected 1 match, got {n}: {old[:100]!r}')
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
    print('patched', rel)

# ── mobile/app.html ──────────────────────────────────────────────────────────
A = []
A.append(('<meta name="theme-color" content="#eaf3fb">',
          '<meta name="theme-color" content="#eaf2f8">'))

A.append((':root{--bg:#eaf3fb;--panel:rgba(255,255,255,.94);--ink:#1f2a37;--sub:#64748b;--line:rgba(15,23,42,.1);--accent:#0ea5e9;--accent2:#0369a1}',
          ':root{--bg:#eaf2f8;--panel:rgba(255,255,255,.96);--ink:#17222f;--sub:#5b6b7c;--line:rgba(23,34,47,.12);--accent:#0f6fa8;--accent2:#0b5c8c;'
          '--sky-top:#6fa8d6;--sky-mid:#a9cce8;--sky-horizon:#e8f2fa;--map-ground:#f3f0e7;--map-green:#b4d6a2;--map-water:#93c8e4;'
          '--map-road:#ffffff;--map-road-major:#fae0a6;--map-roof:#e8d9c5;--map-label-ink:#16212e}'))

PAL = """var LAZY_BLANK='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7';
/* ── 1205_PA_06 디자인 사양 v1 「밝은 3D 도시 지도」 토큰 ──
   DESIGN_SPEC_V1.md의 HEX 표와 1:1로 대응한다(문서와 이 표의 값이 다르면 문서가 틀린 것이다).
   장면 색은 모두 이 표에서만 읽는다. 건물 높이·명칭·지형 데이터는 건드리지 않는다(색만). */
var PAL={
  /* 하늘·안개 (낮) */
  sky:0xE8F2FA,fog:0xE2EDF5,skyTop:0x6FA8D6,skyMid:0xA9CCE8,skyHorizon:0xE8F2FA,
  /* 하늘·안개 (노을·밤) — features.js 시간대 토글이 함께 쓴다 */
  skyDusk:0xF3D3B6,fogDusk:0xEBCBB4,skyNight:0x0F1729,fogNight:0x16203A,
  /* 지면 */
  ground:0xF6F3EA,landuse:0xF2EFE6,forest:0xA6CB92,green:0xBCDAA8,sand:0xF2E4C0,
  water:0x9CCFE8,stream:0xAED8EE,
  /* 도로 위계: svc(이면도로) < minor(골목) < road(집산도로) < major(간선) + 테두리 */
  svc:0xFEFCF7,minor:0xFFFFFF,roadEdge:0xE4DECF,road:0xFFFFFF,
  majorEdge:0xE6C98A,major:0xF8E2B0,
  /* 건물 벽·지붕 (저층 / 중층 / 고층) — 벽은 밝게, 지붕은 한 단 어둡게 */
  bldWarm:0xFDF7EC,bldMid:0xF6EAD8,bldTall:0xDDE9F5,
  roofWarm:0xF0E2CE,roofMid:0xE7D7C2,roofTall:0xD2DFEE,
  /* 그림자: [색, 불투명도] — 낮·노을·밤 */
  shDay:[0x4C5A6B,0.24],shDusk:[0x3E4A5C,0.26],shNight:[0x0A0F1A,0.22],
  /* 이름표 */
  labelBg:'rgba(255,255,255,0.97)',labelLine:'rgba(23,34,47,0.14)',labelInk:'#16212E',
  labelShadow:'rgba(23,34,47,0.20)',
  /* 지형 메시에 곱하는 온기(색조) */
  terrainWash:0xFFF9EF
};"""
A.append(("var LAZY_BLANK='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7';", PAL))

A.append(('scene.background=new THREE.Color(0xdcebf6);scene.fog=new THREE.Fog(0xdfe9ee,3500,9000);',
          'scene.background=new THREE.Color(PAL.sky);scene.fog=new THREE.Fog(PAL.fog,3500,9000);'))

A.append(('new THREE.MeshBasicMaterial({color:0xe8ebe3,depthWrite:false})',
          'new THREE.MeshBasicMaterial({color:PAL.ground,depthWrite:false})'))

A.append(('TERRAIN_MESH.renderOrder=-9.6;',
          'TERRAIN_MESH.material.color.setHex(PAL.terrainWash);/* 1205_PA_06 지형 온기 토큰 */\n    TERRAIN_MESH.renderOrder=-9.6;'))

A.append(("""  day:{x:0.22,z:-0.62,op:0.44,col:0x3f4a5c,light:[0.33,0,0.94]},     /* 낮: 해 남남서(고도 52°) → 그림자 북북서 0.66h */
  dusk:{x:1.68,z:-0.45,op:0.46,col:0x37425a,light:[-0.97,0,0.26]},    /* 노을: 해 서쪽(고도 9°) → 그림자 동쪽으로 길게 1.74h */
  night:{x:-0.38,z:-0.40,op:0.38,col:0x070b14,light:[0.69,0,0.72]}    /* 밤: 달 남동(고도 38°) → 그림자 북서로 짧고 옅게 0.55h */""",
          """  day:{x:0.22,z:-0.62,op:PAL.shDay[1],col:PAL.shDay[0],light:[0.33,0,0.94]},     /* 낮: 해 남남서(고도 52°) → 그림자 북북서 0.66h */
  dusk:{x:1.68,z:-0.45,op:PAL.shDusk[1],col:PAL.shDusk[0],light:[-0.97,0,0.26]},    /* 노을: 해 서쪽(고도 9°) → 그림자 동쪽으로 길게 1.74h */
  night:{x:-0.38,z:-0.40,op:PAL.shNight[1],col:PAL.shNight[0],light:[0.69,0,0.72]}    /* 밤: 달 남동(고도 38°) → 그림자 북서로 짧고 옅게 0.55h */"""))

A.append(('uniforms:{fogC:{value:rawColor(0xdfe9ee)},sunL:{value:sunLight()}}',
          'uniforms:{fogC:{value:rawColor(PAL.fog)},sunL:{value:sunLight()}}'))

A.append(("""  var roofK=seed<0.22?[1.0,0.86,0.80]:(seed<0.36?[0.86,0.93,0.90]:[1,1,1]);if(h>30)roofK=[0.95,0.97,1];""",
          """  /* 1205_PA_06: 지붕색을 벽색과 분리한다(높이 3단) — 벽은 밝게, 지붕은 한 단 낮게 */
  var roofHex=h>35?PAL.roofTall:(h<10?PAL.roofWarm:PAL.roofMid),rt=0.97+seed*0.06;
  var rf0=((roofHex>>16)&255)/255*rt,rf1=((roofHex>>8)&255)/255*rt,rf2=(roofHex&255)/255*rt;"""))

A.append(("""cl.push(rr*roofK[0],rg*roofK[1],rb*roofK[2]);UV.push(0,TP,0);""",
          """cl.push(rf0,rf1,rf2);UV.push(0,TP,0);"""))

A.append(('var P=ch.pos,N=ch.nor,C=ch.cl,warm=rawColor(0xf7f1e8),mid=rawColor(0xefe3d3),tall=rawColor(0xd3e1f2);',
          'var P=ch.pos,N=ch.nor,C=ch.cl,warm=rawColor(PAL.bldWarm),mid=rawColor(PAL.bldMid),tall=rawColor(PAL.bldTall);'))

A.append(("""function tBuildChunk(ch,keep){
  if(!ch.pos||!ch.pos.length){ch.state='loaded';return;}
  /* 다시 만들 때는 이전 지오메트리·그림자·외곽선을 먼저 돌려준다(부분 표시용) */
  tDisposeChunk(ch,true);""",
          """function tBuildChunk(ch,keep){
  if(!ch.pos||!ch.pos.length){ch.state='loaded';return;}
  /* 1205_PA_06: tDisposeChunk 가 ch.shd 를 비우기 때문에, 방금 쌓은 그림자 꼭짓점을 잃고
     그림자 메시가 0개로 만들어지고 있었다(실측 __sunShadowState.built=0). 쌓아 둔 값을 넘겨준다. */
  var shdKeep=ch.shd;
  /* 다시 만들 때는 이전 지오메트리·그림자·외곽선을 먼저 돌려준다(부분 표시용) */
  tDisposeChunk(ch,true);
  ch.shd=shdKeep||{day:[],dusk:[],night:[]};"""))

A.append(("  [['landuse',0xe3e2da],['forest',0xaccf9b],['green',0xbfdcaa],['sand',0xf4e0a8],['water',0x9cc9ec],['stream',0x9cc9ec],['svc',0xf7f7f4],['minor',0xffffff],['road_e',0xd6d4cc],['major_e',0xe3bd66],['road',0xffffff],['major',0xfcdc86]].forEach(function(d,i){",
          "  [['landuse',PAL.landuse],['forest',PAL.forest],['green',PAL.green],['sand',PAL.sand],['water',PAL.water],['stream',PAL.stream],['svc',PAL.svc],['minor',PAL.minor],['road_e',PAL.roadEdge],['major_e',PAL.majorEdge],['road',PAL.road],['major',PAL.major]].forEach(function(d,i){"))

# 이름표: 최신 main(LABEL_FONT=36, H=54, 2배 캔버스) 위에서 모양만 바꾼다
A.append(("""  x.fillStyle='rgba(255,255,255,.97)';x.strokeStyle='rgba(15,23,42,.22)';x.lineWidth=2;
  x.beginPath();if(x.roundRect)x.roundRect(1,1,W-2,H-2,20);else x.rect(1,1,W-2,H-2);x.fill();x.stroke();
  x.font='bold '+F+'px sans-serif';x.fillStyle='#0f172a';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,W/2,H/2+1);""",
          """  /* 1205_PA_06: 완전 알약 + 부드러운 그림자 + 조용한 글자색 */
  x.shadowColor=PAL.labelShadow;x.shadowBlur=6;x.shadowOffsetY=2;
  x.fillStyle=PAL.labelBg;x.beginPath();if(x.roundRect)x.roundRect(1,2,W-2,H-4,H/2-2);else x.rect(1,2,W-2,H-4);x.fill();
  x.shadowColor='transparent';x.strokeStyle=PAL.labelLine;x.lineWidth=2;x.stroke();
  x.font='bold '+F+'px sans-serif';x.fillStyle=PAL.labelInk;x.textAlign='center';x.textBaseline='middle';x.fillText(txt,W/2,H/2+1);"""))

A.append(('<script src="../vendor/sky.js?v=2"></script>',
          '''<script src="../vendor/sky.js?v=2"></script>
<script>
/* 1205_PA_06 하늘 토큰: vendor/sky.js의 하늘 3단 그라데이션을 사양 v1 값으로 바꾼다. */
if(window.SKY&&SKY.setColors)SKY.setColors({day:[0x6FA8D6,0xA9CCE8,0xE8F2FA],dusk:[0x2A3F63,0xB4735F,0xF3C9A1],night:[0x04070E,0x0C1526,0x1B2540]});
</script>'''))

edit('mobile/app.html', A)

# ── mobile/features.js ───────────────────────────────────────────────────────
edit('mobile/features.js', [(
"""var MODES={day:{ic:'☀️',nm:'낮',sky:0xdcebf6,fog:0xdfe9ee,tone:[1,1,1],night:0},
  dusk:{ic:'🌇',nm:'노을',sky:0xf6c9a8,fog:0xeec6ae,tone:[1.0,0.84,0.74],night:0.35},
  night:{ic:'🌙',nm:'밤',sky:0x111a30,fog:0x18223a,tone:[0.30,0.36,0.52],night:1}};""",
"""var PL=(window.PAL||{});/* 1205_PA_06: 시간대 하늘·안개도 같은 토큰을 쓴다 */
var MODES={day:{ic:'☀️',nm:'낮',sky:PL.sky||0xdcebf6,fog:PL.fog||0xdfe9ee,tone:[1,1,1],night:0},
  dusk:{ic:'🌇',nm:'노을',sky:PL.skyDusk||0xf6c9a8,fog:PL.fogDusk||0xeec6ae,tone:[1.0,0.84,0.74],night:0.35},
  night:{ic:'🌙',nm:'밤',sky:PL.skyNight||0x111a30,fog:PL.fogNight||0x18223a,tone:[0.30,0.36,0.52],night:1}};""")])

# ── vendor/sky.js ────────────────────────────────────────────────────────────
edit('vendor/sky.js', [
('var R=8000,mesh=null,stars=null,sceneRef=null,hostRef=null,uni=null;',
 'var R=8000,mesh=null,stars=null,sceneRef=null,hostRef=null,uni=null,OVER=null;/* 1205_PA_06 하늘 토큰 덮어쓰기 */'),
("""  var P=PRESETS[mode]||PRESETS.day,u=uni;if(!u)return;
  lastMode=mode||'day';
  u.uZen.value.copy(raw(P.zen));u.uMid.value.copy(raw(P.mid));u.uHor.value.copy(raw(P.hor));""",
 """  var P=PRESETS[mode]||PRESETS.day,u=uni;if(!u)return;
  var O=OVER&&OVER[mode];
  lastMode=mode||'day';
  u.uZen.value.copy(raw(O?O[0]:P.zen));u.uMid.value.copy(raw(O?O[1]:P.mid));u.uHor.value.copy(raw(O?O[2]:P.hor));"""),
("""  preset:function(mode){return PRESETS[mode]||null;},""",
 """  preset:function(mode){return PRESETS[mode]||null;},
  /* 1205_PA_06: {day:[zen,mid,hor],dusk:[...],night:[...]} — 없으면 프리셋 그대로 */
  setColors:function(o){OVER=o||null;if(uni)apply(lastMode);},"""),
])

# ── vendor/terrain3d.js ─────────────────────────────────────────────────────
edit('vendor/terrain3d.js', [
("""  function ramp(e){
    if(e<2)return[0.86,0.83,0.70];
    if(e<60)return[0.80,0.83,0.66];
    if(e<150)return[0.72,0.79,0.58];
    if(e<300)return[0.62,0.73,0.48];
    if(e<500)return[0.53,0.66,0.42];
    if(e<700)return[0.44,0.58,0.37];
    if(e<900)return[0.40,0.49,0.34];
    if(e<1100)return[0.50,0.47,0.38];
    if(e<1400)return[0.60,0.54,0.46];
    return[0.72,0.68,0.62];
  }""",
 """  function ramp(e){/* 1205_PA_06 지형 색 v1: 도시 평지는 밝은 아이보리, 고도가 오를수록 차분한 숲색 */
    if(e<2)return[0.94,0.93,0.89];
    if(e<60)return[0.90,0.91,0.85];
    if(e<150)return[0.83,0.87,0.76];
    if(e<300)return[0.72,0.80,0.63];
    if(e<500)return[0.61,0.72,0.53];
    if(e<700)return[0.51,0.64,0.45];
    if(e<900)return[0.46,0.56,0.41];
    if(e<1100)return[0.55,0.52,0.43];
    if(e<1400)return[0.64,0.58,0.50];
    return[0.75,0.71,0.65];
  }"""),
("""    return (0.40+1.00*d)*(1-0.22*Math.min(1,Math.max(0,(slope-0.35)/1.2)));""",
 """    /* 1205_PA_06: 평지 음영 하한을 올려 도시 바닥이 회색으로 죽지 않게 */
    return (0.52+0.95*d)*(1-0.20*Math.min(1,Math.max(0,(slope-0.35)/1.2)));"""),
("""        var sh=0.40+1.00*dlit;                    /* 경사 방향 음영 */
        sh*=1-0.22*Math.min(1,Math.max(0,(slope-0.35)/1.2)); /* 급한 면은 조금 어둡게 */""",
 """        var sh=0.52+0.95*dlit;                    /* 1205_PA_06 경사 방향 음영(하한 상향) */
        sh*=1-0.20*Math.min(1,Math.max(0,(slope-0.35)/1.2)); /* 급한 면은 조금 어둡게 */"""),
("""        r=[r[0]*(1-flat*0.85)+0.84*flat*0.85,r[1]*(1-flat*0.85)+0.83*flat*0.85,r[2]*(1-flat*0.85)+0.76*flat*0.85];""",
 """        /* 1205_PA_06: 평평한 도시 바닥은 밝은 아이보리로 — 초록·회색으로 죽지 않게 */
        r=[r[0]*(1-flat*0.85)+0.97*flat*0.85,r[1]*(1-flat*0.85)+0.96*flat*0.85,r[2]*(1-flat*0.85)+0.92*flat*0.85];"""),
])
