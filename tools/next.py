"""다음에 조사할 밭을 순서대로 보여 줍니다. 사용법: python -X utf8 tools/next.py [개수]"""
import json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
L = lambda f: json.load(open(os.path.join(R, f), encoding='utf-8'))
N = L('nodes.json'); K = {n['i']: n for n in N}
have = {r['i']: r for r in L('regions.json')}; skip = {s['i'] for s in L('tools/skipped.json')}
def path(n):
    o = []
    while n.get('p') is not None and n['p'] in K: n = K[n['p']]; o.append(n)
    return o
top = lambda n: ' '.join(x.get('k', '') + ' ' + x['n'] for x in path(n))
def rank(n):
    t, p = n['t'], top(n)
    if n['i'] in skip: return None
    if n['i'] not in have:
        if t == 'gc': return 0 if '부르고뉴' in p else 2
        if t == 'pc': return 1
        return None
    # 설명은 있지만 공식 자료와 맞춰 보지 않은 곳: 큰 산지부터
    if not have[n['i']].get('v') and t in ('country', 'region', 'sub', 'aoc', 'denom', 'vineyard'):
        return 3 + ('country', 'region', 'sub', 'aoc', 'denom', 'vineyard').index(t)
Q = sorted((r, -(n.get('w') or 0), n.get('p') or 0, n['i']) for n in N for r in [rank(n)] if r is not None)
k = int(sys.argv[1]) if len(sys.argv) > 1 else 10
print('남은 곳', len(Q))
for r, _, _, i in Q[:k]:
    n = K[i]; print(json.dumps({'i': i, 'n': n['n'], 'k': n.get('k'), '종류': n['t'], '위치': ' > '.join(x['n'] for x in reversed(path(n))), '지도넓이ha': n.get('a'), '할일': '새로 쓰기' if i not in have else '공식 자료와 맞춰 고치기', '지금설명': have.get(i)}, ensure_ascii=False))
print('이미 있는 와이너리:', ', '.join(v['o'] for v in L('wineries.json')))
