"""Independent answers for the practice questions of c9-10: every average is made by writing out all the values, with exact fractions."""
from fractions import Fraction as F
def f(x): return F(str(x))
def spread(x, w):
    """average of a list in which each value is written as often as its weight says"""
    w = [f(v) for v in w]; top = F(0); n = F(0)
    for a, b in zip(x, w): top += f(a) * b; n += b
    return top / n
def forced(s, a, b):
    """is the statement true for every choice of the two totals?"""
    D = (a, b); res = set()
    for T, U in ((100, 100), (100, 10000), (10000, 100)):
        n = [[F(v * t, 100) for v in q] for q, t in zip(D, (T, U))]
        res.add({'in': lambda: n[s[1]][s[2]] > n[s[1]][s[3]], 'no': lambda: n[s[2]][s[1]] > n[1 - s[2]][s[1]], 'tot': lambda: (T, U)[s[1]] > (T, U)[1 - s[1]],
                 'eqt': lambda: T == U, 'sh': lambda: F(n[s[2]][s[1]], (T, U)[s[2]]) > F(n[1 - s[2]][s[1]], (T, U)[1 - s[2]])}[s[0]]())
    return res == {True}
def solve(k, p):
    g = p.get
    if k == 'comb': return float(spread(p['a'], p['n']))
    if k == 'other': return float((f(p['m']) * sum(p['n']) - p['a'] * p['n'][0]) / p['n'][1])
    if k == 'size': return next(m for m in range(1, 500) if spread(p['a'], [p['n'], m]) == f(p['m']))
    if k == 'mix': return float(spread(p['x'], p['w']))
    if k == 'water':
        r = F(p['V'] * p['c'], p['t']) - p['V']; assert spread([p['c'], 0], [p['V'], r]) == p['t']; return float(r)
    if k == 'batch': return next(v for v in range(1, 1000) if spread([p['x'], p['y']], [p['w'], v]) == p['t'])
    if k == 'batch2': return next(v for v in range(1, 1000) if spread(p['x'] + [p['y']], p['w'] + [v]) == p['t'])
    if k == 'outof': return float(sum(F(100 * m * w, o) for m, o, w in zip(p['mk'], p['of'], p['w'])) / sum(p['w']))
    if k == 'review': return float(spread(p['x'] + [p['x'][0]] * (p['t'] - 1), p['n'] + [p['n'][0]] * (p['t'] - 1)))
    if k == 'add': L = [p['a']] * p['n'] + [p['v']]; return float(F(sum(L), len(L)))
    if k == 'rem': return next(x for x in range(1, 500) if x * (p['n'] - 1) + p['v'] == p['a'] * p['n'])
    if k == 'fix': return float(F(p['a'] * p['n'] - p['o'] + p['v'], p['n']))
    if k == 'need': return next(v for v in range(1, 1000) if F(p['a'] * p['n'] + v, p['n'] + 1) == p['t'])
    if k == 'side':
        m = spread([p['a'], p['b']], p['w']); h = F(p['a'] + p['b'], 2); s = str(int(h)) if h.denominator == 1 else str(float(h))
        return ('Less than ' if m < h else 'More than ' if m > h else 'Exactly ') + s + '%'
    if k == 'scale':
        w = p['w']; t = p['t']; v = [x + p['k'] for x in w] if t == 'plus' else [f(x) * {'double': 2, 'triple': 3, 'half': F(1, 2)}[t] for x in w]
        a, b = spread(p['x'], w), spread(p['x'], v); return 'It goes up' if b > a else 'It goes down' if b < a else 'It stays the same'
    if k == 'who':  # look for real numbers of animals or people that give the average of all
        n, m = next((x, y) for s in range(2, 200) for x in range(1, s) for y in [s - x] if spread([p['a'], p['b']], [x, y]) == f(p['m'])); return 'Equal numbers' if n == m else 'More ' + p['g'][0 if n > m else 1]
    if k == 'tot': return sum(p['d'])
    if k == 'part': return p['d'][p['j']]
    if k == 'cmp': return p['a'][p['j']] - p['b'][p['j']]
    if k == 'pshare': return float(F(100 * p['d'][p['j']], sum(p['d'])))
    if k == 'deg': return float(F(p['s'] * 360, 100))
    if k == 'of': return float(F(p['s'] * p['T'], 100))
    if k == 'diff': return float(abs(F(p['T'][0] * p['s'][0] - p['T'][1] * p['s'][1], 100)))
    if k == 'which':
        x = F(p['a'] * p['T'] - p['b'] * p['U'], 100); return f"{p['g'][0 if x > 0 else 1]}, by {abs(x)}"
    if k == 'must':
        ok = [o for s, o in zip(p['st'], p['o']) if forced(s, p['a'], p['b'])]; assert len(ok) == 1, ok; return ok[0]
