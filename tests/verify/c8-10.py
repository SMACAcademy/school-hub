"""Independent answers for the practice questions of c8-10."""
from fractions import Fraction as F
def f(x): return F(str(x))
def solve(k, p):
    if k == 'mr': return float(f(p['c']) * p['rf'] / 100 / 1000)
    if k == 'rm': return float(f(p['km']) * 1000 * 100 / p['rf'])
    if k == 'plan': return float(f(p['m']) * 100 / p['s'])
    if k == 'rf': return float(f(p['km']) * 1000 * 100 / f(p['c']))
    if k == 'map2': return float(f(p['c']) * p['a'] / p['b'])
    if k == 'many': return float(f(p['v']) * p['t'][p['j']] / p['t'][p['i']])
    if k == 'mtot': return float(sum(f(p['v']) * x / p['t'][p['i']] for x in p['t']))
    if k in ('coin', 'whole', 'gap', 'per'):
        t = p['t']; s = [F(x * p.get('x', p.get('P')), sum(t)) for x in t]; assert all(v.denominator == 1 for v in s)
        if k == 'coin': return float(sum(n * v for n, v in zip(s, (10, 5, 2, 1))))
        if k == 'whole': return float(s[p['j']])
        if k == 'gap': return float(max(s) - min(s))
        a, b, c = sorted(s); assert a + b > c; return float(c)
    if k == 'side':
        a, b, c = p['t']; return 'Yes' if a + b > c and b + c > a and a + c > b else 'No'
    if k == 'ang':
        t = p['t']; assert p['S'] == (len(t) - 2) * 180
        return float(F(p['S'] * (max(t) if p['w'] == 'largest' else min(t)), sum(t)))
    if k == 'pc': return p['c'] / 100 * 360
    if k == 'pa': return p['v'] / p['n'] * 360
    if k == 'pl': return p['c'][p['j']] / sum(p['c']) * 360
    if k == 'pb': return p['v'] / p['d'] * 360
    if k == 'pm': return float((360 - sum(f(x) for x in p['g'])) * p['n'] / 360)
    if k in ('inv', 'winv'): return float(F(p['a'] * p['b'], p['c']))
    if k == 'dir': return float(F(p['b'], p['a']) * p['c'])
    if k == 'more': return float(F(p['a'] * p['b'], p['a'] + p['m']))
    if k == 'less': return float(F(p['a'] * p['b'], p['a'] - p['m']))
    if k == 'kind':
        z = [(f(x), f(y)) for x, y in zip(p['xs'], p['ys'])]
        if len({x * y for x, y in z}) == 1: return 'Inverse proportion'
        return 'Direct proportion' if len({y / x for x, y in z}) == 1 else 'Neither'
    if k == 'one': return p['h'] / p['a']
    if k == 'rate': return 1 / p['a'] + 1 / p['b']
    if k == 'both': return 60 / (1 / p['a'] + 1 / p['b'])
    if k == 'other': return next(b for b in range(1, 2000) if F(1, b) + F(1, p['a']) == F(1, p['T']))
