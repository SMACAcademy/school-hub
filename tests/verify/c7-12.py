"""Independent answers for the practice questions of c7-12, with exact fractions. solve(kind, params) must not look at the JavaScript answer."""
from fractions import Fraction as F
from datetime import date
import calendar
def d(n, k): return F(n) / F(10) ** k
def ends(q):
    seen, r, b = set(), q.numerator % q.denominator, q.denominator      # follow the remainders of the long division
    while r and r not in seen: seen.add(r); r = r * 10 % b
    return r == 0
def solve(k, p):
    if k == 'fd': return float(F(p['a'], 10 ** p['k']))
    if k == 'unit': return float(d(p['n'], p['d']) / F(10) ** p['k'])
    if k == 'sh': v = d(p['a'], p['pa']); return float(v * 10 ** p['k'] if p['mul'] else v / 10 ** p['k'])
    if k == 'miss':
        v = d(p['a'], p['pa']); w = v * 10 ** p['k'] if p['mul'] else v / 10 ** p['k']; return float(w / v if p['mul'] else v / w)
    if k == 'mul': return float(d(p['a'], p['pa']) * d(p['b'], p['pb']))
    if k == 'kmul': return float(d(p['A'], p['i']) * d(p['B'], p['j']))
    if k == 'kdiv': return float(d(p['A'] * p['B'], p['i']) / d(p['B'], p['j']))
    if k in ('div', 's2'):
        q = d(p['a'], p['pa']) / d(p['b'], p['pb']); assert ends(q); return float(q)
    if k == 'c1': v = d(p['m'], 1) * p['n']; return ('less' if v < p['n'] else 'greater' if v > p['n'] else 'equal') + (' to ' if v == p['n'] else ' than ') + str(p['n'])
    if k == 'c2':
        a, b = d(p['a'], 1), d(p['b'], 1); v = a * b
        return 'greater than both' if v > max(a, b) else 'less than both' if v < min(a, b) else 'between the two numbers' if min(a, b) < v < max(a, b) else None
    if k == 'c3':
        n = p['n']; f = lambda t: n * d(t[1], t[2]) if t[0] == '*' else n / d(t[1], t[2]); ok = (lambda v: v > n) if p['big'] else (lambda v: v < n)
        assert ok(f(p['right'])) and not any(ok(f(w)) for w in p['wrong']); return p['text']
    if k == 'f2d': return float(F(p['a'], p['b']))
    if k == 'never': assert not ends(F(*p['bad'])) and all(ends(F(*g)) for g in p['good']); return f"{p['bad'][0]}/{p['bad'][1]}"
    if k == 's0': return float(sum([d(p['a'], 1)] * p['n']))
    if k == 's1': return float(F(p['a'], 100) * p['m'] + F(p['b'], 100) * p['n'])
    if k == 'days': return (date(p['y'] + 1, 1, 1) - date(p['y'], 1, 1)).days
    if k == 'count': return sum((date(y, 3, 1) - date(y, 2, 28)).days == 2 for y in range(p['a'], p['b'] + 1))
    if k == 'drift': return float(p['N'] * abs(F('365.2422') - (F('365.25') if p['t'] else 365)))
