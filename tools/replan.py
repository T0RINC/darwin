# One-off re-plan of unplayed frozen stages (run 20 Dec 2026, after feedback that Darwin was too hard and too zoology-heavy).
# Keeps the first KEEP stages exactly, rebuilds the rest with the balance rules, and keeps each date's mystery.
# Usage: python3 tools/replan.py KEEP   (then python3 build.py && node checkbank.js)
import json, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
KEEP = int(sys.argv[1])
b = json.loads((root / 'bank.json').read_text())
frozen = b['frozen']; N = len(frozen)
ZOO = {'mammals', 'birds', 'reptiles', 'fish', 'invertebrates'}
PLANT = {'plants', 'fungi'}
P = {p['q']: p for p in b['prompts']}; M = {m['q']: m for m in b['maps']}
th = lambda q: set(q['themes']) - {'tough'}
hard = lambda q: 'tough' in q['themes'] or min(a['p'] for a in q['a']) >= 20
zoo = lambda q: bool(th(q) & ZOO)
used = {t for st in frozen[:KEEP] for t in st[0]}
pool = [p for p in b['prompts'] if p['q'] not in used]
maps = [m for m in b['maps'] if m['q'] not in used]
# Easier first, but keep bank order among equals so new prompts mix in with older ones.
order = {p['q']: i for i, p in enumerate(b['prompts'])}
pool.sort(key=lambda p: (hard(p), min(a['p'] for a in p['a']) > 10, order[p['q']] % 37))
FORCE = {7: ('Name a vegetable bred from the wild cabbage, Brassica oleracea.', 'Pin any country where reindeer or caribou are native.')}  # Christmas Day
forced = {q for f in FORCE.values() for q in f}
pool = [p for p in pool if p['q'] not in forced]; maps = [m for m in maps if m['q'] not in forced]
prev_map = M.get(next(q for q in frozen[KEEP - 1][0] if q in M), {}).get('map')
new = []
for i in range(KEEP, N):
    picks = []
    def ok(q):
        T = set().union(*[th(x) for x in picks]) if picks else set()
        if th(q) & T: return False
        if zoo(q) and sum(zoo(x) for x in picks) >= 2: return False
        if hard(q) and any(hard(x) for x in picks): return False
        return True
    def take(q): picks.append(q); pool.remove(q)
    if i in FORCE: picks.append(P[FORCE[i][0]])
    if not any(th(x) & PLANT for x in picks):
        take(next(q for q in pool if th(q) & PLANT and ok(q)))
    if not any(not zoo(x) and not th(x) & PLANT for x in picks):
        take(next(q for q in pool if not zoo(q) and not th(q) & PLANT and ok(q)))
    for q in list(pool):
        if len(picks) == 5: break
        if ok(q): take(q)
    assert len(picks) == 5, f'stage {i+1} short'
    T = set().union(*[th(x) for x in picks]); z = sum(zoo(x) for x in picks)
    if i in FORCE: m = M[FORCE[i][1]]
    else:
        cand = [m for m in maps if not (set(m['themes']) & T) and m['map'] != prev_map and not (z >= 2 and set(m['themes']) & ZOO)]
        m = cand[0]
    if i not in FORCE: maps.remove(m)
    prev_map = m['map']
    new.append([[q['q'] for q in picks] + [m['q']], frozen[i][1]])
b['frozen'] = frozen[:KEEP] + new
(root / 'bank.json').write_text(json.dumps(b, ensure_ascii=False, indent=1))
for i, st in enumerate(new, KEEP + 1): print(i, ' | '.join(q[:44] for q in st[0]))
print('left for future stages:', len(pool), 'prompts,', len(maps), 'maps')
