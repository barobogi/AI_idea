#!/usr/bin/env python3
"""런115 — t12(사각 스텝, cr) 원도면 오버레이 병합: 임의 부품 일반화 두 번째 부품.
원칙(런111/114): 원도면에 없던 것만 추가(중복 금지), 기존 치수 유지.
스케일: 뷰좌표_역산 자동 산출 5.4167px/mm (FRONT·RIGHT·TOP isotropic — 사각 부품 front=TOP×1.0, 런113 재확인).
매핑(SVG 세그먼트 실측 확정): 뷰 모두 bbox 중심 정렬.
  FRONT x=286.8+X·S, y=226.4−(z−23)·S / TOP y=656.4−(Y−23)·S / RIGHT x=866.8+(Y−23)·S(비반전), y 동일 FRONT.
t12 = box(60×14×14) + box(14×60×14)@(23,23,0) + box(14×14×60)@(23,23,23) [mm]
실루엣(FRONT): 하단 바 y 313.1..388.9(두께 14) 전폭 + 포스트 x 373.5..449.3(z오프셋 −30..+30).
원도면 기존: 외형 0.060 m 6개 → 전부 유지, 14mm 부재 치수·오프셋 리더 8본만 신규.
"""
RED='#dc2626'
src=open('dim_sheets/t12_blueprint.svg').read()

def leader(x1,y1,x2,y2,text,tx,ty,anchor='start'):
    c=f'<g stroke="{RED}" stroke-width="1.6" fill="none">'
    c+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
    c+=f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.6" fill="{RED}" stroke="none"/>'
    c+='</g>'
    c+=f'<text x="{tx:.1f}" y="{ty:.1f}" font-family="Noto Sans KR" font-size="14" fill="{RED}" text-anchor="{anchor}" stroke="none">{text}</text>'
    return c

add=''
# --- FRONT (cx=286.8, cy=226.4)
add+=leader(178.5,329.6,110,300,'부재1 두께 14',126,304,'end')            # 하단 바 내부(313.1..388.9)
add+=leader(411.4,150.0,540,110,'부재3 폭 14 (포스트)',546,114)            # 포스트 중앙(373.5..449.3)
add+=leader(373.5,340.0,540,420,'부재2·3 오프셋 X+23',546,424)             # 포스트 좌측면
# --- TOP (cx=286.8, cy=656.4): 바 y 743.1..818.9, 스트립 x 373.5..449.3 (y 493.9..743.1)
add+=leader(170.0,781.0,110,812,'부재1 두께 14',126,816,'end')             # 바 내부
add+=leader(411.4,520.0,540,490,'부재2 폭 14 (세로 스트립)',546,494)       # 스트립 상단 내부
add+=leader(373.5,700.0,520,820,'오프셋 X·Y +23',526,824)                  # 스트립 좌측면
# --- RIGHT (cx=866.8, cy=226.4): 포스트 x 828.9..904.7(중앙), 바 y 313.1..388.9 전폭
# 런115 2차 눈검사: FRONT 우측 gutter 라벨(y 114·384)과 RIGHT 좌측 라벨(y 124·394) 충돌 →
# RIGHT 라벨을 포스트 상단 수직 리더 + 우측 외곽으로 이동해 분리.
add+=leader(866.8,80.0,866.8,58,'부재3 폭 14',866.8,52,'middle')          # 포스트 상단 수직 리더
add+=leader(990.0,350.0,1080,300,'부재1 두께 14',1086,296)                # 바 우측 내부 → 우외곽
out=src.replace('</svg>', add+'</svg>')
open('dim_sheets/t12_blueprint_overlay.svg','w').write(out)
print('overlay v2 written', len(out), 'B')
