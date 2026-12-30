"""Independent answers for the practice questions of c9-08: the terms are made one by one, not with the page's formulas."""
from fractions import Fraction as F

def only(it):
    r = list(it); assert len(r) == 1, r; return r[0]
def add(a, d, n):  # term n of an AP, step by step
    for _ in range(n - 1): a += d
    return a
def mul(a, r, n):  # term n of a GP, step by step
    for _ in range(n - 1): a *= r
    return a
def ratio(L):
    r = F(L[1], L[0]); assert all(F(b, a) == r for a, b in zip(L, L[1:])); return r
def diff(p):  # the only whole d that leads from the first clue to the second
    return only(d for d in range(-60, 61) if add(p['x'], d, p['j'] - p['i'] + 1) == p['y'])
def cut(m, k, n):  # squares and their size after n cuts
    pieces = [F(1)]
    for _ in range(n): pieces = [x / m for x in pieces for _ in range(k)]
    return pieces

def solve(k, p):
    if k == 'poly': a, b, c = p['c']; return sum([a] * p['n']) * p['n'] + sum([b] * p['n']) + c
    if k == 'exp': return mul(p['c'], p['q'], p['n']) + p['e']
    if k in ('which', 'is', 'below'):
        T = [add(p['a'] + p['b'], p['a'], n) for n in range(1, 90)]
        if k == 'which': return T.index(p['N']) + 1
        if k == 'below': return sum(t < p['N'] for t in T)
        return f"Yes, term {T.index(p['N']) + 1}" if p['N'] in T else 'No'
    if k == 'rec':
        t = p['L'][0]
        for _ in range(p['n'] - 1): t = p['m'] * t + p['d']
        return t
    if k == 'vf':
        a, b = p['a'], p['b']
        for _ in range(p['n'] - 1): a, b = b, a + b
        return a
    if k == 'toex': return lambda n: p['a'] + (n - 1) * p['d']
    if k == 'apq': return add(F(p['a'], p['q']), F(p['d'], p['q']), p['n'])
    if k in ('apv', 'aprule'):
        L = p['L']; d = L[1] - L[0]; assert all(b - a == d for a, b in zip(L, L[1:]))
        return add(L[0], d, p['n']) if k == 'apv' else (lambda n: L[0] + (n - 1) * d)
    if k == 'mult': return sum(x % p['k'] == 0 for x in range(p['A'] + 1, p['B']))
    if k == 'dd': return diff(p)
    if k == 'far': return add(p['x'], diff(p), p['n'] - p['i'] + 1)
    if k == 'run': return sum(range(p['a'], p['b'] + 1, p['s']))
    if k == 'inv': return only(n for n in range(1, 99) if sum(range(n + 1)) == p['N'])
    if k == 'gpv': return mul(p['L'][0], ratio(p['L']), p['n'])
    if k == 'gpw': return only(n for n in range(1, 15) if mul(p['L'][0], ratio(p['L']), n) == p['N'])
    if k == 'gpf': return mul(p['x'], p['r'], p['j'] - p['i'] + 1)
    if k == 'gpr': return only(r for r in range(1, 20) if mul(p['x'], r, p['g'] + 1) == p['y'])
    if k == 'kind':
        L = p['L']; A = len({b - a for a, b in zip(L, L[1:])}) == 1; G = len({F(b, a) for a, b in zip(L, L[1:])}) == 1
        assert not (A and G); return 'an AP' if A else 'a GP' if G else 'neither of them'
    if k == 'ratio': return ratio([F(*x) for x in p['L']])
    if k == 'gpq': return mul(F(p['c']), F(p['n'], p['d']), p['k'] + 1)
    if k == 'mul': return mul(p['a'], p['r'], p['n'] + 1)
    if k == 'add': return add(p['a'], p['d'], p['n'])
    if k == 'cnt': return len(cut(p['m'], p['k'], p['n']))
    if k == 'area': return sum(cut(p['m'], p['k'], p['n']))
    if k == 'dist':
        s, h, hits = F(0), F(p['h']), 0
        while True:
            s += h; hits += 1
            if hits == p['m']: return s
            h = h * p['t'] / 100; s += h
