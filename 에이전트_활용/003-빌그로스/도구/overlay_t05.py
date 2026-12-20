#!/usr/bin/env python3
"""런114 — t05 원도면 오버레이 병합 (뷰별 스케일 일반화 첫 적용)
원칙(런111): 원도면에 없던 것만 추가(중복 금지), 기존 치수 유지.
TOP: 스케일 4.0626px/mm, 중심 (286.8,656.4) — PCD 점선원 + 리더 3본
FRONT: 스케일 5.7455px/mm, 중심 (286.8,226.4) — 리더 3본 (보스/본체두께/보어)
"""
import re
RED='#dc2626'
src=open('t05_blueprint.svg').read()

def leader(x1,y1,x2,y2,text,tx,ty,anchor='start'):
    c=f'<g stroke="{RED}" stroke-width="1.6" fill="none">'
    c+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
    c+=f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.6" fill="{RED}" stroke="none"/>'
    c+='</g>'
    c+=f'<text x="{tx:.1f}" y="{ty:.1f}" font-family="Noto Sans KR" font-size="14" fill="{RED}" text-anchor="{anchor}" stroke="none">{text}</text>'
    return c

add=''
# --- TOP: PCD 점선원 (원도면에 PCD 원 없음 → 추가)
add+=f'<circle cx="286.8" cy="656.4" r="{28*4.0626:.2f}" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="6,4"/>'
# TOP 리더 3본
add+=leader(286.8+60.95*0.7071, 656.4-60.95*0.7071, 150, 520, 'Ø30 보스', 100, 515)          # 보스 상좌
add+=leader(286.8+24.4*0.7071, 656.4+24.4*0.7071, 110, 780, 'Ø12 보어(비관통)', 60, 798)      # 보어 하좌
add+=leader(286.8+113.75, 656.4, 520, 760, 'Ø7 ×4 · PCD 56', 528, 780)                        # 볼트홀(28,0)
# --- FRONT (s=5.7455, cy=226.4): z=+11 상단 y=163.2, 플레이트 두께 6 → z -11..-5
add+=leader(373.1, 163.2, 560, 140, 'Ø30 보스', 566, 145)                                     # 보스 실루엣 우상단
add+=leader(500.0, 272.4, 560, 300, '본체 두께 6.0', 566, 306)                                # 플레이트 우측
add+=leader(311.2, 200.0, 470, 120, 'Ø12 보어(히든)', 450, 120)                       # 보어 히든선
out=src.replace('</svg>', add+'</svg>')
open('t05_blueprint_overlay.svg','w').write(out)
print('overlay written', len(out), 'B')
