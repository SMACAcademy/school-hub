"""Independent answers for the practice questions of c7-10. solve(kind, params) must not look at the JavaScript answer."""
from fractions import Fraction as F
br = lambda n: f'({n})' if n < 0 else str(n)
def walk(start, step, n):  # repeated addition only, no multiplication
    for _ in range(n): start += step
    return start
def times(a, b):  # tokens: put in b, a times; a negative multiplier takes out
    return walk(0, b, a) if a >= 0 else walk(0, -b, -a)
def solve(k, p):
    if k == 'pair': return next([a, p['s'] - a] for a in range(-500, 501) if a - (p['s'] - a) == p['d'])
    if k == 'as': return p['a'] + p['b'] if p['op'] > 0 else next(x for x in range(-300, 301) if x + p['b'] == p['a'])
    if k == 'second': return next(x for x in range(-200, 201) if p['a'] + x == p['p'])
    if k == 'bagv': return times(p['m'], p['n'])
    if k == 'bag': return f"{br(p['m'])}×{br(p['n'])}={times(p['m'], p['n'])}"
    if k == 'mul': return times(p['a'], p['b'])
    if k == 'miss': return next(x for x in range(-300, 301) if times(p['a'], x) == p['P'])
    if k == 'known': assert times(p['a'], p['b']) == p['P']; return times(p['x'], p['y'])
    if k == 'rate': return walk(p['s'], p['v'], p['t'])
    if k == 'marks': return walk(walk(0, p['g'], p['c']), -p['b'], p['w'])
    if k == 'wrong': return next(w for w in range(500) if p['g'] * p['c'] - p['b'] * w == p['v'])
    if k == 'even': return next(x for x in range(20000) if p['g'] * x == p['b'] * p['B'])
    if k == 'div': return next(x for x in range(-300, 301) if x * p['d'] == p['n'])
    if k == 'divn': return times(p['q'], p['d'])
    if k == 'divd': return next(x for x in range(-300, 301) if x and F(p['n'], x) == p['q'])
    if k == 'comp': return F(p['a'] * p['b'], p['c'] * p['d'])
    if k in ('sign', 'prod'):
        v = 1
        for x in p['L']: v = times(x, v)
        return v if k == 'prod' else 'It is 0' if v == 0 else 'It is negative' if v < 0 else 'It is positive'
    if k == 'dist': return times(p['a'], p['b']) + times(p['a'], p['c'])
    if k == 'fac': return p['a'] * p['b'] + p['a'] * p['c']
    if k == 'mix': a, b, c = p['a'], p['b'], p['c']; return eval(['a-b*c', 'a*b-c', '(a-b)*c'][p['f']])
