"""Independent answers for the practice questions of c7-05, worked out with directions of rays (vectors), not with the angle rules."""
from fractions import Fraction as F
def rays(L, T):  # the two rays of angle 1..4 at a crossing: 1 up-left, 2 up-right, 3 down-right, 4 down-left
    return {1: (T, L + 180), 2: (L, T), 3: (T + 180, L + 360), 4: (L + 180, T + 180)}
def size(L, T, k): a, b = rays(L, T)[(k - 1) % 4 + 1]; return b - a
def direction(a, i):  # transversal direction (lines flat) that makes angle i equal to a
    return next(T for T in range(1, 180) if size(0, T, i) == a)
def centre(L, T, k): a, b = rays(L, T)[(k - 1) % 4 + 1]; return (a + b) / 2 % 360
def name(i, j):
    same = (i < 5) == (j < 5); T = 70; ci, cj = centre(0, T, i), centre(0, T, j)
    if same: return 'v' if abs(ci - cj) == 180 else 'l'
    if ci == cj: return 'c'
    if i > j: i, j, ci, cj = j, i, cj, ci
    inside = 180 < ci < 360 and 0 < cj < 180
    if not inside: return None
    right = lambda c: (c - T) % 360 > 180
    return 'i' if right(ci) == right(cj) else 'a'
NAME = {'v': 'vertically opposite angles', 'l': 'a linear pair', 'c': 'corresponding angles', 'a': 'alternate angles', 'i': 'interior angles on the same side'}
def move(v): return f"{v[0]} across, {abs(v[1])} {'up' if v[1] > 0 else 'down'}"
def solve(k, p):
    if k in ('cross', 'find'): return size(0, direction(p['a'], p['i']), p['j'])
    if k == 'ratio': s = next(F(x, 10) for x in range(1, 1800) if F(x, 10) * p['m'] + F(x, 10) == 180); return float(180 - s if p['big'] else s)
    if k == 'diff': s = next(x for x in range(1, 180) if x + x + p['d'] == 180); return s + p['d'] if p['big'] else s
    if k == 'three':
        d = [0, p['a'], p['a'] + p['b'], 180, 180 + p['a'], 180 + p['a'] + p['b'], 360]; i = {0: 2, 1: 3, 2: 5}[p['w']]; return d[i + 1] - d[i]
    if k == 'linx': return next(x for x in range(1, 180) if p['p'] * x + p['q'] * x + p['c'] == 180)
    if k in ('pardot', 'perpdot'):
        v = p['v']; good = [w for w in p['o'] if (v[0] * w[1] == v[1] * w[0] if k == 'pardot' else v[0] * w[0] + v[1] * w[1] == 0)]; assert len(good) == 1; return move(good[0])
    if k == 'perpn': return next(y for y in range(1, 999) if p['a'] * p['n'] * p['b'] - p['b'] * y == 0)
    if k == 'parn': return next(y for y in range(1, 999) if p['a'] * y == p['b'] * p['n'] * p['a'])
    if k == 'name': n = name(p['i'], p['j']); assert p['o'].count(n) == 1; return NAME[n]
    if k == 'which': g = [j for j in p['o'] if name(p['i'], j) == p['kk']]; assert len(g) == 1; return f'∠{g[0]}'
    if k == 'corrx': return next(x for x in range(1, 180) if p['m'] * x + p['c'] == p['a'])
    if k == 'altx': return next(x for x in range(1, 180) if p['m'] * x + p['c'] == p['n'] * x + p['d'])
    if k == 'pgram':
        import math; a = math.radians(p['a']); D = (0, 0); C = (5, 0); A = (3 * math.cos(a), 3 * math.sin(a)); B = (A[0] + 5, A[1]); P = {'A': (D, A, B), 'B': (A, B, C), 'C': (B, C, D)}[p['w']]; return round(corner(*P), 6)
    if k == 'diag':
        import math; d = math.radians(p['d']); A = (4 * math.cos(d), 4 * math.sin(d)); t = 180 + p['d'] + p['u']; return round(360 - t, 6)
    if k in ('par', 'turn'):  # line l flat; find the tilt of m from the second angle
        T = direction(p['a'], p['i']); M = next(m for m in range(-60, 61) if 0 < T - m < 180 and size(m, T, p['j']) == p['b']); return abs(M) if k == 'turn' else 'Yes, they are parallel' if M == 0 else 'No, they are not parallel'
    if k == 'bend': return round(bend(p['a'], p['b']), 6)
    if k == 'bend2': return next(b for b in range(1, 90) if abs(bend(p['a'], b) - p['x']) < 1e-6)
    if k == 'gap':
        import math; P = (0, 1); Q = [(-1 / math.tan(math.radians(z)), 0) for z in (p['a'], p['b'])]; return round(corner(Q[0], P, Q[1]), 6)
    if k == 'zigzag':
        import math; u = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t))); M = (0, 0); d1 = 90 - p['a']; N = u(d1); back = d1 + 180; d2 = back + p['n']; O = (N[0] + u(d2)[0], N[1] + u(d2)[1])
        d3 = 90 - p['q']; P = (O[0] + u(d3)[0], O[1] + u(d3)[1]); assert abs(corner((0, 1), M, N) - p['a']) < 1e-6 and abs(corner(M, N, O) - p['n']) < 1e-6 and abs(corner(O, P, (P[0], P[1] - 1)) - p['q']) < 1e-6; return round(corner(N, O, P), 6)
def corner(a, b, c):
    import math; u = (a[0] - b[0], a[1] - b[1]); v = (c[0] - b[0], c[1] - b[1]); return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))
def bend(a, b):
    import math; x = 1 / (math.tan(math.radians(a)) + math.tan(math.radians(b))); return corner((0, 1), (x, 1 - x * math.tan(math.radians(a))), (0, 0))
