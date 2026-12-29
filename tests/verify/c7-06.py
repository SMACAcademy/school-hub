"""Independent answers for the practice questions of c7-06."""
from itertools import permutations
from math import prod
PAR = lambda n: 'Odd' if n % 2 else 'Even'
def says(h): return [sum(1 for x in h[:i] if x > h[i]) for i in range(len(h))]
def order(q): return next(p for p in permutations(range(1, len(q) + 1)) if says(p) == q)  # brute force: the only line of heights
def ways(n):  # count the rhythms one by one
    todo, c = [n], 0
    while todo:
        m = todo.pop()
        if m == 0: c += 1
        todo += [m - s for s in (1, 2) if m >= s]
    return c
LN = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
def solve(k, p):
    if k == 'say': return says(p['h'])[p['k'] - 1]
    if k == 'zeros': return says(p['h']).count(0)
    if k == 'max': return max(says(p['h']))
    if k == 'last': o = order(p['q']); return sum(x > o[-1] for x in o) + 1
    if k == 'tall': o = order(p['q']); return o.index(max(o)) + 1
    if k == 'sum': return PAR(sum(p['a']))
    if k == 'count': return PAR(sum([7] * p['a'] + [4] * p['b']))
    if k == 'lamp':
        s = p['st']
        for _ in range(p['n']): s = not s
        return 'On' if s else 'Off'
    if k == 'can':
        r = {0}
        for _ in range(p['n']): r = {x + o for x in r for o in range(1, p['s'] + 1, 2) if x + o <= p['s']}
        return 'Yes' if p['s'] in r else 'No'
    if k == 'prod': return PAR(prod(p['f']))
    if k == 'prods': return PAR(p['a'] * p['b'] + p['c'])
    if k == 'domino': return p['a'] * p['b'] // 2
    if k == 'nth': return [x for x in range(1, 2 * p['n'] + 1) if x % 2 == (1 if p['o'] else 0)][p['n'] - 1]
    if k == 'kind': v = {PAR(p['a'] * n + p['b']) for n in range(1, 30)}; return 'Sometimes odd, sometimes even' if len(v) > 1 else 'Always ' + v.pop().lower()
    if k == 'pos': return len([x for x in range(1, p['v'] + 1) if x % 2 == p['v'] % 2])
    if k == 'between': return list(range(p['a'], p['b'], 2))[-1]
    if k == 'cell':  # the only value of "?" that some full grid allows
        g, R, K = p['g'], p['R'], p['K']; q = g.index('?'); known = [x for x in g if isinstance(x, int)]; free = [x for x in range(1, 10) if x not in known]; idx = [i for i in range(9) if not isinstance(g[i], int)]; ok = set()
        for f in permutations(free, len(idx)):
            v = list(g)
            for i, x in zip(idx, f): v[i] = x
            if v[q] in ok: continue
            if all(R[i] == '' or sum(v[3 * i:3 * i + 3]) == R[i] for i in range(3)) and all(K[i] == '' or sum(v[i::3]) == K[i] for i in range(3)): ok.add(v[q])
        assert len(ok) == 1, ok
        return ok.pop()
    if k == 'third': return sum(range(1, 10)) - sum(p['o'])
    if k == 'hole':
        g = p['g']; q = g.index('?'); s = {sum(g[i] for i in l) for l in LN if q not in l}; assert len(s) == 1; s = s.pop(); r = {s - sum(g[i] for i in l if i != q) for l in LN if q in l}; assert len(r) == 1; return r.pop()
    if k == 'msum': return sum(p['m'] + d for d in (3, -4, 1))
    if k == 'mid': return p['s'] / 3
    if k == 'cons': return sum(range(p['a'], p['a'] + 9)) / 3
    if k == 'opp': return 3 * p['m'] - p['m'] - p['x']
    if k == 'op':
        t = [0, 0, p['S']]; t = [x * (p['e'] if p['op'] != 'add' else 1) + (p['c'] if p['op'] != 'mul' else 0) for x in t]; return sum(t)
    if k == 'next': return p['a'] + p['b']
    if k == 'prev': return p['b'] - p['a']
    if k == 'next2': return p['b'] + p['a'] + p['b']
    if k == 'ways': return ways(p['n'])
    if k == 'vpar':
        a, b = 1, 2
        for _ in range(p['n'] - 1): a, b = b, a + b
        return PAR(a)
    if k == 'crypt':
        W = p['ad'] + [p['res']]; L = sorted({c for w in W for c in w if c.isalpha()}); S = set()
        for d in permutations('0123456789', len(L)):
            t = str.maketrans(dict(zip(L, d))); v = [w.translate(t) for w in W]
            if any(len(x) > 1 and x[0] == '0' for x in v): continue
            if sum(map(int, v[:-1])) == int(v[-1]): S.add(d)
        assert len(S) == 1, (W, S)
        return int(dict(zip(L, S.pop()))[p['L']])
