"""Independent answers for the practice questions of c8-02. solve(kind, params) must not look at the JavaScript answer."""
from fractions import Fraction as F
from itertools import count
def expo(v, b):  # v = b^e as an exact fraction → e
    v = F(v); e = 0
    while v > 1: v /= b; e += 1
    while v < 1: v *= b; e -= 1
    assert v == 1; return e
def times(v, p):
    k = 0
    while v % p == 0: v //= p; k += 1
    return k
def sci(c, e): return F(str(c)) * F(10) ** e
def solve(k, p):
    if k == 'pow': return p['b'] ** p['n']
    if k == 'prod': return p['a'] ** p['m'] * p['c'] ** p['n']
    if k == 'pf':
        es = [times(p['N'], q) for q in p['ps']]; m = 1
        for q, e in zip(p['ps'], es): m *= q ** e
        assert m == p['N']; return es
    if k == 'sum':
        v = F(1)
        for e in p['e']: v *= F(3) ** e
        return expo(v, 3)
    if k == 'conv': return expo(p['v'] * p['b'] ** p['n'], p['b'])
    if k == 'pp': return expo((2 ** p['m']) ** p['n'], 2)
    if k == 'ppmiss': return next(m for m in count(1) if (2 ** m) ** p['n'] == 2 ** p['t'])
    if k == 'base': return expo(p['v'] ** p['n'], p['b'])
    if k == 'join': return next(c for c in count(1) if c ** p['n'] == p['a'] ** p['n'] * p['b'] ** p['n'])
    if k == 'split': return next(c for c in count(1) if c ** p['n'] * p['b'] ** p['n'] == p['a'] ** p['n'])
    if k == 'smart': return p['a'] ** (p['n'] + p['x']) * p['b'] ** p['n']
    if k == 'ways': return sum(1 for a in range(p['c'][0]) for b in range(p['c'][1]) for c in range(p['c'][2]))
    if k == 'code': return p['n'] ** p['k']
    if k == 'plate': return 26 ** p['a'] * 10 ** p['d'] * (2 if p['z'] else 1)
    if k == 'sub': return expo(F(3) ** p['m'] / F(3) ** p['n'], 3)
    if k == 'muldiv': return expo(F(2) ** p['m'] * 2 ** p['n'] / 2 ** p['d'], 2)
    if k == 'divbase': return expo(F(p['b'] ** p['t'], p['v'] ** p['n']), p['b'])
    if k == 'npow': return F(1, p['b'] ** p['n'])
    if k == 'cneg': return F(p['c'], p['b'] ** p['n'])
    if k == 'times': return p['b'] ** p['k']
    if k == 'greatest':
        v = [a ** b for a, b in p['L']]; assert v[0] == max(v) and v.count(v[0]) == 1; return True
    if k == 'fracpow': return expo(F(p['x'], p['y']), p['b'])
    if k == 'unitprod': return expo(F(1, p['x']) * F(1, p['y']), p['b'])
    if k == 'sciexp': return next(e for e in range(0, 30) if sci(p['c'], e) == p['N'])
    if k in ('sciform', 'scimul'):
        v = F(p['shown']) if k == 'sciform' else sci(p['a'], p['m']) * sci(p['b'], p['n'])
        good = [sci(c, e) == v and 1 <= F(str(c)) < 10 for c, e in p['O']]; assert good == [True, False, False, False]; return True
