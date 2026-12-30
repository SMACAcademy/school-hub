"""Independent answers for the practice questions of c9-02: searches, lists and substitution, not the page's formulas."""
from fractions import Fraction as F
import math

def only(it):
    r = list(it); assert len(r) == 1, r; return r[0]
def steps(b, d, n):  # walk step by step
    for _ in range(n): b += d
    return b
def edges(k, n):  # matches in a chain of n polygons with k sides, laid one polygon after the other
    used = 0
    for i in range(n): used += k if i == 0 else k - 1
    return used
def rate(p):  # price of one unit by trying every price
    return only((a, p['y1'] - a * p['x1']) for a in range(1, 400) if p['y1'] - a * p['x1'] == p['y2'] - a * p['x2'])
def s(v): return str(v).replace('-', '−')
def eq(a, b): return 'y=' + {1: 'x', -1: '-x'}.get(a, f'{a}x') + (f'{b:+d}' if b else '')

def solve(k, p):
    if k == 'deg': return max(e for c, e in p['T'] if c)
    if k == 'coef': return sum(c for c, e in p['T'] if e == p['w'])
    if k == 'val': return steps(p['b'], p['x'], p['a'])if p['a'] > 0 else steps(p['b'], -p['x'], -p['a'])
    if k == 'quad': return (p['a'] * p['x'] + p['b']) * p['x'] + p['c']
    if k == 'sumdiff': return only(x for x in range(1, p['S']) if x + x + p['d'] == p['S'])
    if k == 'times': return only(x for x in range(1, p['T']) if p['T'] - x == p['k'] * x)
    if k == 'ages': return only(x for x in range(1, 90) if (x + p['y']) + (p['m'] * x + p['y']) == p['T'])
    if k == 'coins': return only(x for x in range(1, 200) if p['a'] * x + p['b'] * p['k'] * x == p['T'])
    if k == 'added': return only(x for x in range(1, 500) if p['k'] * x + p['c'] == p['j'] * (x + p['c']))
    if k == 'rect': return only(L for L in range(1, p['P']) if L == p['q'] * (F(p['P'], 2) - L) + p['p'])
    if k == 'chain': return lambda n: n * p['k'] - (n - 1)
    if k == 'lin':
        S = p['S']; d = S[1] - S[0]; assert all(b - a == d for a, b in zip(S, S[1:])); return lambda n: S[0] + (n - 1) * d
    if k == 'full': return max(n for n in range(1, 200) if edges(p['k'], n) <= p['N'])
    if k == 'nth': return steps(p['b'], p['a'], p['n'])
    if k == 'which': return only(n for n in range(1, 500) if steps(p['b'], p['a'], n) == p['N'])
    if k == 'after': return steps(p['b'], p['d'], p['t'])
    if k == 'when': return only(n for n in range(0, 100) if steps(p['b'], p['d'], n) == p['V'])
    if k == 'form': return f"{p['b']}{p['d']:+d}t"
    if k == 'aa': return rate(p)[0]
    if k == 'bb': return rate(p)[1]
    if k == 'yy': a, b = rate(p); return steps(b, a, p['x3'])
    if k in ('sl', 'ic'):
        y = lambda x: F(p['a'] * x + p['b'], p['c']); return y(8) - y(7) if k == 'sl' else y(0)
    if k == 'pic': return eq(p['a'], p['b'])
    if k == 'on':
        on = [y == p['a'] * x + p['b'] for x, y in p['o']]; assert on == [True, False, False, False]; return True
    if k == 'xcut':
        x = only(F(i, 60) for i in range(-1200, 1201) if p['a'] * F(i, 60) + p['b'] == 0); return x
    if k == 'par': return lambda x: p['y1'] + p['a'] * (x - p['x1'])
    if k == 'two': return lambda x: p['y1'] + (p['y2'] - p['y1']) / (p['x2'] - p['x1']) * (x - p['x1'])
