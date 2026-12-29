"""Independent answers for the practice questions of c8-01. solve(kind, params) must not look at the JavaScript answer."""
from math import isqrt
def smallest(N, power):
    m = 1
    while True:
        r = round((N * m) ** (1 / power))
        if any((r + d) ** power == N * m for d in (-1, 0, 1)): return m
        m += 1
def solve(k, p):
    if k == 'sq': return p['n'] ** 2
    if k == 'sqfr': return (p['a'] / p['b']) ** 2
    if k == 'notsq':
        assert all(isqrt(x) ** 2 == x for x in p['ok']); assert isqrt(p['bad']) ** 2 != p['bad']; return p['bad']
    if k == 'lastsq': return int(str(p['n'] ** 2)[-1])
    if k == 'zeros': s = str((p['d'] * 10 ** p['z']) ** p['e']); return len(s) - len(s.rstrip('0'))
    if k == 'oddsum': return sum(range(1, 2 * p['n'], 2))
    if k == 'nextsq': return (p['n'] + 1) ** 2
    if k == 'between': return len(range(p['n'] ** 2 + 1, (p['n'] + 1) ** 2))
    if k == 'root': return isqrt(p['s'])
    if k == 'makesq': return smallest(p['N'], 2)
    if k == 'makecube': return smallest(p['N'], 3)
    if k == 'floor': return isqrt(p['N'])
    if k == 'near': return min(range(1, 60), key=lambda a: abs(a - p['N'] ** .5))
    if k == 'cube': return p['n'] ** 3
    if k == 'croot': return next(a for a in range(1, 100) if a ** 3 == p['c'])
