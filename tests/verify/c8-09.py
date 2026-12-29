"""Independent answers for the practice questions of c8-09."""
from fractions import Fraction as F
from math import gcd, isqrt
def root(n):
    """exact square root of a rational number"""
    n = F(n); a, b = isqrt(n.numerator), isqrt(n.denominator); assert a * a == n.numerator and b * b == n.denominator, n; return F(a, b)
def sq(x): return F(str(x)) ** 2
def hero16(a, b, c): return (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)
def out(x): return float(x)
def solve(k, p):
    if k == 'dbl': return p['A'] + p['A']
    if k == 'hlf': return p['A'] / 2
    if k in ('isoc', 'hyp2'): a = p['a']; b = p.get('b', a); return (a + b) ** 2 - 4 * F(a * b, 2)      # frame minus four triangles
    if k == 'isoa': return next(a for a in range(1, 99) if a * a + a * a == p['n'])
    if k == 'hyp': return out(root(sq(p['a']) + sq(p['b'])))
    if k == 'leg': return out(root(sq(p['c']) - sq(p['a'])))
    if k == 'leg2': return (p['c'] - p['a']) * (p['c'] + p['a'])
    if k == 'flr': return max(x for x in range(20) if x * x < p['n'])
    if k == 'ten': return max(x for x in range(400) if x * x < 100 * p['n']) / 10
    if k == 'trip':
        t = [a * a + b * b == c * c for a, b, c in p['o']]; g = [gcd(gcd(a, b), c) for a, b, c in p['o']]
        assert (t == [True, False, False, False]) if p['w'] == 't' else (all(t) and g[0] == 1 and min(g[1:]) > 1); return True
    if k == 'odd': return list(range(1, 400, 2))[p['n'] - 1]
    if k == 'sumodd': return sum(range(1, 2 * p['n'], 2))
    if k == 'gen': b = next(b for b in range(1, 9999) if p['m'] ** 2 + b * b == (b + 1) ** 2); return b + 1 if p['w'] == 'c' else b
    if k == 'scale': a, b, c = p['g']; return out(root(c * c - a * a - b * b)) if c else out(root(a * a + b * b))
    if k == 'lotus': return next(x for x in range(1, 200) if x * x + p['d'] ** 2 == (x + p['h']) ** 2)
    if k == 'poles': return out(root((p['t'] - p['s']) ** 2 + p['D'] ** 2))
    if k == 'bamboo': return next(x for x in range(1, p['N']) if x * x + p['D'] ** 2 == (p['N'] - x) ** 2)
    if k == 'rhom': return out(root(F(p['a'], 2) ** 2 + F(p['b'], 2) ** 2))
    if k in ('isoh', 'isoar'): ar = root(F(hero16(p['c'], p['c'], p['b']), 16)); return out(ar if k == 'isoar' else 2 * ar / p['b'])   # Heron
    if k == 'grid':
        m, n = p['m'], p['n']; q = [(0, 0), (m, n), (m - n, m + n), (-n, m)]; return abs(sum(q[i][0] * q[(i + 1) % 4][1] - q[(i + 1) % 4][0] * q[i][1] for i in range(4))) / 2   # shoelace
    if k == 'nogrid':
        ok = {a * a + b * b for a in range(9) for b in range(9)}; assert [x in ok for x in p['o']] == [False, True, True, True]; return True
