"""Independent answers for the practice questions of c9-05, mostly by building the picture with coordinates and measuring."""
from math import sqrt, isqrt, cos, sin, radians, degrees, atan2, hypot, acos, asin
P = lambda a, r=1.0: (r * cos(radians(a)), r * sin(radians(a)))
def ang(p, v, q):
    a = (p[0] - v[0], p[1] - v[1]); b = (q[0] - v[0], q[1] - v[1]); return degrees(abs(atan2(a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1])))
def dist(p, q): return hypot(p[0] - q[0], p[1] - q[1])
def rnd(x): assert abs(x * 2 - round(x * 2)) < 1e-6, x; return round(x * 2) / 2
def whole(sq): r = isqrt(sq); assert r * r == sq; return r
O = (0.0, 0.0)
TRUE = {'t1', 't2', 't3', 't4', 't5', 't6', 't7', 't8'}
REASON = {'OA = OB': 'rad', '∠OAB = ∠OBA': 'iso', 'AM = BM': 'perp', '∠ACB = 90°': 'semi', '∠ACB = ∠ADB': 'seg', '∠A + ∠C = 180°': 'cyc', '∠AOB = 2 × ∠ACB': 'dbl', '∠AOB = ∠COD': 'eq', '∠ACE = ∠CDA + ∠CAD': 'extr'}
CENTRE = {1: 'Inside the triangle', -1: 'Outside the triangle', 0: 'At the midpoint of the longest side'}
def solve(k, p):
    if k == 'base': return rnd(ang(O, P(0), P(p['t'])))
    if k == 'central': return next(t for t in range(1, 180) if abs(ang(O, P(0), P(t)) - p['b']) < 1e-9)
    if k == 'row': return rnd(ang(O, P(0), P(p['t'] * p['n'])))
    if k == 'chord': x = sqrt(p['R'] ** 2 - p['d'] ** 2); return rnd(dist((-x, p['d']), (x, p['d'])))
    if k == 'dist': return whole(p['R'] ** 2 - (p['ch'] // 2) ** 2)
    if k == 'rad': return whole(p['d'] ** 2 + (p['ch'] // 2) ** 2)
    if k == 'surd': return sqrt(4 * p['R'] ** 2 - 4 * p['d'] ** 2)
    if k == 'gap':
        a, b = (whole(p['R'] ** 2 - (p[c] // 2) ** 2) for c in 'xy'); return a + b if p['op'] else abs(a - b)
    if k == 'findR':  # search the distance of the longer chord
        for d in range(0, 200):
            e = p['g'] - d if p['op'] else p['g'] + d
            if e >= 0 and d * d + (p['x'] // 2) ** 2 == e * e + (p['y'] // 2) ** 2: return whole(d * d + (p['x'] // 2) ** 2)
    if k == 'half': return rnd(ang(P(0), P(p['t'] + (360 - p['t']) * .37), P(p['t'])))
    if k == 'dbl': return next(t for t in range(2, 180) if abs(ang(P(0), P(t + (360 - t) * .4), P(t)) - p['c']) < 1e-9)
    if k == 'oab': t = next(t for t in range(1, 180) if abs(ang(O, P(0), P(t)) - p['b']) < 1e-9); return rnd(ang(P(0), P(t + (360 - t) * .6), P(t)))
    if k == 'minor': return rnd(ang(P(0), P(p['t'] * .3), P(p['t'])))
    if k == 'alg': return next(x for x in range(1, 100) if p['m'] * x + p['n'] == 2 * (p['a'] * x + p['k']))
    if k == 'acute': return rnd(ang(P(180), P(0), P(2 * p['a'])) if abs(ang(P(0), P(180), P(2 * p['a'])) - p['a']) < 1e-9 else -1)
    if k == 'diam': return whole(p['a'] ** 2 + p['b'] ** 2) / 2
    if k == 'leg': return whole(round((2 * p['R']) ** 2) - p['a'] ** 2)
    if k == 'aoc': C = P(180 - p['t']); return rnd(ang(O, P(180 if p['w'] == 'A' else 0), C))
    if k == 'same': B, C = P(0), P(2 * p['u']); w = 360 - 2 * p['u']; a, d = (P(2 * p['u'] + w * f) for f in (.3, .8)); assert abs(ang(B, a, C) - p['u']) < 1e-9; return rnd(ang(B, d, C))
    if k == 'tri': B, C, D_ = P(0), P(2 * p['u']), P(2 * p['u'] + 2 * p['w']); assert abs(ang(D_, B, C) - p['w']) < 1e-9; return rnd(ang(B, C, D_))
    if k == 'cross':
        u, v = p['u'], p['v']; w = 360 - 2 * u - 2 * v; B, C = P(0), P(2 * u); D_ = P(2 * u + w * .5); A = P(2 * u + w * .5 + 2 * v)
        assert abs(ang(B, A, C) - u) < 1e-9 and abs(ang(A, C, D_) - v) < 1e-9
        r = (C[0] - A[0], C[1] - A[1]); s = (D_[0] - B[0], D_[1] - B[1]); t = ((B[0] - A[0]) * s[1] - (B[1] - A[1]) * s[0]) / (r[0] * s[1] - r[1] * s[0]); return rnd(ang(B, (A[0] + t * r[0], A[1] + t * r[1]), C))
    if k == 'opp': return 180 - p['v']
    if k == 'algq':
        x = next(x for x in range(1, 100) if p['a'] * x + p['b'] + p['c'] * x + p['d'] == 180); assert p['a'] * x + p['b'] > 0 and p['c'] * x + p['d'] > 0; return x
    if k == 'ext': return p['v'] if p['w'] else 180 - p['v']
    if k == 'ratio': return next(180 - b for b in range(1, 180) for g in range(1, 91) if g * (p['a'] + p['c']) == 180 and b == p['b'] * g)
    if k == 'ang': assert sum(p['s']) == 180; m = max(p['s']); return CENTRE[(m < 90) - (m > 90)]
    if k == 'sides': a, b, c = sorted(p['s']); assert a + b > c; e = a * a + b * b - c * c; return CENTRE[(e > 0) - (e < 0)]
    if k == 'cr': a, b, c = p['a'], p['b'], p['c']; s = (a + b + c) / 2; return a * b * c / (4 * sqrt(s * (s - a) * (s - b) * (s - c)))
    if k == 'true': assert p['t'] in TRUE and not TRUE & set(p['f']) and len(set(p['f'])) == 3; return True
    if k == 'counter': assert p['f'] not in p['o'] and len(set(p['o'])) == 3; return True
    if k == 'reason': assert REASON[p['s']] == p['key'] and p['key'] not in p['o']; return True
