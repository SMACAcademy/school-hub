"""Independent answers for the practice questions of c9-06. Areas and lengths come from coordinates, exact fractions or adding up small pieces, not from the page's formulas."""
from fractions import Fraction as F
from math import pi, sqrt, isclose, cos, sin, radians, dist
P = F(22, 7)
def sh(p): return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
def tri(a, b, c):  # corner by coordinates, then shoelace
    x = (a * a + c * c - b * b) / (2 * a); return sh([(0, 0), (a, 0), (x, sqrt(max(0, c * c - x * x)))])
def cyc(q):  # put the four corners on a circle: find the diagonal for which opposite angles add up to 180°
    a, b, c, d = q; e2 = ((a * c + b * d) * (a * d + b * c)) / (a * b + c * d); e = sqrt(e2); return tri(e, a, b) + tri(e, c, d)
def rnd(x): assert abs(x - round(x)) < 1e-6, x; return round(x)
def solve(k, p):
    g = p.get
    if k == 'C': return P * 2 * p['r']
    if k == 'rC': return next(F(n, 2) * p['w'] for n in range(1, 1000) if P * n == p['C'])
    if k == 'dist': return P * p['d'] * p['n'] / 100
    if k == 'turns': return F(p['m']).limit_denominator(1000) * 100 / (P * p['d'])
    if k == 'arc': return 2 * P * p['r'] * F(p['a'], 360)
    if k == 'slice': return 2 * P * p['r'] * F(p['a'], 360) + 2 * p['r']
    if k == 'ang': return next(a for a in range(1, 361) if 2 * P * p['r'] * F(a, 360) == F(p['L']))
    if k == 'rad': return next(r for r in range(1, 200) if 2 * P * r * F(p['a'], 360) == F(p['L']))
    if k == 'gap': return next(x for x in range(1, 200) if 2 * P * (1000 + x) - 2 * P * 1000 == p['e'])
    if k == 'stag': return (2 * pi * (36.5 + p['w'] * p['n']) - 2 * pi * 36.5) * p['laps']
    if k == 'part': return 2 * P * p['r'] / p['n'] + 2 * p['r']
    if k == 'stad': return P * p['d'] + 2 * p['L']
    if k == 'clover': return sum(P * p['d'] / 2 for _ in range(4))
    if k == 'arch': return P * p['D'] / 2 + P * p['d'] / 2 + (p['D'] - p['d'])
    if k == 'petal': return 4 * P * F(p['s'], 2) if p['n'] == 4 else 6 * 2 * P * p['s'] * F(120, 360)
    if k == 'tri': return sh([(0, 0), (p['b'], 0), (3, p['h'])])
    if k == 'par': return sh([(0, 0), (p['b'], 0), (p['b'] + 2, p['h']), (2, p['h'])])
    if k == 'trap': return sh([(0, 0), (p['b'], 0), (p['a'] + 1, p['h']), (1, p['h'])])
    if k == 'rho': return next(d for d in range(1, 100) if sh([(0, 0), (d / 2, 1), (0, p['q'] * d), (-d / 2, 1)]) == p['A'])
    if k in ('iso', 'isob'): x = (p['b'] - p['a']) / 2; h = sqrt(p['c'] ** 2 - x * x); return rnd(2 * sh([(0, 0), (p['b'], 0), (x + p['a'], h), (x, h)])) / 2
    if k == 'med':
        A, B, C = (1, 7), (0, 0), (10, 0); m = lambda u, v: ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); D = m(B, C); E = m(A, D)
        T = {'ABE': [A, B, E], 'BDE': [B, D, E], 'BDE2': [B, D, m(A, B)], 'ABF': [A, B, m(B, E)], 'EBC': [E, B, C]}[p['t']]; return p['A'] * sh(T) / sh([A, B, C])
    if k == 'heron': return rnd(tri(p['a'], p['b'], p['c']))
    if k == 'alt': return round(2 * tri(p['a'], p['b'], p['c']) / p['a'], 9)
    if k == 'ratio': u = p['P'] / (p['x'] + p['y'] + p['z']); return rnd(tri(p['x'] * u, p['y'] * u, p['z'] * u))
    if k == 'brah': return rnd(cyc(p['q']))
    if k == 'A': return P * p['r'] ** 2
    if k == 'AC': r = F(p['C']) / (2 * P); return P * r * r
    if k == 'rA': r = next(r for r in range(1, 500) if P * r * r == p['A']); return 2 * P * r
    if k == 'ring': return pi * p['b'] ** 2 - pi * p['a'] ** 2
    if k == 'chord': r = 5.0; R2 = r * r + (p['t'] / 2) ** 2; return pi * R2 - pi * r * r
    if k == 'sec': return round(float(P * p['r'] ** 2 * F(p['a'], 360)), 2)
    if k == 'clock': return pi * p['r'] ** 2 * p['m'] / 60
    if k == 'major': return pi * p['r'] ** 2 * (360 - p['a']) / 360
    if k in ('seg60', 'seg90'):
        a = int(k[3:]); r = p['r']; pts = [(r * cos(radians(a * i / 4000)), r * sin(radians(a * i / 4000))) for i in range(4001)]; seg = sh(pts)
        x, y = (r * r // 6, r * r // 4) if a == 60 else (r * r // 4, r * r // 2); w = sqrt(3) if a == 60 else 1; assert isclose(seg, x * pi - y * w, rel_tol=1e-5), (seg, x, y)
        for u, v in ((x, 2 * y), (2 * x, y), (x, -y), (x, 0)): assert not isclose(seg, u * pi - v * w, rel_tol=1e-3)
        return f'{x}π−{y}' + ('√3' if a == 60 else '')
