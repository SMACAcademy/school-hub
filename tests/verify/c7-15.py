"""Independent answers for the practice questions of c7-15. solve(kind, params) must not look at the JavaScript answer."""
from fractions import Fraction as F
def root(f):  # f is linear in its letter: find the zero from two values, then substitute back
    a, b = F(f(F(0))), F(f(F(1))); assert a != b; x = -a / (b - a); assert f(x) == 0; return x
def solve(k, p):
    g = lambda n: F(str(p[n]))
    if k == 'lin': return root(lambda x: g('a') * x + g('b') - g('c') * x - g('d'))
    if k == 'div': return root(lambda x: x / g('a') + g('b') - g('d'))
    if k == 'br': return root(lambda x: g('a') * (x + g('b')) + g('e') - g('c') * (x + g('g')) - g('d'))
    if k == 'mob':  # every pair of weights that fits the disc
        r = {(s, h) for s in range(1, 200) for h in range(1, 200) if s + p['n'] * h == p['m'] * s and 2 * p['m'] * s == p['T']}; assert len(r) == 1; return r.pop()[1]
    if k == 'f0': return f"{p['a']}x+{p['b']}={p['d']}"
    if k == 'f1': return [f"{p['a']}n-{p['b']}={p['d']}", f"n/{p['a']}+{p['c']}={p['b'] + p['c']}", f"{p['a']}(n+{p['c']})={p['d']}"][p['f']]
    if k == 'f2':
        s, A, t, B, m, d, x = (p[c] for c in ('s', 'A', 't', 'B', 'sum', 'k', 'x'))
        if p['f'] == 0: assert s + A * x == t + B * x; return f'{s}+{A}d={t}+{B}d'
        if p['f'] == 1: return f'r+(r+{d})={m}'
        return f'{5 * A}(f+{B})={5 * A * (x + B)}'
    if k == 'ex': return p['V'] - p['m']
    if k == 'kn': x = (g('d') - g('b')) / g('a'); return g('s') * (g('a') * x + g('b')) + g('u')
    if k == 'times': return next(n for n in range(1, 2000) if n + p['m'] * n == p['S'])
    if k == 'more': return next(n for n in range(1, 2000) if n + n + p['g'] == p['S'])
    if k == 'cons': return next(n for n in range(0, 2000) if n + n + 1 + n + 2 == p['S'])
    if k == 'half': return next(n for n in range(1, 2000) if F(n, p['q']) + p['h'] == n)
    if k == 'legs': return next(c for c in range(p['H'] + 1) if 4 * c + 2 * (p['H'] - c) == p['F'])
    if k == 'menu': return next(t for t in range(1, 2000) if p['a'] * t + p['b'] * (t + p['g']) == p['T'])
    if k in ('seq', 'can'):
        v, n = p['f'], 1
        while v < p['N']: v += p['s'] - p['f']; n += 1
        return n if k == 'seq' else f'Yes, step {n}' if v == p['N'] else 'No'
    if k == 'slip':  # solve line 1, then test every line with that number
        a, b, c, d = (F(z).limit_denominator(5000) for z in p['L'][0]); x = (d - b) / (a - c)
        for i, L in enumerate(p['L'][1:], 2):
            a, b, c, d = (F(z).limit_denominator(5000) for z in L)
            if a * x + b != c * x + d: return f'Line {i}'
        return 'No line is wrong'
