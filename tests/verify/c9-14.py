"""Independent answers for the practice questions of c9-14.
Volumes: Simpson's rule on the area of the slices (exact here, the slice area is at most quadratic).
Skins: a line or arc turned round an axis covers length x path of its middle point (Pappus). Cubes are counted one by one."""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt, isclose, gcd
P = F(22, 7)
def vol(area, h): return (area(0) + 4 * area(h / 2) + area(h)) * h / 6
def turn(p, q): return 2 * pi * (p[0] + q[0]) / 2 * sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)  # segment (radius, height)
def cyl(r, h): return vol(lambda z: pi * r * r, h)
def cone(r, h): return vol(lambda z: pi * (r * z / h) ** 2, h)
def half(r): return vol(lambda z: pi * (r * r - z * z), r)
def halfskin(r): return 2 * pi * (2 * r / pi) * (pi * r / 2)  # quarter circle, middle point at 2r/pi
def ex(x): return round(x) if abs(x - round(x)) < 1e-7 else x
def faces(cells):  # outside faces of a set of unit cubes
    s = set(cells); return sum((x + a, y + b, z + c) not in s for x, y, z in s for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
def box(a, b, c): return list(product(range(a), range(b), range(c)))
def solve(k, p):
    r, h = p.get('r'), p.get('h')
    if k == 'boxA': return faces(box(p['a'], p['b'], p['c']))
    if k == 'boxV': return len(box(p['a'], p['b'], p['c']))
    if k == 'cubeA': return faces(box(*[next(s for s in range(1, 99) if s ** 3 == p['V'])] * 3))
    if k == 'tray': return faces(box(p['a'], p['b'], p['c'])) - p['a'] * p['b']
    if k == 'walls': return faces(box(p['a'], p['b'], p['c'])) - 2 * p['a'] * p['b']
    if k == 'three': return next(a * b * c for a in range(1, 100) for b in range(1, 100) if a * b == p['x'] for c in [F(p['y'], b)] if a * c == p['z'])
    if k == 'edge': return next(c for c in range(1, 99) if 2 * (p['a'] * p['b'] + p['a'] * c + p['b'] * c) == p['A'])
    if k == 'fit': return sum(1 for _ in product(range(0, p['a'], p['s']), range(0, p['b'], p['s']), range(0, p['c'], p['s'])))
    if k == 'paint': n = p['n']; return sum(1 for q in box(n, n, n) if sum((v == 0) + (v == n - 1) for v in q) == p['f'])
    if k == 'row': return faces(box(p['n'], 1, 1)) * p['s'] ** 2
    if k == 'cut': return sum(6 * p['e'] ** 2 for _ in product(range(0, p['s'], p['e']), repeat=3))
    if k == 'cylS': r = F(r); return 2 * P * r * h + p['c'] * P * r * r
    if k == 'cylV': r = F(r); return P * r * r * h
    if k == 'cylSV': r = next(F(n, 2) for n in range(1, 400) if 2 * P * F(n, 2) * h == p['S']); return P * r * r * h
    if k == 'cylh': return next(x for x in range(1, 200) if P * F(r) ** 2 * x == F(p['V']))
    if k == 'slant': return next(x for x in range(1, 200) if x * x == r * r + h * h)
    if k == 'leg': return next(x for x in range(1, 200) if x * x + p['x'] ** 2 == p['l'] ** 2)
    if k == 'coneS': return turn((0, h), (r, 0)) + (turn((0, 0), (r, 0)) if p['t'] else 0)
    if k == 'cang': return next(a for a in range(1, 361) if a * p['l'] == 360 * r)
    if k == 'coner': return next(F(n, 2) for n in range(1, 400) if P * F(n, 2) * p['l'] == p['A'])
    if k == 'coneV': return cone(r, h)
    if k == 'pyrV': return ex(vol(lambda z: (p['s'] * z / h) ** 2, h))
    if k == 'coneh': return next(x for x in range(1, 200) if isclose(cone(r, x), p['V'] * pi))
    if k == 'pyrh': return next(x for x in range(1, 200) if isclose(vol(lambda z: (p['s'] * z / x) ** 2, x), p['V']))
    if k == 'cup': return ex(p['V'] * vol(lambda z: z * z, p['a'] / p['m']) / vol(lambda z: z * z, 1))
    if k == 'ballS': return 2 * halfskin(r)
    if k == 'ballV': return 2 * half(r)
    if k == 'halfS': return halfskin(r) + (turn((0, 0), (r, 0)) if p['t'] else 0)
    if k == 'halfV': return half(r)
    if k == 'ballVS': return next(2 * halfskin(x) for x in range(1, 100) if isclose(2 * half(x), p['V'] * pi))
    if k == 'ballSV': return next(2 * half(x) for x in range(1, 100) if isclose(2 * halfskin(x), p['S'] * pi))
    if k == 'tin': return cyl(r, 2 * r) - 2 * half(r)
    if k == 'jV': return (cyl(r, h) if h else 0) + (cone(r, p['H']) if p['top'] == 'cone' else half(r)) + (half(r) if p.get('bot') else 0)
    if k == 'jS': return (turn((r, 0), (r, h)) if h else 0) + turn((0, p['H']), (r, 0)) + (halfskin(r) if p.get('bot') else 0)
    if k == 'pow': return len(list(product(range(p['k']), repeat=p['e'])))
    if k == 'pct': x = F(100 + p['x'], 100); return float((x ** p['e'] - 1) * 100)
    if k == 'rat': a = F(p['a'], p['b']) ** p['e']; return [a.numerator, a.denominator]
    if k == 'cylrat': a = F(p['a'] ** 2 * p['c'], p['b'] ** 2 * p['d']); return [a.numerator, a.denominator]
    if k == 'mass': return next(F(n, 2) for n in range(1, 400) if F(n, 2) ** 3 * p['m1'] == p['r'] ** 3 * p['m2'])
    if k == 'pieces': return round((2 * half(p['R']) if p['b'] else p['R'] ** 3) / (2 * half(p['s']) if p['b'] else p['s'] ** 3))
    if k == 'rise': return ex(p['n'] * 2 * half(p['m']) / (pi * p['R'] ** 2))
    if k == 'wire': return 2 * half(p['q']) / cyl(p['R'], 1)
    if k == 'recone': return ex(cyl(p['R'], h) / cone(p['q'], 1))
