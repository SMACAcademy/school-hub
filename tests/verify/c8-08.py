"""Independent answers for the practice questions of c8-08, with exact fractions."""
from fractions import Fraction as F
def fx(v): return F(str(v))
def num(v): v = round(float(v), 2); return str(int(v)) if v == int(v) else str(v)
def chain(a, ch):
    a = fx(a)
    for c in ch: a += a * fx(c) / 100
    return a
def solve(k, p):
    if k == 'f2p': return float(F(p['a'] * 100, p['b']))
    if k == 'p2f': return float(F(p['p'], 100))
    if k == 'of': return float(fx(p['p']) * p['A'] / 100)
    if k == 'whole': return float(fx(p['v']) / p['p'] * p['q'])
    if k == 'orig': return float(fx(p['v']) / (1 + F(p['c'], 100)))
    if k == 'cmpof':
        x, y = p['p'] * p['A'], p['q'] * p['B']
        return f"{p['p']}% of {p['A']}" if x > y else f"{p['q']}% of {p['B']}" if y > x else 'They are equal'
    if k == 'score':
        v = [F(g, t) for g, t in zip(p['G'], p['T'])]; assert v.count(max(v)) == 1
        return p['S'][v.index(max(v))]
    if k == 'chg': return float(abs(F(p['n'] - p['o'], p['o'])) * 100)
    if k == 'undo':
        end = 100 + (fx(p['c']) if p['up'] else -fx(p['c'])); return float(abs(100 - end) / end * 100)
    if k == 'mult': return float(chain(p['A'], p['ch']))
    if k == 'mkdn':
        r = chain(chain(100, [p['m']]), [-p['d']]) - 100
        return 'No profit and no loss' if r == 0 else f"A {'profit' if r > 0 else 'loss'} of {num(abs(r))}%"
    if k == 'si': i = F(p['P'] * p['r'] * p['t'], 100); return float(i + p['P'] if p['tot'] else i)
    if k == 'gap': return float(chain(p['P'], [p['r']] * p['t']) - p['P'] - F(p['P'] * p['r'] * p['t'], 100))
    if k == 'over': return float(abs(chain(100, [p['a'], p['b']]) - 100))
    if k == 'updn':
        r = chain(100, [p['x'], p['y']]) - 100
        return 'exactly the same' if r == 0 else f"{num(abs(r))}% {'more' if r > 0 else 'less'}"
