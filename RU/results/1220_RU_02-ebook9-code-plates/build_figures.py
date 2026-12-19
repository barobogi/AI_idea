from pathlib import Path
from html import escape

HERE = Path(__file__).resolve().parent
BG, INK, MUTED, TEAL, LIGHT, RULE, RED, PINK = '#fcfaf7','#232c2c','#475655','#14564d','#e4f0ec','#cbdad4','#8d382c','#f8ebe5'

class Fig:
    def __init__(self,w,h,title,desc):
        self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title description" xml:lang="ko">', f'<title id="title">{escape(title)}</title>', f'<desc id="description">{escape(desc)}</desc>']
        self.rect(0,0,w,h,BG)
    def rect(self,x,y,w,h,fill='white',r=0,stroke='none',sw=1): self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def line(self,x1,y1,x2,y2,stroke=RULE,sw=2,dash=''):
        self.parts.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def text(self,x,y,t,s=29,fill=INK,weight=500,anchor='start'):
        self.parts.append(f'<text x="{x}" y="{y}" font-family="Noto Sans CJK KR, Apple SD Gothic Neo, Malgun Gothic, sans-serif" font-size="{s}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(t)}</text>')
    def save(self,name): (HERE/name).write_text('\n'.join(self.parts+['</svg>','']),encoding='utf-8')

def panel(f,x,y,w,h,title):
    f.rect(x,y,w,h,'#fff',18,RULE,2); f.rect(x+10,y+10,w-20,62,LIGHT,12); f.text(x+24,y+52,title,30,TEAL,700)

f=Fig(840,1188,'표지 대체 도판 시안','두 장의 표가 거래 기준으로 연결된 표지 그림. 실제 책 제목 대신 자리표시를 사용했습니다.')
f.rect(56,52,728,1084,'white',24,RULE,2); f.text(111,149,'표지 도판 시안',31,TEAL,700); f.text(111,254,'두 표를 맞춰',70,INK,700); f.text(111,342,'한 줄씩 확인',70,INK,700); f.text(112,409,'실제 제목과 부제는 조판에서 넣습니다.',26,MUTED)
for x,name in [(110,'기준 표'),(462,'비교 표')]:
    panel(f,x,528,268,340,name)
    for n in range(3):
        y=660+n*69; f.rect(x+27,y-31,214,48,LIGHT if n==1 else BG,9); f.line(x+47,y-6,x+96,y-6,TEAL if n==1 else RULE,7); f.line(x+125,y-6,x+214,y-6,TEAL if n==1 else RULE,7)
for y in [653,722,791]: f.line(389,y,451,y,TEAL if y==722 else RULE,5 if y==722 else 2)
f.line(112,964,728,964); f.text(112,1024,'거래 ID로 짝을 찾고 금액을 대조합니다.',29,INK,600); f.text(112,1072,'배치 검토용 · 최종 표지 아님',24,MUTED); f.save('01-cover.svg')

f=Fig(720,480,'두 표에서 같은 ID 찾기','두 표의 행 번호가 달라도 A는 A와 B는 B와 연결합니다. 코드 도판용 가상 예입니다.')
f.text(36,65,'같은 ID끼리 연결',42,INK,700); panel(f,36,107,256,298,'기준 표'); panel(f,428,107,256,298,'비교 표')
for x,t,y in [(61,'A',227),(61,'B',333),(453,'B',227),(453,'A',333)]:
    f.rect(x-4,y-40,207,63,BG,9); f.text(x+17,y+2,t,34,INK,700)
f.line(306,226,414,331,TEAL,4); f.line(306,332,414,225,TEAL,4,'8 8'); f.text(36,452,'줄 순서가 아니라 ID가 기준',30,MUTED,600); f.save('07-match.svg')

f=Fig(720,480,'횟수로 중복과 누락 구분','기준 표에 한 번씩 있는 가상 ID의 비교표 출현 수: A 2회는 중복 후보, B 0회는 누락 후보, C 1회는 존재 확인입니다.')
f.text(36,65,'횟수로 중복·누락 찾기',42,INK,700)
f.rect(36,107,648,288,'white',16,RULE,2); f.rect(46,117,628,55,LIGHT,10)
for x,t in [(66,'기준 ID'),(247,'비교표 횟수'),(465,'해석')]: f.text(x,153,t,28,TEAL,700)
for n,(i,c,j) in enumerate([('A','2회','중복 후보'),('B','0회','누락 후보'),('C','1회','존재 확인')]):
    y=216+66*n; f.text(66,y,i,33,INK,700); f.text(263,y,c,33,INK,600); f.text(465,y,j,29,RED if n<2 else TEAL,700); f.line(59,y+18,656,y+18)
f.text(36,451,'이상 행은 지우기 전에 원자료 확인',29,MUTED,600); f.save('09-count.svg')

f=Fig(720,480,'합계가 같아도 거래는 다릅니다','임의 단위의 가상 예입니다. 기준표의 A와 B는 4와 6, 비교표의 A와 C는 4와 6입니다. 양쪽 합계는 10이나 B가 빠지고 C가 추가됐습니다.')
f.text(36,65,'합계가 같아도 줄은 다름',41,INK,700); panel(f,36,107,314,250,'기준 표'); panel(f,370,107,314,250,'비교 표')
for x,t in [(63,'B'),(397,'C')]:
    f.text(x,221,'A',30); f.text(x+225,221,'4',32,INK,700,anchor='end'); f.rect(x-7,235,252,42,PINK,8); f.text(x,266,t,30,RED,700); f.text(x+225,266,'6',32,RED,700,anchor='end'); f.line(x-7,290,x+245,290); f.text(x,331,'합계',28,TEAL,700); f.text(x+225,331,'10',36,TEAL,700,anchor='end')
f.text(36,409,'합계 확인 후 ID와 금액을 다시 대조',29,INK,700); f.text(36,451,'가상 수치 · 임의 단위',27,MUTED); f.save('12-total.svg')
