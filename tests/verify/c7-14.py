"""Independent answers for the practice questions of c7-14. solve(kind, params) must not look at the JavaScript answer."""
import re
from functools import lru_cache
from math import cos, sin, radians, sqrt, dist, isclose, degrees, atan2
def nums(s): return [float(x.replace(',', '')) for x in re.findall(r'\d[\d,]*(?:\.\d+)?', s)]
def one(good):  # exactly one option is right, and it is the first
    assert good == [True] + [False] * (len(good) - 1), good; return True
def circles(a, b, L):  # number of common points of two circles, from the triangle with sides a, b, L
    x = (a * a - b * b + L * L) / (2 * L); h2 = a * a - x * x; return 0 if h2 < -1e-9 else 1 if abs(h2) < 1e-9 else 2
def angle(p, v, q): d = degrees(atan2(p[1] - v[1], p[0] - v[0]) - atan2(q[1] - v[1], q[0] - v[0])) % 360; return min(d, 360 - d)
def tilings(m, n, out=()):  # counts all tilings with 2 × 1 tiles by trying every possibility
    cells = frozenset((i, j) for i in range(m) for j in range(n) if [i, j] not in [list(o) for o in out])
    @lru_cache(None)
    def f(s):
        if not s: return 1
        c = min(s); return sum(f(s - {c, d}) for d in ((c[0] + 1, c[1]), (c[0], c[1] + 1)) if d in s)
    return f(cells)
def ring(r, n, a=0): return [(r * cos(radians(a + 360 * i / n)), r * sin(radians(a + 360 * i / n))) for i in range(n)]
def area(p): return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
# the tangram cut from a square of side 4
TAN = dict(A=[(0, 0), (0, 4), (2, 2)], B=[(0, 0), (4, 0), (2, 2)], C=[(2, 2), (3, 3), (1, 3)], D=[(3, 1), (4, 2), (3, 3), (2, 2)], E=[(4, 0), (4, 2), (3, 1)], F=[(2, 4), (4, 2), (4, 4)], G=[(0, 4), (1, 3), (3, 3), (2, 4)])
assert isclose(sum(map(area, TAN.values())), 16)
def star(b):  # corners of the six-pointed star made of two triangles of side b, and of its inner hexagon
    R = b / sqrt(3); P = ring(R, 6, 90); assert isclose(dist(P[0], P[2]), b); I = ring(R / sqrt(3), 6, 120); return P, I
def solve(k, p):
    if k == 'open':
        ok = [circles(v, v, p['L']) == 2 for o in p['o'] for v in nums(o)]; return one([not x for x in ok] if p['neg'] else ok)
    if k == 'on': return one([nums(o)[0] == nums(o)[1] for o in p['o']])
    if k == 'cross': return circles(p['a'], p['b'], p['L'])
    if k == 'half': return p['L'] / 2
    if k == 'same': return p['a']
    if k == 'peri': h, a = p['h'], p['a']; A = (0, sqrt(a * a - h * h)); return round(dist(A, (-h, 0)) + dist(A, (h, 0)) + 2 * h, 9)
    if k == 'ang': A = (0, sin(radians(p['g'])) / cos(radians(p['g']))); return round(angle((-1, 0), A, (1, 0) if p['w'] else (0, 0)), 7)
    if k == 'halve':
        a = p['a']
        for _ in range(p['n']): a /= 2
        return a
    if k == 'whole':
        x = p['x']
        for _ in range(p['n']): x += x
        return x
    if k == 'three': a = p['a']; c = a / 2; d = c / 2; return a - d
    if k == 'eqn': return next(x for x in range(1, 200) if 2 * (p['m'] * x + p['c']) == p['a'])
    if k == 'sum': return p['a'] + p['s'] * p['b'] / 2 ** p['n']
    if k == 'can': return one([any((v * 2 ** i) % 15 == 0 for i in range(12)) for o in p['o'] for v in nums(o)])
    if k == 'corr': return {2: p['a'], 3: 180 - p['a'], 4: p['a']}[p['w']]
    if k == 'solve': return next(x for x in range(1, 200) if p['m'] * x + p['c'] == (180 - p['a'] if p['nx'] else p['a']))
    if k == 'gap': return 360 - sum(p['A'])
    if k == 'rest': return (360 - p['g']) / p['n']
    if k == 'equal': return 360 / p['n']
    if k == 'mix': return next(t for t in range(1, 7) if p['s'] * 90 + p['h'] * 120 + t * 60 == 360)
    if k == 'many': return max(n for n in range(1, 40) if n * p['g'] <= 360)
    if k == 'left': return min(360 - n * p['g'] for n in range(1, 40) if n * p['g'] <= 360)
    if k == 'per': P = ring(p['s'], 6); return round(sum(dist(P[i], P[i - 1]) for i in range(6)), 7)
    if k == 'side': return p['P'] / 6
    if k == 'wide': P = ring(1, 6); return round(p['s'] / dist(P[0], P[1]), 7)
    if k == 'dia': P = ring(p['s'], 6); return round(dist(P[0], P[3]), 7)
    if k == 'dper': P = ring(p['d'] / 2, 6); return round(sum(dist(P[i], P[i - 1]) for i in range(6)), 7)
    if k == 'lines': P = ring(p['s'], 6); return round(sum(dist(P[i], P[i - 1]) for i in range(6)) + sum(dist(P[i], P[i + 3]) for i in range(3)), 7)
    if k == 'star': P, I = star(p['b']); return round(sum(dist(P[i], I[i]) + dist(I[i], P[(i + 1) % 6]) for i in range(6)), 7)
    if k == 'inhex': P, I = star(p['b']); return round(sum(dist(I[i], I[i - 1]) for i in range(6)), 7)
    if k == 'small': return round(area(ring(p['s'], 6)) / (sqrt(3) / 4), 6)
    if k == 'from': return area(TAN[p['x']]) / area(TAN['C']) * p['a']
    if k == 'part': return area(TAN[p['x']]) / 16 * p['T']
    if k == 'frac': return sum(area(TAN[x]) for x in p['s']) / 16
    if k == 'count': assert p['m'] * p['n'] % 2 == 0; return p['m'] * p['n'] / 2
    if k == 'floor': t = p['m'] * p['n']; return f'Yes, with {t // 2} tiles' if t % 2 == 0 else 'No, the number of squares is odd'
    if k == 'cover':
        s = p['m'] * p['n'] - len(p['out']); return f'Yes, with {s // 2} tiles' if tilings(p['m'], p['n'], p['out']) else 'No, the number of squares is odd' if s % 2 else 'No, the colours are not equal in number'
    raise KeyError(k)
