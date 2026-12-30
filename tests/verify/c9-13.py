"""Independent answers for the practice questions of c9-13: Cramer's rule with fractions, or a plain search."""
from fractions import Fraction as F
from math import gcd
def cramer(p, q):
    (a, b, c), (d, e, f) = p, q; D = a * e - b * d; assert D
    x, y = F(c * e - b * f, D), F(a * f - c * d, D); assert a * x + b * y == c and d * x + e * y == f; return [x, y]
def pt(v): return '(' + ', '.join(str(c).replace('-', '−') for c in v) + ')'
def solve(k, p):
    if k == 'std': return p['L'][p['i']] - p['R'][p['i']]
    if k == 'stdfr':
        fr = [F(*x) for x in p['f']]; fr[2] = -fr[2]; m = next(m for m in range(1, 1000) if all((m * x).denominator == 1 for x in fr)); return m * fr[p['i']]
    if k == 'which':
        ok = [v for v in p['o'] if p['a'] * v[0] + p['b'] * v[1] == p['c']]; assert len(ok) == 1; return pt(ok[0])
    if k == 'findy': return next(y for y in range(-99, 100) if p['a'] * p['x'] + p['b'] * y == p['c'])
    if k == 'coef':
        x, y, c = p['x'], p['y'], p['c']; return next(m for m in range(-60, 61) if (m * x + p['b'] * y if p['f'] else p['a'] * x + m * y) == c)
    if k == 'xint': return cramer((p['m'], -1, -p['d']), (0, 1, 0))[0]
    if k == 'int': return cramer((p['a'], p['b'], p['c']), (0, 1, 0) if p['ax'] == 'x' else (1, 0, 0))[0 if p['ax'] == 'x' else 1]
    if k == 'area':
        l = (p['a'], p['b'], p['c']); return abs(cramer(l, (0, 1, 0))[0] * cramer(l, (1, 0, 0))[1]) / 2
    if k == 'slope': (a, b), (c, d) = p['a'], p['b']; return F(b - d, a - c)
    if k == 'slopeeq':  # two points of the line
        y = lambda x: F(p['c'] - p['a'] * x, p['b']); return y(1) - y(0)
    if k == 'findd': return p['y'] - p['m'] * p['x']
    if k == 'readln': return p['b'][1] - p['a'][1] if p['s'] else p['a'][1]
    if k == 'eqln':
        ok = [o for o in p['o'] if all(o[0] * v[0] + o[1] == v[1] for v in (p['a'], p['b']))]; assert ok == [p['o'][0]]; return True
    if k == 'solve': return cramer(p['a'], p['b'])
    if k == 'kind':
        (a, b, c), (d, e, f) = p['a'], p['b']
        if a * e - b * d: return 'It has exactly one solution'
        # parallel or equal: take a point of the first line and test it in the second (standard form: + c = 0)
        s = -1 if p['std'] else 1; x = F(s * c, a); return 'It has infinitely many solutions' if d * x == s * f else 'It has no solution'
    if k == 'kinf': return p['d'] * F(p['c'], p['a'])
    if k == 'knone':
        r = [k for k in range(-60, 61) if p['a'] * k == p['b'] * p['d']]; assert len(r) == 1 and p['d'] * F(p['c'], p['a']) != p['f']; return r[0]
    if k == 'sumdiff':
        a, b = next((a, p['s'] - a) for a in range(p['s'] + 1) if a - (p['s'] - a) == p['d']); return a if p['big'] else b
    if k == 'bills': return cramer(p['a'], p['b'])[0 if p['one'] else 1]
    if k == 'taxi': return cramer((1, p['p'], p['c']), (1, p['q'], p['d']))[0]
    if k == 'digits':
        r = [n for n in range(10, 100) if sum(map(int, str(n))) == p['s'] and int(str(n)[::-1]) - n == p['d']]; assert len(r) == 1; return r[0]
    if k == 'age': return next(c for c in range(1, 60) if p['k'] * c + p['T'] == p['m'] * (c + p['T']))
    if k == 'notes':
        r = [a for a in range(p['n'] + 1) if 50 * a + 100 * (p['n'] - a) == p['v']]; assert len(r) == 1; return r[0] if p['one'] else p['n'] - r[0]
