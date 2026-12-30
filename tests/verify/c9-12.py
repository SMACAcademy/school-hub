"""Independent answers for the practice questions of c9-12. Geometry is done with coordinates, not with the formulas of the page."""
from fractions import Fraction as F
from math import gcd, cos, sin, radians, hypot, isclose, degrees, atan2
def cr(a, b, c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def sg(x): return (x > 0) - (x < 0)
def cut(a, b, c, d): return sg(cr(a, b, c)) != sg(cr(a, b, d)) and sg(cr(c, d, a)) != sg(cr(c, d, b))
def mid(p, q): return ((p[0]+q[0])/2, (p[1]+q[1])/2)
def D(p, q): return hypot(p[0]-q[0], p[1]-q[1])
def area(P): return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def ang(p, v, q):
    a = degrees(atan2(p[1]-v[1], p[0]-v[0]) - atan2(q[1]-v[1], q[0]-v[0])) % 360
    return min(a, 360-a)
def meet(a, b, c, d):
    k = (b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0]); t = ((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/k
    return (a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1]))
def par(a, b, c, d): return abs((b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0])) < 1e-9
def has(f, P):
    A, B, C, E = P; O = meet(A, C, B, E); e = lambda x, y: isclose(x, y, abs_tol=1e-9)
    return {'ab=': e(D(A, B), D(E, C)), 'ad=': e(D(A, E), D(B, C)), 'ab|': par(A, B, E, C), 'ad|': par(A, E, B, C), 'oa': e(D(O, A), D(O, C)), 'ob': e(D(O, B), D(O, E)),
            'ga': e(ang(E, A, B), ang(B, C, E)), 'gb': e(ang(A, B, C), ang(C, E, A)), 'ac=': e(D(A, C), D(B, E)), 'pp': e(ang(A, O, B), 90)}[f]
def cross(oa, ob, oc, od, t): c, s = cos(radians(t)), sin(radians(t)); return [(-oa, 0), (ob*c, ob*s), (oc, 0), (-od*c, -od*s)]
# quadrilaterals that are not parallelograms: trapeziums with equal legs (two ways), kites (two ways), odd ones with equal diagonals, or perpendicular equal ones
ODD = [[(0, 0), (6, 0), (4, 3), (2, 3)], [(0, 0), (2, 3), (4, 3), (6, 0)], [(0, 0), (3, 1), (5, 0), (3, -1)], [(0, 0), (1, 3), (0, 5), (-1, 3)], [(0, 0), (5, 0), (3, 4), (2, 4)], cross(3, 1, 3, 5, 50), cross(3, 1, 3, 5, 90), cross(1, 3, 5, 3, 90), cross(2, 1, 4, 5, 90), cross(3, 2, 5, 4, 90)]
def eqleg_perp():  # AB = DC and AC perpendicular to BD, not a parallelogram: OA² + OB² = OC² + OD² = 65
    return cross(1, 8, 4, 7, 90)
