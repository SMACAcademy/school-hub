"""Independent answers for the practice questions of c7-02. Nothing here looks at the JavaScript answer."""
import re
from fractions import Fraction
def ev(s):  # exact value: every whole number becomes a Fraction, Python knows brackets and the order of operations
    v = eval(re.sub(r'\d+', lambda m: f'Fraction({m.group()})', s), {'Fraction': Fraction}); return float(v)
def terms(s):  # cut in front of every + and − that is outside brackets
    out, cur, d = [], '', 0
    for ch in s:
        d += (ch == '(') - (ch == ')')
        if ch in '+-' and d == 0 and cur: out.append(cur); cur = ''
        cur += ch
    return [t.lstrip('+') for t in out + [cur]]
def solve(k, p):
    if k == 'ev': return ev(p['s'])
    if k == 'cmp': a, b = ev(p['L']), ev(p['R']); return '<' if a < b else '>' if a > b else '='
    if k == 'nterm': return len(terms(p['s']))
    if k == 'tlist': return ''.join(terms(p['s'])).replace('*', '×').replace('/', '÷')
    if k == 'tvals': return [ev(t) for t in terms(p['s'])]
    if k == 'open':
        assert ev(p['s']) == ev(p['right']) and all(ev(w) != ev(p['s']) for w in p['wrong']) and len(p['wrong']) == 3; return True
    if k == 'near': return p['n'] - (p['n'] - p['d'])
    if k == 'fill': return p['c'] - (p['a'] - p['b'])
    if k == 'blank':
        c, a, b, m = p['c'], p['a'], p['b'], p['m']  # try numbers until both sides agree
        f = [lambda x: c * (a + m * b) == c * a + m * c * x, lambda x: (a + m * b) * c == a * c + m * b * x, lambda x: c * (x + m * b) == c * a + m * c * b][p['v']]
        return next(x for x in range(200) if f(x))
    if k == 'st0':
        n, x, y = p['n'], p['x'], p['y']; return {'tip': f'{n}×{x}+{y}', 'change': f'{n}-({x}+{y})', 'both': f'{n}×({x}+{y})'}[p['t']]
    if k == 'tip': return sum([p['x']] * p['n']) + p['y']
    if k == 'tick': return sum([p['x']] * p['a'] + [p['y']] * p['c'])
    if k == 'grp': return p['N'] % p['k']
    if k == 'save':
        s = 0
        for _ in range(p['w']): s += p['e'] - p['a'] - p['b']
        return s
    if k == 'win': return sum([p['b']] + [p['gap'], p['w']] * p['g'] + [p['gap'], p['b']])
    if k == 'snail':
        h = day = 0
        while True:
            day += 1; h += p['up']
            if h >= p['h']: return day
            h -= p['dn']
