"""Independent answers for the practice questions of c7-03. solve(kind, params) must not look at the JavaScript answer."""
from decimal import Decimal as D
from fractions import Fraction as F
def solve(k, p):
    if k == 'read': return F(p['n'], p['d'])
    if k == 'gap': return F(p['n'], 100) - F(p['f'], 100)
    if k == 'cnt': return p['n'] if p['to'] == 'pieces' else D(p['n']) / D(p['d'])
    if k == 'how':
        worth = [F(10), F(1), F(1, 10), F(1, 100), F(1, 1000)]; return p['m'] * worth[p['a']] / worth[p['b']]
    if k == 'fadd': return F(p['a'], p['d']) + F(p['b'], p['d'])
    if k == 'fsub': return F(p['a'], p['d']) - F(p['b'], p['d'])
    if k == 'parts':
        worth = [D('100'), D('10'), D('1'), D('0.1'), D('0.01'), D('0.001')]; return sum(d * worth[i] for i, d in p['g'])
    if k == 'heap': return sum(n * w for n, w in zip(p['c'], (D('10'), D('1'), D('0.1'), D('0.01'))))
    if k == 'unit': return p['v'] if p['back'] else F(p['v'], 10 ** p['p'])
    if k == 'hours': return F(p['h'] * 10 + p['t'], 10) * 60
    if k == 'overs': return sum(6 for _ in range(p['o'])) + p['b']
    if k == 'bill': return F(p['n'] * 10 * p['pr'], 100)
    if k == 'line':
        lo, hi = F(p['lo'], p['d']), F(p['hi'], p['d']); return lo + (hi - lo) * p['i'] / p['n']
    if k == 'big':
        a, b = D(p['a']), D(p['b']); return 'They are equal' if a == b else p['a'] if a > b else p['b']
    if k == 'order': return [F(v, 1000) for v in sorted(p['L'], reverse=not p['up'])]
    if k == 'near':
        d = sorted(abs(o) for o in p['O']); assert d[0] < d[1]
        v = [D(p['t']) + D(o) / 1000 for o in p['O']]; return str(min(v, key=lambda x: abs(x - p['t'])).normalize())
    if k == 'sum':
        a, b = D(p['a']) / 10 ** p['pa'], D(p['b']) / 10 ** p['pb']; return a + b if p['op'] == '+' else a - b
    if k == 'next':
        a, b, c = p['t']; assert b - a == c - b; return F(2 * c - b, p['d'])
    if k == 'alt':
        a, b, c, d, e = p['t']; up, dn = b - a, c - b; assert d - c == up and e - d == dn; return [F(e + up, 100), F(e + up + dn, 100)]
    if k == 'range':
        s = D(p['a']) / 1000 + D(p['b']) / 1000; lo = p['a'] // 1000 + p['b'] // 1000; assert lo < s < lo + 2; return f'{lo} and {lo + 2}'
