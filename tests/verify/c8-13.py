"""Independent answers for the practice questions of c8-13."""
from fractions import Fraction as F
from itertools import permutations
MON = 'January February March April May June July August September October November December'.split()
def follow(st, x):  # do the steps of a trick with the number x
    v = F(x)
    for s in st: v = v * s[1] if s[0] == '*' else v + s[1] if s[0] == '+' else v - s[1] if s[0] == '-' else v / s[1] if s[0] == '/' else v - x
    return v
def same(vals): s = set(vals); assert len(s) == 1, s; return s.pop()
def only(it): r = list(it); assert len(r) == 1, r; return r[0]
def top(b):
    while len(b) > 1: b = [x + y for x, y in zip(b, b[1:])]
    return b[0]
def date(m, d, s=6): return ((m * 5 + s) * 4 + 9) * 5 + d
def shapes(rows): return only((a, b) for a in range(1, 40) for b in range(1, 40) if all(x * a + y * b == t for x, y, t in rows))
def rounds(x, c, n, m=2):
    for _ in range(n): x = m * x - c
    return x
def rev(n): return int(str(n)[::-1])
def solve(k, p):
    if k == 'end': return same(follow(p['st'], x) for x in (1, 5, 12, 40))
    if k == 'need': return only(a for a in range(0, 200) if all(follow([['*', p['m']], ['+', a], ['/', p['m']], ['n']], x) == p['e'] for x in (2, 9)))
    if k == 'expr': return lambda **e: follow(p['st'], F(e['x']).limit_denominator(10 ** 9))
    if k == 'dans': return date(p['m'], p['d'])
    if k == 'dfind': m, d = only((m, d) for m in range(1, 13) for d in range(1, 32) if date(m, d) == p['v']); return f'{d} {MON[m - 1]}'
    if k == 'dtake':
        f = lambda m, d: ((m * p['x'] + p['a']) * p['y'] + p['b']) * p['z'] + d; return same(f(m, d) - (100 * m + d) for m in range(1, 13) for d in (1, 17, 31))
    if k == 'top': return top(p['b'])
    if k == 'topx': return lambda **e: top([c * e['n'] + q for c, q in zip(p['c'], p['k'])])
    if k == 'gdown': return only(z for y in range(0, 60) for z in range(0, 60) if p['a'] + y == p['l'] and top([p['a'], y, z]) == p['t'])
    if k == 'gmid': return only(c for c in range(0, 200) if top([p['a'], c, p['b']]) == p['t'])
    if k == 'gline': return only(n for n in range(0, 300) if top([n + i * p['s'] for i in range(p['rows'])]) == p['t'])
    if k == 'cq': a = only(a for a in range(1, 32) if a + a + 1 + a + 7 + a + 8 == p['s']); return a if p['w'] == 'smallest' else a + 8
    if k == 'cmid':
        c = only(c for c in range(1, 32) if sum(c + o for o in p['off']) == p['s']); assert min(p['off']) + c >= 1 and max(p['off']) + c <= 31; return c if p['w'] == 'middle' else c + min(p['off'])
    if k == 'cx': return lambda **e: sum(e['a'] + o for o in p['off'])
    if k == 'grid': return shapes(p['rows'])[p['w']]
    if k == 'gsum': a, b = shapes(p['rows']); return p['n'][0] * a + p['n'][1] * b
    if k == 'revq': d = abs(p['n'] - rev(p['n'])); assert d % 9 == 0; return d // 9
    if k == 'revs': return same(sum(map(int, str(n))) for n in range(11, 100) if n % 10 and n + rev(n) == p['s'])
    if k == 'revn': return only(n for n in range(11, 100) if n % 10 and n - rev(n) == p['d'] and sum(map(int, str(n))) == p['s'])
    if k == 'maxp': return max((10 * a + b) * c for a, b, c in permutations(p['d']))
    if k == 'cyc': s = str(p['n']); return sum(int(s[i:] + s[:i]) for i in range(3))
    if k == 'rep':
        v = int(str(p['n']) * 2)
        for f in p['f']: assert v % f == 0; v //= f
        return v
    if k == 'heads': return only(x for x in range(p['n'] + 1) if p['p'] * x + p['q'] * (p['n'] - x) == p['L'])
    if k == 'age': return only(d for d in range(1, 100) if p['m'] * d + p['t'] == p['k'] * (d + p['t']))
    if k == 'give': return only(g for g in range(1, 200) if p['m'] * g - p['c'] == g + p['c'])
    if k == 'sell': return only(n for n in range(0, 2000) if n * p['price'] - n * p['cost'] - p['rent'] == p['P'])
    if k == 'price': return only(c for c in range(0, 500) if p['n'] * c - p['n'] * p['cost'] - p['rent'] == p['P'])
    if k == 'gfwd': return rounds(p['x'], p['c'], p['n'])
    if k == 'gback': return only(x for x in range(0, 200) if rounds(x, p['c'], p['n']) == p['e'])
    if k == 'gcost': return only(c for c in range(0, 400) if rounds(p['x'], c, p['n']) == 0)
    if k == 'gexp': return lambda **e: rounds(e['x'], p['c'], p['n'], p['m'])
