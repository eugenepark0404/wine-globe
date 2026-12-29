"""새 내용을 파일에 넣습니다. 사용법: python -X utf8 tools/add.py 새내용.json
새내용.json = {"regions":[{"i":번호,"d":"설명","s":[["출처","https://…"]],"v":1}],
              "wineries":[wineries.json과 같은 모양], "skip":[{"i":번호,"why":"이유"}]}"""
import json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
L = lambda f: json.load(open(os.path.join(R, f), encoding='utf-8'))
def W(f, a): open(os.path.join(R, f), 'w', encoding='utf-8', newline='').write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in a) + '\n]\n' if a else '[]\n')
new = json.load(open(sys.argv[1], encoding='utf-8'))
r = {x['i']: x for x in L('regions.json')}
for x in new.get('regions', []): r[x['i']] = x
W('regions.json', [r[i] for i in sorted(r)])
v = L('wineries.json'); at = {x['i']: j for j, x in enumerate(v)}
for x in new.get('wineries', []):
    if x['i'] in at: v[at[x['i']]] = x
    else: v.append(x)
W('wineries.json', v)
s = {x['i']: x for x in L('tools/skipped.json')}
for x in new.get('skip', []): s[x['i']] = x
W('tools/skipped.json', [s[i] for i in sorted(s)])
print('넣었습니다:', {k: len(a) for k, a in new.items()})
