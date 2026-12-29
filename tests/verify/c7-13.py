"""Independent answers for the practice questions of c7-13. solve(kind, params) must not look at the JavaScript answer."""
from fractions import Fraction as Fr
from statistics import mean, median
def mn(v): return Fr(sum(v), len(v))
def far(v):  # the outlier: the value farthest from the median
    m = median(v); return max(v, key=lambda x: abs(x - m))
def side_text(v):
    a, b = mn(v), Fr(median(v))
    return 'The mean is greater than the median' if a > b else 'The mean is less than the median' if a < b else 'The mean and the median are equal'
STAT = {'max': max, 'min': min, 'total': sum, 'range': lambda v: max(v) - min(v), 'mean': mn, 'median': lambda v: Fr(median(v))}
def true(code, a, b):
    k, w = code
    if k == 'every': return all(x > y for x in a for y in b)
    x, y = STAT[k](a), STAT[k](b); return x > y if w == 'A' else y > x
def solve(k, p):
    if k == 'mean': return float(mn(p['v']))
    if k == 'meanf': return mean([x for x, n in zip(p['v'], p['f']) for _ in range(n)])
    if k == 'tot': return sum([p['m']] * p['n'])
    if k == 'miss': return next(x for x in range(-500, 1000) if mn(p['v'] + [x]) == p['m'])
    if k == 'join': return next(x for x in range(-500, 2000) if mn([p['m']] * p['n'] + [x]) == p['m2'])
    if k == 'blank': return mean([x for x in p['v'] if x is not None])
    if k == 'gap': return mean([x for x in p['a'] if x is not None]) - mean([x for x in p['b'] if x is not None])
    if k == 'med': return median(p['v'])
    if k == 'medx':
        i = p['s'].index(None); hits = [x for x in range(p['s'][i - 1], p['s'][i + 1] + 1) if median(p['s'][:i] + [x] + p['s'][i + 1:]) == p['M']]
        assert len(hits) == 1; return hits[0]
    if k == 'dp': return {'range': max(p['v']) - min(p['v']), 'count': len(p['v']), 'above': sum(x > p['k'] for x in p['v'])}[p['ask']]
    if k == 'odd1': return far(p['v'])
    if k == 'side': return side_text(p['v'])
    if k == 'drop': v = list(p['v']); v.remove(far(v)); return mean(v)
    if k == 'bd': return abs(p['a'][p['i']] - p['b'][p['i']])
    if k == 'bc': return sum(x > y for x, y in zip(p['a'], p['b']))
    if k == 'bt': return sum(p['b'])
    if k == 'bm': return mean(p['a']) - mean(p['b'])
    if k == 'val': return p['s'] * p['u']
    if k == 'units': return p['v'] / p['s']
    if k == 'fit': return '1 unit = ' + str(min(s for s in p['o'] if s * p['N'] >= p['v']))
    if k == 'zoom': return Fr(p['a'] - p['s'], p['b'] - p['s'])
    if k == 'claim':
        ok = [true(s, p['a'], p['b']) for s in p['s']]; assert ok[0] and not any(ok[1:]); return True
