"""Independent answers for the practice questions of c7-01."""
from fractions import Fraction as F
from math import prod
CITY = {'Mumbai': (12442373, 11978450), 'New Delhi': (11007835, 9879172), 'Bengaluru': (8425970, 4301326), 'Hyderabad': (6809970, 3637483), 'Ahmedabad': (5570585, 3520085), 'Chennai': (4681087, 4343645), 'Kolkata': (4486679, 4572876), 'Surat': (4467797, 2433835), 'Vadodara': (3552371, 1690000), 'Pune': (3115431, 2538473), 'Jaipur': (3046163, 2322575), 'Lucknow': (2815601, 2185927), 'Kanpur': (2767031, 2551337), 'Nagpur': (2405665, 2052066), 'Indore': (1960631, 1474968), 'Thane': (1818872, 1262551), 'Bhopal': (1798218, 1437354), 'Visakhapatnam': (1728128, 1345938), 'Pimpri-Chinchwad': (1727692, 1012472), 'Patna': (1684222, 1366444)}
W = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
W.update({w: 10 * (i + 2) for i, w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split())})
BIG = {'thousand': 10**3, 'lakh': 10**5, 'million': 10**6, 'crore': 10**7, 'billion': 10**9, 'arab': 10**9}
def words(s):
    total = cur = 0
    for w in s.split():
        if w in W: cur += W[w]
        elif w == 'hundred': cur *= 100
        else: total += cur * BIG[w]; cur = 0
    return total + cur
def near(n, p): return min(range(n // p * p, n // p * p + 2 * p, p), key=lambda c: (abs(c - n), -c))
def ind(n):
    s = str(n); h, t = s[:-3], s[-3:]; g = []
    while h: g.insert(0, h[-2:]); h = h[:-2]
    return ','.join(g + [t])
def solve(k, p):
    if k == 'words': return words(p['w'])
    if k == 'pressn': return F(p['N'], p['b'])
    if k == 'shown': return sum([p['b']] * p['k'])
    if k == 'fewest':  # greedy with real buttons
        n, c = p['n'], 0
        for b in (100000, 10000, 1000, 100, 10, 1):
            while n >= b: n -= b; c += 1
        return c
    if k == 'save':
        n = 1000 * p['a'] + 100 * p['b'] + 10 * p['c'] + p['d']; return p['a'] + p['b'] + p['c'] + p['d'] - solve('fewest', {'n': n})
    if k == 'zeros': return len(str(10 ** p['z'] * BIG[p['u']])) - 1
    if k == 'conv': return F(p['k'] * 10 ** p['a'], 10 ** p['b'])
    if k == 'cmp':
        a, b = p['x'] * 10 ** p['a'], p['y'] * 10 ** p['b']; return 'is less than' if a < b else 'is greater than' if a > b else 'is equal to'
    if k == 'round': return near(p['n'], p['p'])
    if k == 'estsum': return near(p['a'], 100000) + near(p['b'], 100000)
    if k == 'closest':
        e = p['a'] + p['b'] if p['plus'] else p['a'] - p['b']; return ind(min(p['o'], key=lambda c: abs(c - e)))
    if k == 'grow': a, b = CITY[p['n']]; return near(a - b, 100000)
    if k == 'diff': return near(CITY[p['x']][0] - CITY[p['y']][0], 100000)
    if k in ('prod', 'mul'): return prod(p['f'])
    if k == 'len':
        a, b = p['a'], p['b']; lo = len(str(10 ** (a - 1) * 10 ** (b - 1))); hi = len(str((10 ** a - 1) * (10 ** b - 1))); return f'{lo} or {hi} digits'
    if k == 'plen': return len(str(p['A'] * p['B']))
    if k == 'missing': return next(b for b in range(1, 40) if len(str(10 ** (p['a'] + b - 2))) == p['lo'] and len(str((10 ** p['a'] - 1) * (10 ** b - 1))) == p['hi'])
    if k == 'fit': c = p['s'] * p['v']; return f'Yes, they hold {ind(c)}' if c >= CITY[p['c']][0] else f'No, they hold only {ind(c)}'
    if k == 'days': return p['N'] // p['s']
    if k == 'ceil': d = 0; return next(d for d in range(1, 10**6) if d * p['k'] >= p['D'])
