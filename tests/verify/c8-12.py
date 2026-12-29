"""Independent answers for the practice questions of c8-12."""
from fractions import Fraction as Fr
from statistics import median
def F(x): return Fr(str(x))
def mean(d): return sum(map(F, d)) / len(d)
def at(g, name):
    return g[int(name[1:]) - 2]["BCDE".index(name[0])]
def box(g, a, b):
    return [at(g, c + str(r)) for c in "BCDE" if a[0] <= c <= b[0] for r in range(int(a[1:]), int(b[1:]) + 1)]
def solve(k, p):
    if k == 'mean': return mean(p['d'])
    if k == 'miss':
        x = F(p['m']) * (len(p['k']) + 1) - sum(p['k']); assert mean(p['k'] + [x]) == F(p['m']); return x
    if k == 'dir':
        n, m, v = p['n'], p['m'], p['v']; new = Fr(n * m + v, n + 1) if p['add'] else Fr(n * m - v, n - 1)
        return 'It goes up' if new > m else 'It goes down' if new < m else 'It stays the same'
    if k == 'inc': return Fr(p['n'] * p['m'] + p['v'], p['n'] + 1)
    if k == 'rem': return Fr(p['n'] * p['m'] - p['v'], p['n'] - 1)
    if k == 'need':
        return next(v for v in range(-500, 2000) if Fr(p['n'] * p['m'] + v, p['n'] + 1) == p['M'])
    if k == 'still': return 3 * p['m'] - sum(p['p'])
    if k in ('add', 'mul', 'both', 'one'):
        m = F(p['m']); d = [m - 3, m - 1, m + 4]
        if k == 'add': return mean([x + p['a'] for x in d])
        if k == 'mul': return mean([x * p['b'] for x in d])
        if k == 'both': return mean([x * p['b'] + p['a'] for x in d])
        d = [m] * p['N']; d[0] += F(p['D']); return mean(d)
    if k == 'med': return F(median(p['d']))
    if k == 'medinc': return F(median(p['d'] + [p['x']]))
    if k == 'tot': return p['n'] * F(p['m'])
    if k == 'wrong': return (p['n'] * F(p['m']) - p['E']) / p['n']
    if k == 'two': return mean([p['x']] * p['a'] + [p['y']] * p['b'])
    if k in ('ftot', 'fmean', 'fmed'):
        d = [v for v, f in zip(p['V'], p['F']) for _ in range(f)]
        return sum(d) if k == 'ftot' else mean(d) if k == 'fmean' else F(median(d))
    if k == 'name': return 'BCDE'[p['c']] + str(p['i'] + 2)
    if k == 'val': return at(p['g'], p['cell'])
    if k == 'form':
        f = 'AVERAGE' if p['av'] else 'SUM'; i = p['i']
        return f'={f}(B{i+2}:E{i+2})' if p['row'] else f'={f}({"BCDE"[i]}2:{"BCDE"[i]}5)'
    if k == 'eval':
        d = box(p['g'], p['A'], p['B']); return mean(d) if p['av'] else sum(d)
    if k == 'read': return p['a'][p['i']]
    if k == 'range': return max(p['a']) - min(p['a'])
    if k == 'steep':
        a = p['a']; u = [y - x for x, y in zip(a, a[1:])]; i = u.index(max(u)); assert u.count(max(u)) == 1; return f"{p['labs'][i]} to {p['labs'][i+1]}"
    if k == 'above': return sum(x > y for x, y in zip(p['a'], p['b']))
    if k == 'gap': return max(abs(x - y) for x, y in zip(p['a'], p['b']))
