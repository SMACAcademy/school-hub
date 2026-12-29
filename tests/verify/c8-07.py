"""Independent answers for the practice questions of c8-07."""
from fractions import Fraction as F
from math import gcd, floor
def low(a, b): f = F(a) / F(b); return [f.numerator, f.denominator]
def solve(k, p):
    g = p.get
    if k == 'simp': return low(p['a'], p['b'])
    if k == 'which':
        r = F(p['a'], p['b']); v = [F(*map(int, o.split(' : '))) for o in p['opts']]
        assert [x == r for x in v] == [True] + [False] * (len(v) - 1); return p['opts'][0]
    if k == 'miss': return float(F(p['b'] * p['c'], p['a'])) if p['c'] else float(F(p['a'] * p['d'], p['b']))
    if k == 'strong':
        x, y = F(p['a'], p['a'] + p['b']), F(p['c'], p['c'] + p['d']); return 'Mix A' if x > y else 'Mix B' if y > x else 'Both are the same'
    if k == 'rule3': return float(F(p['b'], p['a']) * p['c'])
    if k == 'ager': return low(p['a'] + p['y'], p['b'] + p['y'])
    if k == 'agey': return next(p['a'] + t for t in range(0, 200) if F(p['a'] + t, p['b'] + t) == F(p['m'], p['n']))
    if k == 'share':
        a = F(p['x'] * p['m'], p['m'] + p['n']); return float(p['x'] - a if p['w'] else a)
    if k == 'diff': return next(t for t in range(1, 9999) if abs(F(t * p['m'], p['m'] + p['n']) - F(t * p['n'], p['m'] + p['n'])) == p['d'])
    if k == 'part': return p['a'] + float(F(p['a'] * p['n'], p['m']))
    if k == 'mixr':
        x = F(p['T'] * p['m'], p['m'] + p['n']); return low(x, p['T'] - x + p['a'])
    if k == 'mixa':
        x = F(p['T'] * p['m'], p['m'] + p['n']); y = p['T'] - x
        return next(a for a in range(1, 200) if (F(x + a, y) if p['first'] else F(x, y + a)) == F(p['p'], p['q']))
    if k == 'c2f': return p['c'] * 1.8 + 32
    if k == 'f2c': return (p['f'] - 32) / 1.8
    if k == 'mul': return p['n'] * p['f']
    if k == 'field': return floor(p['w'] * p['h'] / 43560 * p['t'] * 10 + .5) / 10
