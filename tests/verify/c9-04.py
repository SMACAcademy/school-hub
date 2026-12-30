"""Independent answers for the practice questions of c9-04 (identities are never trusted: everything is recomputed or tested at many points)."""
from fractions import Fraction as F
from itertools import product
PTS = [F(n, d) for n in (-7, -3, -1, 2, 5, 11) for d in (1, 2, 3)]
def same(f, g, n): return all(f(*t) == g(*t) for t in list(product(PTS, repeat=n)))
def pairs(s, m): return next([a, s - a] for a in range(-200, 201) if a * (s - a) == m)
def only_first(o, good): assert good(o[0]) and not any(good(x) for x in o[1:]); return True
def solve(k, p):
    if k == 'sq': return lambda **e: (p['p'] * e[p['v']] + p['q'] * (e[p['w']] if p['w'] else 1)) * (p['p'] * e[p['v']] + p['q'] * (e[p['w']] if p['w'] else 1))
    if k == 'nsq': return sum(p['n'] for _ in range(p['n']))
    if k == 'psq0': return next(n for n in range(1, 400) if n * n == p['n'] ** 2)
    if k == 'psq1': return next([a, b] for a in range(1, 60) for b in range(1, 60) if a * a == p['A'] and b * b == p['C'] and 2 * a * b == abs(p['B']))
    if k == 'psq2': return next(m for m in range(1, 2000) if m * m == 4 * p['A'] * p['C'])           # discriminant 0
    if k == 'sumsq': return p['s'] ** 2 - p['m'] - p['m']
    if k == 'pair':                                                                                 # coefficient by brute force: f(1,1)-f(1,0)-f(0,1)
        def f(i, j): v = [0, 0, 0]; v[p['i']] = i; v[p['j']] = j; return sum(c * x for c, x in zip(p['c'], v)) ** 2
        return f(1, 1) - f(1, 0) - f(0, 1)
    if k == 'prod': return p['a'] * p['b']
    if k == 'dsqn': return p['a'] * p['a'] - p['b'] * p['b']
    if k == 'dsqf': return only_first(p['o'], lambda o: same(lambda x, y: (o[0] * x + o[1] * y) * (o[2] * x + o[3] * y), lambda x, y: p['p'] ** 2 * x * x - p['q'] ** 2 * y * y, 2))
    if k == 'mul': return lambda **e: (p['p'] * e[p['v']] + p['a']) * (p['q'] * e[p['v']] + p['b'])
    if k == 'split': return pairs(p['s'], p['m'])
    if k == 'fac': return only_first(p['o'], lambda o: same(lambda x: (o[0] * x + o[1]) * (o[2] * x + o[3]), lambda x: p['A'] * x * x + p['B'] * x + p['C'], 1))
    if k == 'ccoef':                                                                                # from differences of g(x) = (x+n)^3 - x^3 - n^3 = Ax^2 + Bx
        g = lambda x: (x + p['n']) ** 3 - x ** 3 - p['n'] ** 3; A = F(g(1) + g(-1), 2); B = F(g(1) - g(-1), 2); return A if p['sq'] else B
    if k == 'cub': return lambda x: (p['p'] * x + p['q']) * (p['p'] * x + p['q']) * (p['p'] * x + p['q'])
    if k == 'ssum':
        s = p['s']; x, y = next((x, y) for x in range(1, 40) for y in range(1, 40) if x + s * y == p['d'] and x * y == p['m']); return x ** 3 + s * y ** 3
    if k == 'bad1': return next(x for x in range(-60, 61) if p['m'] * x + p['c'] == 0)
    if k == 'simp':
        (a, b), (c, d) = p['T'], p['B']; bot = lambda x: x * x + c * x + d; pts = [F(n, 7) for n in range(-90, 91) if n % 7]
        return only_first(p['o'], lambda o: all((x * x + a * x + b) * (x + o[1]) == (x + o[0]) * bot(x) for x in pts))
    if k == 'bad2': return [x for x in range(-60, 61) if x * x + p['s'] * x + p['m'] == 0]
