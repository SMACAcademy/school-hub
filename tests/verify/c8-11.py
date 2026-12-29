"""Independent answers for the practice questions of c8-11."""
from fractions import Fraction as Fr
from math import isqrt, sqrt
def carpet(b, n):
    g, h = 1, 0
    for _ in range(n): h, g = h + g, g * b
    return g, h
def fold(cells):
    """roll a cube over the net; return {cell: side that touches the paper} or None"""
    cs = {tuple(c) for c in cells}; st = tuple(cells[0]); out = {}; todo = [(st, (0, 1, 2, 3, 4, 5))]  # bottom top east west south north
    while todo:
        c, o = todo.pop()
        if c in out: continue
        out[c] = o[0]; b, t, e, w, s, n = o
        for d, q in {(1, 0): (e, w, t, b, s, n), (-1, 0): (w, e, b, t, s, n), (0, 1): (s, n, e, w, t, b), (0, -1): (n, s, e, w, b, t)}.items():
            m = (c[0] + d[0], c[1] + d[1])
            if m in cs and m not in out: todo.append((m, q))
    return out
def isnet(c): f = fold(c); return len(f) == 6 and len(set(f.values())) == 6
OPP = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4}
def solid(pr, n):
    base = range(n)
    if pr: E = {frozenset(((i, 0), ((i + 1) % n, 0))) for i in base} | {frozenset(((i, 1), ((i + 1) % n, 1))) for i in base} | {frozenset(((i, 0), (i, 1))) for i in base}; F = 2 + n
    else: E = {frozenset(((i, 0), ((i + 1) % n, 0))) for i in base} | {frozenset(((i, 0), 'tip')) for i in base}; F = 1 + n
    return {'F': F, 'E': len(E), 'V': len(set().union(*E))}
def solve(k, p):
    if k == 'left': return carpet(p['b'], p['n'])[0]
    if k == 'next': return p['now'] * p['b']
    if k == 'holes': return carpet(p['b'], p['n'])[1]
    if k == 'hnext': return p['h'] + p['r']
    if k == 'area': return float(p['A'] * Fr(p['b'], p['of']) ** p['n'])
    if k == 'ksides': s = p['m']; [s := s * 4 for _ in range(p['n'])]; return s
    if k == 'kper': return float(p['m'] * p['s'] * Fr(4, 3) ** p['n'])
    if k == 'kinv': return next(n for n in range(12) if p['m'] * 4 ** n == p['S'])
    if k == 'fev': return solid(p['pr'], p['n'])[p['w']]
    if k == 'base': return next(n for n in range(3, 60) if solid(p['pr'], n)[p['w']] == p['v'])
    if k == 'euler': F, E, V = p['F'], p['E'], p['V']; return E - V + 2 if F is None else F + V - 2 if E is None else E - F + 2
    if k == 'isnet': g = [isnet(c) for c in p['all']]; assert sum(g) == 1; return 'ABCD'[g.index(True)]
    if k == 'opp':
        f = fold(p['cells']); assert isnet(p['cells']); c = tuple(p['cells'][p['t'].index(p['a'])])
        return next(p['t'][i] for i, q in enumerate(p['cells']) if f[tuple(q)] == OPP[f[c]])
    if k == 'circ': return float(2 * Fr(22, 7) * p['r'])
    if k == 'rad': return float(p['c'] / (2 * Fr(22, 7)))
    if k == 'boxnet': a, b, c = p['a'], p['b'], p['c']; return 2 * a * b + 2 * b * c + 2 * a * c
    if k == 'cone': return 360 * p['r'] / p['l']
    if k == 'conr': return round(p['a'] * p['l'] / 360, 9)
    if k == 'path': return min(sqrt((p['a'] + p['b']) ** 2 + p['c'] ** 2), 1e9)
    if k == 'corner': a, b, c = p['d']; return min(sqrt((a + b) ** 2 + c * c), sqrt((a + c) ** 2 + b * b), sqrt((b + c) ** 2 + a * a))
    if k == 'proj': return isqrt(p['L'] ** 2 - p['h'] ** 2)
    if k == 'stick': return isqrt(p['p'] ** 2 + p['h'] ** 2)
    if k == 'rise': return isqrt(p['L'] ** 2 - p['p'] ** 2)
    if k == 'cubes': return sum(map(sum, p['H']))
    if k == 'vh':
        H = p['H']; return ', '.join(str(v) for v in ([max(r[x] for r in H) for x in range(3)] if p['v'] == 'f' else [max(r) for r in H[::-1]]))
    if k == 'plan':
        M = p['M']; return [sum(max(r[x] for r in M) for x in range(3)), sum(max(r) for r in M), sum(v > 0 for r in M for v in r)][p['m']]
