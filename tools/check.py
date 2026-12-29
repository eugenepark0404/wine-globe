"""올리기 전 검사. 하나라도 틀리면 실패(종료 코드 1). 사용법: python -X utf8 tools/check.py"""
import json, os, re, subprocess, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); bad = []
git = lambda *a: subprocess.run(['git', '-C', R, *a], capture_output=True).stdout
def ok(c, m):
    if not c: bad.append(m)
def L(f):
    try: return json.load(open(os.path.join(R, f), encoding='utf-8'))
    except Exception as e: bad.append(f'{f} 파일이 깨졌습니다: {e}'); return []
old = lambda f: json.loads(git('show', 'origin/main:' + f) or b'[]')
ch = set(git('-c', 'core.quotepath=off', 'diff', '--name-only', 'origin/main').decode().split('\n') + git('-c', 'core.quotepath=off', 'ls-files', '-o', '--exclude-standard').decode().split('\n')) - {''}
ok(ch, '바뀐 내용이 없습니다')
for f in ch: ok(f in ('regions.json', 'wineries.json', 'tools/skipped.json') or re.fullmatch(r'img/[a-z0-9-]+\.(jpg|png|webp)', f), f'건드리면 안 되는 파일이 바뀌었습니다: {f}')
K = {n['i'] for n in L('nodes.json')}
def src(s, w):
    ok(isinstance(s, list) and s, f'{w}: 출처가 없습니다')
    for x in s or []: ok(len(x) == 2 and x[0] and re.match(r'https?://[^\s"<>]+$', x[1]), f'{w}: 출처 주소가 이상합니다 {x}')
def text(d, w):
    ok(30 <= len(d) <= 420, f'{w}: 설명 길이 {len(d)}자'); ok(re.search('[가-힣]', d) and not re.search(r'<|http|�', d), f'{w}: 설명에 이상한 글자가 있습니다')
r, r0 = L('regions.json'), old('regions.json'); a, b = {x['i']: x for x in r}, {x['i']: x for x in r0}
ok(len(a) == len(r), '산지 번호가 겹칩니다'); ok(set(b) <= set(a), '있던 산지 설명이 사라졌습니다')
d = [i for i in a if a[i] != b.get(i)]; ok(len(d) <= 15, f'한 번에 너무 많이 바뀌었습니다: {len(d)}곳')
for i in d:
    x = a[i]; ok(i in K, f'지도에 없는 번호 {i}'); ok(set(x) <= {'i', 'd', 's', 'v'}, f'{i}: 모르는 항목'); text(x.get('d', ''), i); src(x.get('s'), i)
    if b.get(i, {}).get('v'): ok(x.get('v'), f'{i}: 확인된 표시가 사라졌습니다')
v, v0 = L('wineries.json'), old('wineries.json'); a, b = {x['i']: x for x in v}, {x['i']: x for x in v0}
ok(len(a) == len(v), '와이너리가 겹칩니다'); ok(set(b) <= set(a), '있던 와이너리가 사라졌습니다'); d2 = [i for i in a if a[i] != b.get(i)]; ok(len(d2) <= 3, '와이너리가 너무 많이 바뀌었습니다')
LIC = re.compile(r'^(CC0|CC BY(-SA)? [1-4]\.0( [a-z]{2})?|Public domain)$', re.I); used = set()
for x in v:
    w = x['i']; ok(re.fullmatch(r'[a-z0-9-]+', w), f'{w}: 이름표'); ok(all(x.get(k) for k in ('o', 'k', 'n', 'd', 'l', 'w', 's')), f'{w}: 빠진 항목'); ok(x.get('n') in K, f'{w}: 지도에 없는 산지')
    text(x.get('d', ''), w); src(x.get('s'), w); ok(not x.get('h') or re.match(r'https?://', x['h']), f'{w}: 홈페이지 주소')
    for g in x.get('w') or []: ok(len(g) == 2 and g[0] and g[1] and all(len(q) == 3 and q[0] and q[1] for q in g[1]), f'{w}: 라인업 모양이 다릅니다')
    for m in x.get('im') or []:
        used.add(m.get('f')); p = os.path.join(R, m.get('f', '?')); ok(all(m.get(k) for k in ('f', 't', 'by', 'lic', 'u')), f'{w}: 사진 정보가 빠졌습니다')
        ok(LIC.match(m.get('lic', '')), f"{w}: 쓸 수 없는 사진 조건 {m.get('lic')}"); ok(re.match(r'https://commons\.wikimedia\.org/', m.get('u', '')), f'{w}: 사진 출처는 위키미디어여야 합니다'); ok(os.path.isfile(p) and os.path.getsize(p) < 400000, f'{w}: 사진 파일이 없거나 400KB보다 큽니다')
if os.path.isdir(os.path.join(R, 'img')):
    for f in os.listdir(os.path.join(R, 'img')): ok('img/' + f in used, f'쓰지 않는 사진: img/{f}')
print('\n'.join('실패: ' + str(m) for m in bad) if bad else f'통과: 산지 {len(d)}곳, 와이너리 {len(d2)}곳 바뀜'); sys.exit(bool(bad))
