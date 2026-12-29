"""Independent answers for the practice questions of c7-07: by trying every whole number, or by building the triangle with coordinates and measuring it."""
import math
def tri(a, b, c): return all(2 * max(s) < sum(s) for s in [(a, b, c)])
def built(A, B, base=10.0):  # A at the origin, base along x; returns the third vertex from the crossing of the two arms
    ta, tb = math.radians(A), math.radians(180 - B); d = math.cos(ta) * math.sin(tb) - math.sin(ta) * math.cos(tb)
    if abs(d) < 1e-12: return 'parallel'
    k = base * math.sin(tb) / d
    return (k * math.cos(ta), k * math.sin(ta)) if k > 0 else 'apart'
def ang(p, q, r):  # angle at q
    u = (p[0] - q[0], p[1] - q[1]); v = (r[0] - q[0], r[1] - q[1]); return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))
def third(A, B): return round(ang((0, 0), built(A, B), (10, 0)), 6)
KIND = lambda m: 'right-angled' if abs(m - 90) < 1e-6 else 'obtuse-angled' if m > 90 else 'acute-angled'
SIDE = lambda n: {1: 'equilateral', 2: 'isosceles', 3: 'scalene'}[n]
def solve(k, p):
    if k == 'exist':
        s = p['s']; return 'Yes, they make a triangle' if tri(*s) else 'No, they lie flat on the longest one' if 2 * max(s) == sum(s) else 'No, the two shorter ones do not reach'
    if k == 'which': g = [s for s in p['o'] if tri(*s) == p['can']]; assert len(g) == 1; return ', '.join(map(str, g[0]))
    if k == 'count': s = p['st']; return sum(tri(s[i], s[j], s[m]) for i in range(4) for j in range(i) for m in range(j))
    if k == 'towns':
        a, b = p['a'], p['b']; g = [x for x in p['o'] if not (a + b >= x and a + x >= b and b + x >= a)]; assert len(g) == 1; return f'{g[0]} km'
    if k in ('end', 'many', 'per', 'mult'):
        ok = [x for x in range(1, 100) if tri(p['a'], p['b'], x)]
        return (max(ok) if p['big'] else min(ok)) if k == 'end' else len(ok) if k == 'many' else p['a'] + p['b'] + (max(ok) if p['big'] else min(ok)) if k == 'per' else sum(x % p['t'] == 0 for x in ok)
    if k == 'isoper': g = [p['a'] + p['b'] + x for x in (p['a'], p['b']) if tri(p['a'], p['b'], x)]; assert len(g) == 1; return g[0]
    if k == 'radius':  # vertices N0 N1 N2, sides N0N1, N1N2, N0N2
        c, a, b = p['s']; x = (b * b + c * c - a * a) / 2 / c; y = math.sqrt(b * b - x * x); return round(math.hypot(x - (c if p['from'] else 0), y), 6)
    if k == 'case': d = p['c'] - p['a'] - p['b']; assert max(p['a'], p['b']) < p['c']; return 'They touch at one point' if d == 0 else 'They do not meet' if d > 0 else 'They cross at two points'
    if k == 'over': lo, hi = p['c'] - p['b'], p['a']; return abs(hi - lo)
    if k == 'least': return next(b for b in range(1, 99) if tri(p['c'], p['a'], b))
    if k == 'touch': s = next(x / 2 for x in range(1, 200) if x / 2 + x / 2 + p['d'] == p['c']); return s + p['d'] if p['big'] else s
    if k == 'third': return third(p['a'], p['b'])
    if k == 'eqbase': return next(b for b in range(1, 90) if b + b + p['t'] == 180)
    if k == 'eqtop': return third(p['e'], p['e'])
    if k == 'right': return third(p['a'], 90)
    if k == 'ratio': x = next(x for x in range(1, 180) if sum(x * m for m in p['R']) == 180); v = [x * m for m in p['R']]; return max(v) if p['w'] == 'largest' else min(v)
    if k == 'alg': return next(x for x in range(1, 180) if x + x + p['d'] + x + p['e'] == 180)
    if k == 'pairok': t = built(p['a'], p['b']); return {'parallel': 'No, the arms are parallel', 'apart': 'No, the arms move apart'}.get(t if isinstance(t, str) else '', 'Yes, the arms meet')
    if k == 'edge': ok = [b for b in range(1, 180) if not isinstance(built(p['a'], b), str)]; return max(ok) if p['big'] else min(set(range(1, 180)) - set(ok))
    if k == 'lean': return next(d for d in range(1, p['b']) if not isinstance(built(p['a'], p['b'] - d), str) and abs(third(p['a'], p['b'] - d) - p['c']) < 1e-6)
    if k == 'most': return max(x for x in range(1, 180) if (p['m'] + p['n']) * x < 180)
    if k == 'out':
        C = (10, 0); return round(ang(built(p['b'], 180 - p['a'] - p['b']), C, (20, 0)), 6)
    if k == 'far': return next(x for x in range(1, 180) if x + p['a'] == p['e'] and abs(180 - third(x, p['a']) - p['e']) < 1e-6)
    if k == 'two': return third(180 - p['x'], 180 - p['y'])
    if k == 'half': return next(x for x in range(1, 90) if abs(180 - third(x, x) - p['e']) < 1e-6)
    if k == 'times': return next(x for x in range(1, 90) if x + p['m'] * x == p['e'])
    if k == 'foot':
        A = built(p['b'], p['c']); x = A[0]; return 'Exactly at B' if abs(x) < 1e-6 else 'Exactly at C' if abs(x - 10) < 1e-6 else 'Outside, beyond B' if x < 0 else 'Outside, beyond C' if x > 10 else 'Inside the side BC'
    if k == 'part': return round(ang((0, 0), (lambda A: A)(built(p['g'], 60)), (built(p['g'], 60)[0], 0)), 6)
    if k in ('whole', 'other'):
        b = next(b for b in range(1, 90) if round(ang((0, 0), built(b, 45), (built(b, 45)[0], 0)), 6) == p['x']) if k == 'whole' else p['b']; c = p['c'] if k == 'whole' else next(c for c in range(1, 180) if b + c < 180 and abs(third(b, c) - p['t']) < 1e-6)
        A = built(b, c); return round(ang((0, 0), A, (10, 0)), 6) if k == 'whole' else round(ang((10, 0), A, (A[0], 0)), 6)
    if k == 'sides': return SIDE(len(set(p['s'])))
    if k == 'angs': assert sum(p['v']) == 180; return KIND(max(p['v']))
    if k == 'kind': return KIND(max(p['a'], p['b'], third(p['a'], p['b'])))
    if k == 'both': v = [p['a'], p['b'], round(third(p['a'], p['b']))]; return f'{SIDE(len(set(v)))} and {KIND(max(v))}'
