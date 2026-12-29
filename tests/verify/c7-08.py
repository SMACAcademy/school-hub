"""Independent answers for the practice questions of c7-08, with exact fractions."""
from fractions import Fraction as F
def prod(fs):
    t = F(1)
    for a, b in fs: t *= F(a, b)
    return t
def side(v, w, hi, lo, eq): return hi if v > w else lo if v < w else eq
def solve(k, p):
    if k == 'mul': return float(prod(p['f']))
    if k == 'which':
        assert prod(p['f']) == F(p['blue'], p['all'])
        for a, b, c, d in p['w']: assert F(a, b) * F(c, d) != F(p['blue'], p['all'])
        return True
    if k == 'cmp1': n = p['n']; return side(F(*p['x']) * n, n, f'more than {n}', f'less than {n}', f'exactly {n}')
    if k == 'cmp2':
        x, y = F(*p['x']), F(*p['y']); v = x * y
        return 'greater than both numbers' if v > max(x, y) else 'less than both numbers' if v < min(x, y) else 'between the two numbers'
    if k == 'cmp3':
        x, y = F(*p['x']), F(*p['y']); v = x * y if p['op'] == '*' else x / y; t = str(x)
        return side(v, x, 'greater than ' + t, 'less than ' + t, 'equal to ' + t)
    if k == 'div': return float(F(*p['x']) / F(*p['y']))
    if k in ('story', 'storyn'):
        a, b, N, t = p['a'], p['b'], p['N'], p['t']; f = F(a, b)
        if k == 'story': return [f'{N}÷{a}/{b}', f'{a}/{b}÷{N}', f'{a}/{b}×{N}'][t]
        return float([N / f, f / N, f * N][t])
    if k == 'taps': return float(1 / sum(1 / F(*t) for t in p['t']))
    if k == 'rest':
        left = 1 - F(p['a'], p['b']); second = left * F(p['c'], p['d'])
        return float(left - second if p['keep'] else second)
