"""Independent answers for the practice questions of c7-09. solve(kind, params) must not look at the JavaScript answer."""
import re
from itertools import permutations
from math import sin, cos, radians, sqrt, isclose
def nums(s): return [int(x) for x in re.findall(r'\d+', s)]
def one(good):  # exactly one option is right, and it is the first
    assert good == [True] + [False] * (len(good) - 1), good; return True
def classify(a, b, eq, right=None):
    """eq: list of [first, second]; finds the matching of corners and the congruence rule, or None"""
    ok = []
    for p in permutations(b):
        m = dict(zip(a, p))
        if all(sorted(m[c] for c in x.replace('∠', '')) == sorted(y.replace('∠', '')) for x, y in eq): ok.append(m)
    assert ok, eq
    S = {frozenset(x) for x, _ in eq if x[0] != '∠'}; A = {x[1] for x, _ in eq if x[0] == '∠'}
    if len(S) == 3: return 'SSS', ok
    if len(S) == 2 and len(A) == 1:
        v = next(iter(A)); meet = next(iter(frozenset.intersection(*S)))
        if v == meet: return 'SAS', ok
        if right == v: return 'RHS', ok
        return None, ok
    if len(S) == 1 and len(A) == 2: return ('ASA' if A == set(next(iter(S))) else 'AAS'), ok
    return None, ok
def corner(b, h):  # numeric check of an isosceles triangle: base angles b, top angle h
    assert isclose(2 * b + h, 180) and b > 0 and h > 0
def solve(k, p):
    if k == 'circ': return one([(n / 2 if 'diameter' in o else n) == p['d'] / 2 for o in p['o'] for n in nums(o)[:1]])
    if k == 'rect': return one([sorted(nums(o)) == sorted([p['a'], p['b']]) for o in p['o']])
    if k == 'tick': return one([sorted(nums(o)[:2]) == sorted([p['a'], p['b']]) and nums(o)[2] == p['g'] for o in p['o']])
    if k == 'three':
        for o in p['o'][:1]: x = sorted(nums(o)); assert x[0] + x[1] > x[2]
        return one([sorted(nums(o)) == sorted(p['s']) for o in p['o']])
    if k == 'rule':
        c, m = classify(p['a'], p['b'], p['eq'], p['right']); return c or p['NO']
    if k == 'need':
        g = []
        for o in p['o']:
            e = [x.strip() for x in o.split('=')][:2]; g.append(classify(p['a'], p['b'], p['have'] + [e], p['right'])[0] == p['want'])
        return one(g)
    if k == 'pang': return '∠' + dict(zip(p['a'], p['b']))[p['x']]
    if k == 'pside': m = dict(zip(p['a'], p['b'])); return ''.join(m[c] for c in p['x'])
    if k == 'state':
        g = []
        for o in p['o']:
            t = re.findall('[A-Z]{3}', o); m = dict(zip(*t)); g.append(all(sorted(m[c] for c in x) == sorted(y) for x, y in p['eq']))
        return one(g)
    if k == 'mside':
        s = p['s']; assert 2 * max(s) < sum(s); inv = dict(zip(p['b'], p['a'])); L = {frozenset(p['a'][i] + p['a'][(i + 1) % 3]): s[i] for i in range(3)}; return L[frozenset(inv[c] for c in p['Q'])]
    if k == 'mang': A = dict(zip(p['b'], [p['A'], p['B'], 180 - p['A'] - p['B']])); return A[p['x']]
    if k == 'peri': z = p['P'] - p['s1'] - p['s2']; assert 2 * max(z, p['s1'], p['s2']) < p['P']; return z
    if k == 'base': b = next(x / 2 for x in range(1, 360) if x + p['t'] == 180); corner(b, p['t']); return b
    if k == 'top': corner(p['g'], 180 - 2 * p['g']); return 180 - 2 * p['g']
    if k == 'ext': g = 180 - p['e']; corner(g, 2 * p['e'] - 180); return 2 * p['e'] - 180
    if k == 'ratio': u = 180 / (2 * p['b'] + p['t']); corner(u * p['b'], u * p['t']); return u * (p['b'] if p['ask'] == 'base' else p['t'])
    if k == 'bow': return p['a'] if p['ask'] == 'D' else 180 - p['a'] - p['o']
    if k == 'kite':  # build the kite with coordinates and measure the whole angle
        from math import atan2, degrees
        a, b = radians(p['a']), radians(p['b']); c = 180 - p['a'] - p['b']; AB = 1; AC = sin(b) / sin(radians(c)); B = (cos(a), sin(a)); D = (cos(a), -sin(a)); C = (AC, 0)
        def ang(P, Q, R): d = degrees(atan2(P[1] - Q[1], P[0] - Q[0]) - atan2(R[1] - Q[1], R[0] - Q[0])) % 360; return min(d, 360 - d)
        return round(ang(B, C, D) if p['ask'] == 'BCD' else ang(B, (0, 0), D), 6)
    if k == 'cross': return 180 - (p['x'] + p['y']) - p['y'] if p['ask'] == 'A' else 180 - 2 * p['y']
    if k == 'rod':  # points of the ray from P at distance R from Q, with Q at (d, 0) and the ray at angle asin(h/d)
        h, d, R = p['h'], p['d'], p['R']; c = sqrt(d * d - h * h); disc = R * R - h * h
        if disc < 0: return 0
        return len({round(s, 9) for s in (c - sqrt(disc), c + sqrt(disc)) if s > 1e-9})