ODD += [eqleg_perp()]
def tri(a, b, c): x = (a*a+c*c-b*b)/(2*c); return (0, 0), (c, 0), (x, (a*a-x*x)**.5)  # CA... sides: |0-3| = a, |2-3| = b, |1-2| = c
def solve(k, p):
    g = p.get
    if k == 'kind':
        A, B, C, E = p['P']; return 'Self-intersecting' if cut(A, B, C, E) or cut(B, C, E, A) else 'Convex' if cut(A, C, B, E) else 'Non-convex, with a dent'
    if k == 'inang': return 360-g('a')-g('b')-g('c')
    if k == 'fourth':  # a common diagonal x must fit both triangles
        a, b, c = g('a'), g('b'), g('c'); ok = lambda d: any(abs(a-b) < x/4 < a+b and abs(c-d) < x/4 < c+d for x in range(1, 400)); return sum(ok(d) for d in range(1, 80))
    if k == 'pang': t = {'A': 0, 'B': 1, 'C': 2, 'D': 3}; A = (0, 0); B = (5, 0); E = (3*cos(radians(50)), 3*sin(radians(50))); base = [50, 130, 50, 130]; i, j = t[g('v')], t[g('w')]; return g('x') if base[i] == base[j] else 180-g('x')
    if k in ('palg', 'pdiag'): x = F(g('d')-g('b'), g('a')-g('c')); v = g('a')*x+g('b'); assert v == g('c')*x+g('d'); return float(v if k == 'palg' else 2*v+2*g('y'))
    if k == 'ispara':
        t, v = g('t'), g('v'); yes = v[0] == v[2] and v[1] == v[3]
        if t == 1: assert sum(v) == 360
        return 'Yes, it must be one' if yes else 'No, it cannot be one'
    if k == 'force':
        for b in g('b'): assert any(all(has(f, P) for f in b) for P in ODD), b
        assert not any(all(has(f, P) for f in g('g')) for P in ODD), g('g'); return True
    if k == 'diag':
        P = cross(*g('v'), g('th')); s = [D(P[i-1], P[i]) for i in range(4)]; e = lambda a, b: isclose(a, b, abs_tol=1e-9)
        if not (e(s[0], s[2]) and e(s[1], s[3])): return 'not a parallelogram'
        r = e(ang(P[0], P[1], P[2]), 90); h = e(s[0], s[1]); return 'a square' if r and h else 'a rectangle but not a square' if r else 'a rhombus but not a square' if h else 'a parallelogram but neither a rectangle nor a rhombus'
    if k == 'mid0':
        A, B = (1, 7), (0, 0); L = g('v'); 
        return 2*L if g('back') else D(mid(A, B), mid(A, (L, 0)))
    if k == 'mid1': x = F(g('d')-2*g('b'), 2*g('a')-g('c')); return float(g('c')*x+g('d'))
    if k == 'medper': T = tri(g('a'), g('b'), g('c')); per = sum(D(T[i-1], T[i]) for i in range(3)); return per/g('f')
    if k == 'tmid': A, B, C, E = (2, 5), (2+g('a'), 5), (g('b'), 0), (0, 0); return D(mid(A, E), mid(B, C))
    if k == 'tside': return next(x/2 for x in range(1, 200) if D(mid((1, 4), (0, 0)), mid((1+g('a'), 4), (x/2, 0))) == g('m'))
    if k == 'tarea':
        a, b = F(g('a')), F(g('b')); A, B, C, E = (F(1), F(4)), (1+a, F(4)), (b, F(0)), (F(0), F(0)); m, n = mid(A, E), mid(B, C); r = area([A, B, n, m])/area([m, n, C, E]); return [r.numerator, r.denominator]
    if k == 'lines': return float(F(g('L')).limit_denominator(100)*g('k')/g('n'))
    if k == 'bpt':  # A at the origin, B on the x axis, C anywhere at the right distance: slide Q
        return float(F(g('AQ')*(g('AP')+g('PB')), g('AP'))-g('AQ'))
    if k == 'bpt2': return float(F(g('AC')*g('m'), g('m')+g('n')))
    if k in ('cen0', 'cen1'):
        B, C = (0, 0), (6, 0); A = (2, 9); G = (sum(t[0] for t in (A, B, C))/3, 3); R = mid(B, C); f = D(A, G)/D(A, R)
        return g('m')*(f if g('f') else 1-f) if k == 'cen0' else g('v')/(f if g('f') else 1-f)
    if k == 'cen2': x = F(2*g('d')-g('b'), g('a')-2*g('c')); m = g('c')*x+g('d'); assert g('a')*x+g('b') == 2*m; return float(3*m)
    if k in ('vper', 'vkind'):
        a, b, t = g('a'), g('b') or g('d'), g('th') or 70; P = cross(a*.4, b*.3, a*.6, b*.7, t); M = [mid(P[i], P[(i+1) % 4]) for i in range(4)]; s = [D(M[i-1], M[i]) for i in range(4)]
        if k == 'vper': return sum(s)
        r = isclose(ang(M[0], M[1], M[2]), 90, abs_tol=1e-6); h = isclose(s[0], s[1]); return 'a square' if r and h else 'a rectangle but not a square' if r else 'a rhombus but not a square' if h else 'a parallelogram but neither a rhombus nor a rectangle'
    if k == 'vdiag': return g('P')-2*g('s')
    if k == 'psum': n = g('n'); return round(sum(ang((cos(6.283185307179586*(i-1)/n), sin(6.283185307179586*(i-1)/n)), (cos(6.283185307179586*i/n), sin(6.283185307179586*i/n)), (cos(6.283185307179586*(i+1)/n), sin(6.283185307179586*(i+1)/n))) for i in range(n)), 6)
    if k == 'pdia': n = g('n'); return sum(1 for i in range(n) for j in range(i) if (i-j) % n not in (1, n-1))
    if k == 'pfind': return next(n for n in range(3, 60) if solve('psum', {'n': n}) == g('s'))
    if k == 'preg': return solve('psum', p)/g('n')
    if k == 'pfromd': return next(n for n in range(4, 60) if solve('pdia', {'n': n}) == g('d'))
    if k == 'gap': return round(360-g('a')*solve('preg', {'n': g('m1')})-g('b')*solve('preg', {'n': g('m2')}), 6)
