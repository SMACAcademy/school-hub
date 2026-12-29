"""Independent answers for the practice questions of c8-04. Shapes are built from coordinates and measured. solve(kind, params) never sees the JavaScript answer."""
from math import atan2, cos, degrees, hypot, radians, sin, tan
def ang(v, p, q):
    d = abs(degrees(atan2(p[1] - v[1], p[0] - v[0]) - atan2(q[1] - v[1], q[0] - v[0]))) % 360
    return round(min(d, 360 - d), 6)
def pt(r, a): return (r * cos(radians(a)), r * sin(radians(a)))
def rect(x):  # equal diagonals bisecting at O = (0, 0), angle AOB = x
    A, B = pt(1, 180 + x / 2), pt(1, 180 - x / 2); return A, B, (-A[0], -A[1]), (-B[0], -B[1])
def find(f, lo, hi):  # whole-number search
    r = [n for n in range(lo, hi) if f(n)]; assert len(r) == 1, r; return r[0]
O = (0, 0)
# one ordinary example of every kind of quadrilateral, plus some special ones
QUADS = {
    'parallelogram': [(0, 0), (5, 0), (6.5, 3), (1.5, 3)], 'rectangle': [(0, 0), (5, 0), (5, 3), (0, 3)], 'rhombus': [(-3, 0), (0, -2), (3, 0), (0, 2)], 'square': [(0, 0), (4, 0), (4, 4), (0, 4)],
    'kite': [(-2, 0), (0, -5), (2, 0), (0, 1.5)], 'trapezium': [(0, 0), (6, 0), (4, 3), (1, 3)], 'isotrap': [(0, 0), (6, 0), (4.5, 3), (1.5, 3)], 'isotrap-perp': [(-3, 0), (0, -3), (1, 0), (0, 1)], 'perp-any': [(-2, 0), (0, -4), (3, 0), (0, 1)], 'any': [(0, 0), (6, 0), (5, 4), (1, 2)], 'dart': [(-2, 0), (0, -5), (2, 0), (0, -1)]}
def props(P):
    d = lambda a, b: hypot(a[0] - b[0], a[1] - b[1]); s = [d(P[i], P[(i + 1) % 4]) for i in range(4)]; eq = lambda a, b: abs(a - b) < 1e-9
    A, B, C, D = P; ar = sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4)); g = []
    for i in range(4):
        v, n, m = P[i], P[(i + 1) % 4], P[i - 1]; a = degrees(atan2(m[1] - v[1], m[0] - v[0]) - atan2(n[1] - v[1], n[0] - v[0])) % 360; g.append(a if ar > 0 else 360 - a)
    par = lambda a, b, c, e: abs((b[0] - a[0]) * (e[1] - c[1]) - (b[1] - a[1]) * (e[0] - c[0])) < 1e-9
    half = lambda i: abs(ang(P[i], P[(i + 1) % 4], P[(i + 2) % 4]) - ang(P[i], P[i - 1], P[(i + 2) % 4])) < 1e-6
    return {'sidesEq': all(eq(x, s[0]) for x in s), 'oppEq': eq(s[0], s[2]) and eq(s[1], s[3]), 'oppPar': par(A, B, C, D) and par(B, C, D, A), 'right': all(abs(x - 90) < 1e-6 for x in g), 'oppAng': abs(g[0] - g[2]) < 1e-6 and abs(g[1] - g[3]) < 1e-6, 'nbr': all(abs(g[i] + g[(i + 1) % 4] - 180) < 1e-6 for i in range(4)),
            'dEq': eq(d(A, C), d(B, D)), 'dBis': abs(A[0] + C[0] - B[0] - D[0]) < 1e-9 and abs(A[1] + C[1] - B[1] - D[1]) < 1e-9, 'dPerp': abs((C[0] - A[0]) * (D[0] - B[0]) + (C[1] - A[1]) * (D[1] - B[1])) < 1e-9, 'dAng': all(half(i) for i in range(4)), 'adj': (eq(s[0], s[1]) and eq(s[2], s[3])) or (eq(s[1], s[2]) and eq(s[3], s[0]))}
