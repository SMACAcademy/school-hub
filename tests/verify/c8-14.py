"""Independent answers for the practice questions of c8-14. Shapes are placed on coordinates and measured with the shoelace formula, not with the area formulas of the page."""
from fractions import Fraction as F
from math import isqrt, sqrt
def fx(v): return F(str(v))
def sh(*P):
    P = [(fx(x), fx(y)) for x, y in P]; return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2
def root(n):
    r = isqrt(int(n)); assert r * r == n, n; return r
def rect(w, h): return sh((0, 0), (w, 0), (w, h), (0, h))
def linear(f, target):  # f is proportional to its number: scale f(1) to the target
    return target / f(1)
def solve(k, p):
    g = lambda *n: [p[x] for x in n]
    if k == 'miss': return float(linear(lambda x: rect(x, p['b']), fx(p['A'])))
    if k == 'frame':
        L, W, w = g('L', 'W', 'w'); s = w if p['out'] else -w; return float(abs(sh((-s, -s), (L + s, -s), (L + s, W + s), (-s, W + s)) - rect(L, W)))
    if k == 'cross':
        L, W, a, b = g('L', 'W', 'a', 'b'); n = sum(1 for x in range(L) for y in range(W) if y < a or x < b); return L * W - n if p['rest'] else n
    if k == 'tri': return float(sh((0, 0), (p['b'], 0), (3, p['h'])))
    if k == 'rtri':
        a, b, c = sorted(p['s']); assert a * a + b * b == c * c; return float(sh((0, 0), (a, 0), (0, b)))
    if k == 'decoy':
        assert p['foot'] ** 2 + p['h'] ** 2 == p['s'] ** 2; return float(sh((0, 0), (p['B'], 0), (p['foot'], p['h'])))
    if k == 'lean': return float(sh((p['x'], 0), (p['d'], 0), (0, p['h'])))
    if k == 'h1': return float(linear(lambda x: sh((0, 0), (p['g'], 0), (1, x)), fx(p['A'])))
    if k == 'h2': return float(linear(lambda x: sh((0, 0), (p['c'], 0), (1, x)), sh((0, 0), (p['b'], 0), (2, p['h']))))
    if k == 'h3':  # distance of the corner (0, 0) from the line through (a, 0) and (0, b)
        a, b = g('a', 'b'); return round(a * b / sqrt(a * a + b * b), 4)
    if k == 'med':
        A = p['A']; h = F(A, 1); T = lambda b: sh((0, 0), (b, 0), (5, h)); part, whole = T(1), T(2); return float(A * whole / part if p['up'] else A * part / whole)
    if k == 'ratio':
        m, n, A = g('m', 'n', 'A'); h = linear(lambda x: sh((0, 0), (m, 0), (1, x)), F(A)); return float(sh((0, 0), (m + n, 0), (1, h)) if p['whole'] else sh((m, 0), (m + n, 0), (1, h)))
    if k == 'corner':
        a, b, A = g('p', 'q', 'A'); X, Y, Z = (0, 0), (a * b, 0), (3, a * b); M = (b, 0); N = (F(3, b), a)
        s = lambda P: abs(sum(F(P[i][0]) * P[(i + 1) % 3][1] - F(P[(i + 1) % 3][0]) * P[i][1] for i in range(3))) / 2; return float(A * s([X, M, N]) / s([X, Y, Z]))
    if k == 'quad': return float(sh((0, 0), (3, p['a']), (p['d'], 0), (5, -p['b'])))
    if k == 'shade': return float(sh((0, p['W'] - p['f']), (p['e'], p['W']), (p['L'], 0), (0, 0)))
    if k == 'dots': return float(sh(*p['P']))
    if k == 'par': return float(sh((0, 0), (p['b'], 0), (p['b'] + 2, p['h']), (2, p['h'])))
    if k == 'par2':
        assert p['c'] > p['h']; return float(linear(lambda x: sh((0, 0), (p['c'], 0), (p['c'] + 1, x), (1, x)), sh((0, 0), (p['b'], 0), (p['b'] + 1, p['h']), (1, p['h']))))
    if k == 'par3':
        r = [h for h in range(1, 60) if sh((0, 0), (p['m'] * h, 0), (p['m'] * h + 1, h), (1, h)) == p['A']]; assert len(r) == 1; return r[0] if p['ask'] else p['m'] * r[0]
    if k == 'rho':
        a, b = F(p['p']), F(p['q']); return float(sh((-1, 0), (0, b / 2), (a - 1, 0), (0, -b / 2)) if p['kite'] else sh((-a / 2, 0), (0, b / 2), (a / 2, 0), (0, -b / 2)))
    if k == 'rho2': a = F(p['p']); return float(linear(lambda x: sh((-a / 2, 0), (0, F(x) / 2), (a / 2, 0), (0, -F(x) / 2)), fx(p['A'])))
    if k == 'rho3': h = root(p['s'] ** 2 - F(p['d'], 2) ** 2); a = F(p['d']) / 2; return float(sh((-a, 0), (0, h), (a, 0), (0, -h)))
    if k == 'tz': return float(sh((0, 0), (p['b'], 0), (p['a'] + 1, p['h']), (1, p['h'])))
    if k == 'tzh': return float(linear(lambda x: sh((0, 0), (p['b'], 0), (p['a'] + 1, x), (1, x)), fx(p['A'])))
    if k == 'tzb':
        r = [b for b in range(1, 200) if sh((0, 0), (b, 0), (p['a'] + 1, p['h']), (1, p['h'])) == fx(p['A'])]; assert len(r) == 1; return r[0]
    if k == 'tzi': a, b, s = g('a', 'b', 's'); x = F(b - a, 2); h = root(s * s - x * x); return float(sh((0, 0), (b, 0), (x + a, h), (x, h)))
    if k == 'conv': return p['n'] * p['k'] ** 2
    if k == 'in2': return float(fx(p['A']) / F('2.54') ** 2)
    if k == 'cm2': return float(p['n'] * F('2.54') ** 2)
    if k == 'tiles': return float(F(p['a'] * 12, p['s']) * F(p['b'] * 12, p['s']))
    raise KeyError(k)
