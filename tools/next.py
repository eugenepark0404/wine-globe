"""오늘 조사할 곳을 섞어서 보여 줍니다. 사용법: python -X utf8 tools/next.py [산지 수] [밭 수] [날짜 YYYY-MM-DD]
산지: 설명은 있지만 공식 자료와 맞춰 보지 않은 곳. 주요 산지부터, 날마다 다른 산지를 돌아가며 고릅니다.
밭: 밭의 특성이 중요한 부르고뉴, 알자스, 독일, 바르바레스코에서 섞어 고릅니다."""
import collections, datetime, json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
L = lambda f: json.load(open(os.path.join(R, f), encoding='utf-8'))
N = L('nodes.json'); K = {n['i']: n for n in N}
have = {r['i']: r for r in L('regions.json')}; skip = {s['i'] for s in L('tools/skipped.json')}
a = sys.argv[1:]; nr = int(a[0]) if a else 6; nv = int(a[1]) if len(a) > 1 else 4
day = (datetime.date.fromisoformat(a[2]) if len(a) > 2 else datetime.date.today()).toordinal()
def path(n):
    o = [n]
    while o[-1].get('p') in K: o.append(K[o[-1]['p']])
    return o[::-1]
P = {n['i']: path(n) for n in N}
def turn(groups, k, step):
    """묶음을 날마다 다른 곳에서 시작해 하나씩 돌아가며 k개를 고릅니다."""
    g = [list(x) for x in groups if x]; o = []
    if not g: return o
    s = day * step % len(g); g = g[s:] + g[:s]
    while len(o) < k and any(g):
        for x in g:
            if x and len(o) < k: o.append(x.pop(0))
    return o
# 산지
LV = {'country': 0, 'region': 1, 'sub': 2, 'aoc': 3, 'pt': 3, 'denom': 4, 'wide': 4}
G = collections.defaultdict(list); W = collections.Counter()
for n in N:
    if n['t'] in LV:
        key = tuple(x['i'] for x in P[n['i']][:2])
        if n['t'] == 'region': W[key] += n.get('w') or 0
        if n['i'] in have and not have[n['i']].get('v') and n['i'] not in skip: G[key].append(n)
for x in G.values(): x.sort(key=lambda n: (LV[n['t']], -(n.get('w') or 0), -(n.get('a') or 0), n['i']))
order = sorted(G, key=lambda k: (-W[k], k)); big, small = [G[k] for k in order[:24]], [G[k] for k in order[24:]]
reg = turn(big, nr, nr); reg += turn(small, nr - len(reg), nr)
# 밭
V = collections.defaultdict(lambda: collections.defaultdict(list))
for n in N:
    if n['i'] in have or n['i'] in skip or n['t'] not in ('gc', 'pc', 'vineyard'): continue
    s = ' > '.join(x['n'] for x in P[n['i']])
    f = '부르고뉴 그랑 크뤼' if 'Bourgogne' in s and n['t'] == 'gc' else '부르고뉴 프리미에 크뤼' if 'Bourgogne' in s and n['t'] == 'pc' else '알자스' if 'Alsace' in s and n['t'] == 'gc' else '독일' if s.startswith('Deutschland') or s.startswith('Germany') else '바르바레스코' if 'Barbaresco' in s else None
    if f: V[f][n['p']].append(n)
for f in V.values():
    for x in f.values(): x.sort(key=lambda n: (-(n.get('w') or 0), -(n.get('a') or 0), n['i']))
def one(f):
    x = turn([V[f][k] for k in sorted(V[f])], 1, 1)
    if x: V[f][x[0]['p']].remove(x[0])
    return x
vin = []
for f in ['부르고뉴 그랑 크뤼', '알자스', '부르고뉴 프리미에 크뤼', ('독일', '바르바레스코')[day % 2]] + ['부르고뉴 프리미에 크뤼', '부르고뉴 그랑 크뤼', '알자스', '독일', '바르바레스코'] * nv:
    if len(vin) < nv: vin += one(f)
print('남은 산지', sum(map(len, G.values())) , '/ 남은 밭', sum(1 for n in N if n['i'] not in have and n['i'] not in skip and n['t'] in ('gc', 'pc', 'vineyard')))
for h, x in (('산지', reg), ('밭', vin)):
    print(f'[{h} {len(x)}곳]')
    for n in x: print(json.dumps({'i': n['i'], 'n': n['n'], 'k': n.get('k'), '종류': n['t'], '위치': ' > '.join(q['n'] for q in P[n['i']][:-1]), '지도넓이ha': n.get('a'), '지금설명': have.get(n['i'])}, ensure_ascii=False))
print('이미 있는 와이너리:', ', '.join(v['o'] for v in L('wineries.json')))
