"""Independent answers for the practice questions of c9-01. Points are handled as fractions or by search, not with the page's formulas."""
from fractions import Fraction as F
from math import hypot, isqrt, dist
f = lambda v: '(' + ', '.join(str(c).replace('-', '−') for c in v) + ')'
def place(x, y):
    if x == 0: return 'On the y-axis'
    if y == 0: return 'On the x-axis'
    return 'In Quadrant ' + {(True, True): 'I', (False, True): 'II', (False, False): 'III', (True, False): 'IV'}[(x > 0, y > 0)]
def root(n):
    r = isqrt(n); return r if r * r == n else n ** .5
def solve(k, p):
    if k == 'read': return [p['x'], p['y']]
    if k == 'corner':
        a, b, c = p['g']  # the right angle is at the corner whose two sides are at right angles; the 4th = sum of the other two minus it
        for q, r, s in ((a, b, c), (b, a, c), (c, a, b)):
            if (r[0] - q[0]) * (s[0] - q[0]) + (r[1] - q[1]) * (s[1] - q[1]) == 0: return [r[0] + s[0] - q[0], r[1] + s[1] - q[1]]
    if k == 'quad': return place(p['x'], p['y'])
    if k == 'quadsym':
        a, b = {1: (2, 7), 2: (-2, 7), 3: (-2, -7), 4: (2, -7)}[p['q']]
        return place(*[(-a, b), (a, -b), (-a, -b), (b, a)][p['m']])
    if k in ('street', 'dist'): return root((p['a'][0] - p['b'][0]) ** 2 + (p['a'][1] - p['b'][1]) ** 2)
    if k == 'streetback':
        return next(v for v in range(-60, 61) if abs(v - p['a']) == p['n'] and (v > p['a']) == bool(p['up']))
    if k in ('mirror', 'gap'):
        x, y = p['x'], p['y']; n = (0, 1) if p['ax'] == 'x' else (1, 0); t = 2 * (x * n[0] + y * n[1]); I = [x - t * n[0], y - t * n[1]]
        return I if k == 'mirror' else round(hypot(x - I[0], y - I[1]))
    if k == 'which':
        a, b, c, d = *p['a'], *p['b']; hits = [t for t, ok in (('A mirror image in the x-axis', a == c and b == -d), ('A mirror image in the y-axis', a == -c and b == d), ('Mirrored in both axes, one after the other', a == -c and b == -d), ('The point with its two numbers swapped', a == d and b == c)) if ok]
        assert len(hits) == 1; return hits[0]
    if k == 'mid':
        m = [F(p['a'][i] + p['b'][i], 2) for i in (0, 1)]; assert all(m[i] - p['a'][i] == p['b'][i] - m[i] for i in (0, 1)); return m
    if k == 'end':
        a, m = p['a'], p['m']; return [next(v for v in range(-80, 81) if F(v + a[i], 2) == F(m[i])) for i in (0, 1)]
    if k == 'cut':
        t = F(p['i'], p['n']); return [(1 - t) * p['a'][i] + t * p['b'][i] for i in (0, 1)]
    if k == 'online':
        a, b = p['a'], p['b']; ok = [q for q in p['o'] if (b[0] - a[0]) * (q[1] - a[1]) == (b[1] - a[1]) * (q[0] - a[0])]; assert len(ok) == 1; return f(ok[0])
    if k == 'findy':
        a, b = p['a'], p['b']; return a[1] + F(b[1] - a[1], b[0] - a[0]) * (p['x'] - a[0])
    if k == 'circ':
        d = dist(p['c'], p['P']); return 'On the circle' if abs(d - p['R']) < 1e-9 else 'Inside' if d < p['R'] else 'Outside'
    if k == 'twoc':
        d = dist(p['a'], p['b']); r, R = sorted((p['R1'], p['R2']))
        return 'They touch at one point' if abs(d - r - R) < 1e-9 else 'They are apart' if d > r + R else 'One is inside the other' if d < R - r - 1e-9 else 'They cross at two points' if d > R - r + 1e-9 else None
