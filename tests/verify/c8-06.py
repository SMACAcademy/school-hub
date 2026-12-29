"""Independent answers for the practice questions of c8-06."""
import random, re
def ev(s, v, x):
    s = s.replace('^', '**').replace(' ', ''); s = re.sub(r'(?<=[\da-z)])(?=[a-z(])', '*', s)
    return eval(s, {}, {v: x, 'z': x})
def tiles(c, d, n): return sum(1 for _ in range(n) for _ in range(n + c)) + d
def solve(k, p):
    if k == 'chg': return (p['a'] + p['m']) * (p['b'] + p['n']) - p['a'] * p['b']
    if k == 'exp': return lambda **e: (p['a'] * e[p['v']] + p['b']) * (p['c'] * e[p['v']] + p['d']) if len(p) == 5 else None
    if k == 'exp2': return lambda **e: (p['a'] * e[p['s']] + p['b'] * e[p['t']]) * (p['c'] * e[p['s']] + p['d'] * e[p['t']])
    if k == 'mul': return sum(p['a'] for _ in range(p['b']))
    if k == 'sq': return sum(range(1, 2 * p['n'], 2))
    if k == 'sqx': return lambda **e: (p['a'] * e[p['v']] + p['b'] * (e[p['w']] if p['w'] else 1)) ** 2
    if k == 'dsq': return sum(range(2 * p['b'] + 1, 2 * p['a'], 2))
    if k == 'dsx': return lambda **e: (p['a'] * e[p['v']]) ** 2 - (p['b'] * (e[p['w']] if p['w'] else 1)) ** 2
    if k == 'same':
        same = lambda o: all(abs(ev(o, p['v'], x) - eval(p['e'], {}, {'z': x})) < 1e-9 for x in (-3, 2, 5, 11))
        assert same(p['o'][0]) and not any(same(o) for o in p['o'][1:]); return True
    if k == 'pat': return tiles(p['c'], p['d'], p['n'])
    if k == 'patx': return lambda n: n * (n + p['c']) + p['d']
    if k == 'patn': return next(n for n in range(1, 99) if tiles(p['c'], p['d'], n) == p['N'])
    if k == 'ibeam': return p['x'] * (p['x'] + 2 * p['y']) - 3 * p['x'] * p['y']
    if k == 'path': return lambda x: (x + 2 * p['w']) * (x + p['k'] + 2 * p['w']) - x * (x + p['k'])
