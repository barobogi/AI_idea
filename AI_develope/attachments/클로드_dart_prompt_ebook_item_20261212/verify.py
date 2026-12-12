"""검증 단계: 답변 속 모든 숫자를 원문 또는 원문에서 다시 계산한 값과 대조한다."""
import re, sys
src = open(sys.argv[1], encoding='utf-8').read() + open(sys.argv[2], encoding='utf-8').read()
out = '\n'.join(l for l in open(sys.argv[3], encoding='utf-8').read().splitlines() if not l.startswith('#'))  # 제목줄 제외
src_nums = {n.replace(',', '') for n in re.findall(r'\d[\d,]*\.?\d*', src)}
v = lambda x: x
# 원문 숫자만으로 다시 계산한 값 (수식 공개)
calc = {
 '10.9': (333605938/300870903-1)*100, '33.2': (43601051/32725961-1)*100,
 '28.9': 177730304/614111577*100, '309.8': 414446231/133767049*100,
 '214774276': 90800375+123973901, '2.08': 106097351/51127642,
 '36.8': (71995171/52636828-1)*100, '50.8': 254165691/500626123*100,
}
ok, calc_ok, bad = 0, 0, []
for raw in re.findall(r'\d[\d,]*\.?\d*', out):
    n = raw.replace(',', '').rstrip('.')
    if n in src_nums:
        ok += 1
    elif n in calc and abs(round(calc[n], 2 if n=='2.08' else 1) - float(n)) < 1e-9:
        calc_ok += 1
    else:
        bad.append(raw)
print(f'원문 일치 {ok}개, 재계산 일치 {calc_ok}개, 근거 없음 {len(bad)}개')
for b in bad: print('  근거 없음:', b)
# 기간 혼동 점검: 9개월 누적과 12개월 값을 성장률로 바로 비교한 문장
for line in out.splitlines():
    if '1월~9월' in line and '1월~12월' in line and re.search(r'증가|감소|성장', line) and '않았' not in line:
        print('  기간 혼동 의심:', line.strip())
