"""Independent answers for the practice questions of c9-03. solve(kind, params) must not look at the JavaScript answer."""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import gcd, isqrt
getcontext().prec = 400
def square(x):  # is the fraction x the square of a fraction?
    x = F(x); return isqrt(x.numerator) ** 2 == x.numerator and isqrt(x.denominator) ** 2 == x.denominator
def stops(p, q):  # by real long division: a remainder 0 must come within q steps
    r = p % q
    for n in range(q + 2):
        if r == 0: return n
        r = r * 10 % q
    return None
def solve(k, p):
    g = p.get
    if k == 'two': return {'+': lambda a, b: a + b, '-': lambda a, b: a - b, '*': lambda a, b: a * b, '/': lambda a, b: F(a, b)}[p['op']](p['a'], p['b'])
    if k == 'sum3': return p['a'] + p['b'] + p['c']
    if k == 'chain': return p['a'] - p['b'] * p['c']
    if k == 'op':
        x, y = F(p['a'], p['b']), F(p['c'], p['d']); return {'+': x + y, '-': x - y, '*': x * y, '/': x / y}[p['op']]
    if k == 'solve':
        return next(x for x in range(-60, 61) if F(x, p['a']) + F(x, p['b']) == F(p['t'], p['L']))
    if k == 'mid':
        a, b = F(p['a'], p['b']), F(p['c'], p['d']); m = a + (b - a) / 2; assert min(a, b) < m < max(a, b); return m
    if k == 'dist': return abs(F(p['a'], p['b']) - F(p['c'], p['d']))
    if k == 'count':
        a, b = F(p['a'], p['b']), F(p['c'], p['d']); return sum(a < F(t, p['m']) < b for t in range(0, p['m'] + 1))
    if k == 'roots':
        r = [square(F(a, b)) for a, b in p['L']]; w = p['ask'] == 'rat'; assert r[0] == w and all(x != w for x in r[1:]); return True
    if k == 'after':  # the option is p^2 = kq^2 with p = k*t: q^2 = k*t^2, or (first question) k | p for every p with k | p^2
        z = p['k']; assert all(n % z == 0 for n in range(1, 2000) if n * n % z == 0); assert any(n % (z * z) for n in range(1, 2000) if n * n % z == 0)
        for t in range(1, 9): assert F((z * t) ** 2, z) == z * t * t
        return True
    if k == 'miss': return abs(p['p'] ** 2 - 2 * p['q'] ** 2)
    if k == 'counter': return next(n for n in range(1, 999) if n * n % p['k'] == 0 and n % p['k'])
    if k == 'hyp': return (p['a'] ** 2 + p['b'] ** 2) ** .5
    if k in ('which', 'nth') and 'n' in p:
        sq, i = 1, 0  # walk along the spiral, triangle by triangle
        while True:
            sq += 1; i += 1
            if k == 'which' and sq == p['n']: return i
            if k == 'nth' and i == p['n']: return sq ** .5
    if k == 'leg': return next(b for b in range(1, 99) if b * b + p['a'] ** 2 == p['n'])
    if k == 'stops':
        r = [stops(a, b) is not None for a, b in p['L']]; w = p['ask'] == 'stop'; assert r[0] == w and all(x != w for x in r[1:]); return True
    if k in ('places', 'places0'): return stops(p['p'], p['q']) or 0
    if k == 'rep':  # digits summed as a geometric series, then checked against the written digits
        a, b = p['pre'], p['rep']; x = F(int(p['w'])) + (F(int(a), 10 ** len(a)) if a else 0) + F(int(b), 10 ** len(a)) / (10 ** len(b) - 1)
        d = str(Decimal(x.numerator) / Decimal(x.denominator)); assert d.startswith((p['w'] + '.' + a + b * 40)[:60]); return x
    if k == 'block':
        seen, r = {}, p['p'] % p['q']; i = 0
        while r not in seen: seen[r] = i; r = r * 10 % p['q']; i += 1
        return i - seen[r]
    if k == 'nth': return p['p'] * 10 ** p['N'] // p['q'] % 10