IS = {'parallelogram': lambda p: p['oppPar'], 'rectangle': lambda p: p['right'], 'rhombus': lambda p: p['sidesEq'], 'square': lambda p: p['right'] and p['sidesEq'], 'kite': lambda p: p['adj']}
TEXT = {'sidesEq': 'All four sides are equal', 'oppEq': 'The opposite sides are equal', 'oppPar': 'The opposite sides are parallel', 'right': 'All four angles are 90°', 'oppAng': 'The opposite angles are equal', 'nbr': 'Every two neighbouring angles add up to 180°', 'dEq': 'The diagonals are equal', 'dBis': 'The diagonals bisect each other', 'dPerp': 'The diagonals cross at 90°', 'dAng': 'The diagonals bisect the angles', 'adj': 'Two pairs of neighbouring sides are equal'}
def solve(k, p):
    if k == 'half': return p['h'] + p['h'] if p['full'] else p['h']
    if k == 'rtri':
        assert abs(hypot(p['a'], p['b']) - p['d']) < 1e-9; h = hypot(p['b'] / 2, p['a'] / 2); return p['b'] + 2 * h if p['tri'] else 4 * h
    if k == 'halfx': return find(lambda x: p['a'] * x + p['b'] == p['c'] * x + p['d'], 0, 200)
    if k == 'r0': return next(ang(A, O, D) for A, B, C, D in [rect(180 - 2 * p['a'])])
    if k == 'r1': A, B, C, D = rect(p['x']); return ang(A, O, B) if p['one'] else ang(A, O, D)
    if k == 'r2': A, B, C, D = rect(180 - 2 * p['a']); assert abs(ang(A, O, B) - p['a']) < 1e-6; return ang(O, A, B) if p['big'] else ang(O, A, D)
    if k == 'four': return find(lambda d: p['a'] + p['b'] + p['c'] + d == 2 * 180, 1, 360)
    if k == 'ratio4': t = [x / sum(p['R']) * 360 for x in p['R']]; assert abs(sum(t) - 360) < 1e-9; return max(t) if p['big'] else min(t)
    if k == 'fourx': return find(lambda x: sum(c * x for c in p['c']) + p['m'] * x + p['e'] == 360, 1, 360)
    if k in ('p0', 'p2'):
        a = p['a'] if k == 'p0' else p['A']; b = 1 if k == 'p0' else sin(radians(180 - a - p['p'])) / sin(radians(p['p'])); D = pt(1, a); P = [(0, 0), (b, 0), (b + D[0], D[1]), D]
        if k == 'p0': i = p['i']; return ang(P[i], P[i - 1], P[(i + 1) % 4])
        assert abs(ang(P[1], P[0], P[3]) - p['p']) < 1e-6; return ang(P[1], P[3], P[2]) if p['c'] else ang(P[3], P[1], P[2])
    if k == 'pr': a = find(lambda a: a * p['n'] == (180 - a) * p['m'], 1, 180); return 180 - a if p['big'] else a
    if k == 'pd': a = find(lambda a: a + a + p['d'] == 180, 1, 180); return 180 - a if p['big'] else a
    if k == 's0': return sum([p['a']] * 4) if p['t'] == 2 else sum([p['a'], p['b']] * 2)
    if k == 's1': return find(lambda b: p['a'] + b + p['a'] + b == p['P'], 1, 500)
    if k == 's2': s = find(lambda s: s + s + s + p['d'] + s + p['d'] == p['P'], 1, 500); return s + p['d'] if p['long'] else s
    if k == 's3': s = find(lambda s: s + s + p['m'] * s + p['m'] * s == p['P'], 1, 500); return s * p['m'] if p['long'] else s
    if k in ('q0', 'q1', 'q2'):
        a = p['a'] if k == 'q0' else 2 * p['h']; D = pt(1, a); A, B, C = (0, 0), (1, 0), (1 + D[0], D[1]); M = (C[0] / 2, C[1] / 2)
        if k == 'q0': return ang(A, D, B) if p['back'] else ang(A, C, B)
        if k == 'q1': assert abs(ang(A, C, B) - p['h']) < 1e-6; return {'B': ang(B, A, C), 'C': ang(C, B, D), 'D': ang(D, C, A)}[p['w']]
        return ang(B, A, C) if p['c'] else ang(B, M, A)
    if k == 'k0': return 180 - p['a']
    if k == 'k1':
        a = radians(p['a']); U, V, X, W = (0, 0), (20, 0), (cos(a), sin(a)), (20 - cos(a), sin(a)); return {'V': ang(V, U, W), 'X': ang(X, U, W), 'W': ang(W, V, X)}[p['w']]
    if k == 'k1k':
        h = 1; B, D = (0, -h / tan(radians(p['b'] / 2))), (0, h / tan(radians(p['d'] / 2))); assert D[1] > B[1]; return ang((-1, 0), B, D)
    if k == 'k2': return find(lambda x: p['a'] * x + p['c'] + p['b'] * x + p['d'] == 180, 1, 180)
    if k == 'k2k': B = (0, -1 / tan(radians(p['b']))); return ang((-1, 0), O, B) if p['w'] else ang(B, (-1, 0), (1, 0))
    if k in ('all', 'notall'):
        me = [props(Q) for Q in QUADS.values() if IS[p['s']](props(Q))]; always = lambda t: all(m[t] for m in me)
        assert len(me) >= 2 and always(p['ok']) == (k == 'all') and all(always(t) == (k != 'all') for t in p['bad']); return TEXT[p['ok']]
    if k == 'must':
        fit = [n for n, Q in QUADS.items() if all(props(Q)[c] for c in p['cl'])]; assert fit; must = [n for n in IS if all(IS[n](props(QUADS[f])) for f in fit)]  # names that fit every example
        assert p['right'] in must and all(IS[p['right']](props(QUADS[f])) for f in fit) and [n for n, Q in QUADS.items() if IS[p['right']](props(Q))] == fit, (fit, must); return 'A ' + p['right']
