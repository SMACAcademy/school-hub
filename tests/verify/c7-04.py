"""Independent answers for the practice questions of c7-04. Nothing here looks at the JavaScript answer.
Expression answers come back as Python functions of the letters."""
import random, re
class Env(dict):  # a letter that cancelled out of the page's answer may have any value
    def __missing__(self, k):
        if re.fullmatch('[a-z]', k): return 1.37
        raise KeyError(k)
def ev(s, V):  # 3(x+2) or 3*(x+2) → number
    return eval(re.sub(r'(?<=[\da-z)])(?=[a-z(])', '*', s.replace(' ', '')), {'__builtins__': {}}, Env(V))
def date(steps):  # walk on the calendar one day or one week at a time
    n = 0
    for w, k in (('up', -7), ('down', 7), ('left', -1), ('right', 1)):
        for m in re.finditer(r'(one|two)[a-z ]*?' + w, steps): n += k * (1 if m.group(1) == 'one' else 2)
    return n
SHAPES = [[(0, 0), (0, 1), (1, 0), (1, 1)], [(0, 0), (0, 1), (0, 2)], [(0, 0), (1, 0), (2, 0)], [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)], [(y, x) for y in (-1, 0, 1) for x in (-1, 0, 1)]]
def total(i, a): return sum(a + 7 * y + x for y, x in SHAPES[i])
def solve(k, p):
    if k == 'ev': return ev(p['e'], p['V'])
    if k == 'expr': return lambda **v: ev(p['e'], v)
    if k == 'poly': return lambda **v: sum(c * (Env(v)[x] if x else 1) for c, x in p['T'])
    if k == 'write':
        a, b, x, y, f, t = (p.get(q) for q in ('a', 'b', 'x', 'y', 'f', 't'))
        return {'more': lambda **v: v[x] + a, 'less': lambda **v: v[x] - a, 'times': lambda **v: v[x] * a, 'lt': lambda **v: v[x] * a - b, 'mt': lambda **v: b + v[x] * a,
                'two': lambda **v: v[x] * a + v[y] * b, 'rent': lambda **v: v[x] * a + v[y] * b - f * (v[x] + v[y]), 'rect': lambda **v: v[x] + f + v[x] + f}[t]
    if k == 'same':
        x = re.search('[a-z]', p['e']).group(); T = [random.uniform(2, 9) for _ in range(4)]; eq = [all(abs(ev(p['e'], {x: t}) - ev(o, {x: t})) < 1e-6 for t in T) for o in p['o']]
        assert eq == [True, False, False, False], eq; return True
    if k == 'mach':  # search all rules  m·ab + c·a + d·b + s
        R = p['R']; F = [(m, c, d, s) for m in (0, 1) for c in range(5) for d in range(-3, 5) for s in range(-10, 11) if all(m * a * b + c * a + d * b + s == o for a, b, o in R)]
        assert len(F) == 1, F; m, c, d, s = F[0]
        def f(**v): v = Env(v); return m * v['a'] * v['b'] + c * v['a'] + d * v['b'] + s
        return f
    if k == 'pos':
        w = (p['s'] * (p['K'] // len(p['s']) + 1))[p['K'] - 1]; return {'R': 'red', 'Y': 'yellow', 'G': 'green'}[w] if p['s'] == 'RYGY' else w
    if k == 'nth': return lambda n: p['j'] + p['k'] * (n - 1)
    if k == 'grid': return lambda r: p['k'] * (r - 1) + p['j']
    if k in ('row', 'col'):
        n = r = 0
        while True:
            r += 1
            for c in range(1, p['k'] + 1):
                n += 1
                if n == p['K']: return r if k == 'row' else c
    if k == 'step':
        F = p['F']; v = F[0]
        for _ in range(p['K'] - 1): v += F[1] - F[0]
        return v
    if k == 'form': return lambda n: p['F'][0] + (p['F'][2] - p['F'][1]) * (n - 1)
    if k == 'which':
        F = p['F']; v, n = F[0], 1
        while v < p['V']: v += F[1] - F[0]; n += 1
        assert v == p['V']; return n
    if k == 'dg':
        a = p['a']; assert a + (a + 8) == (a + 1) + (a + 7); return a + a + 8
    if k == 'pl': return total(3, p['a'])
    if k == 'co': return total(2, p['a'] - 7)
    if k == 'cell': d = date(p['t']); return lambda **v: v[p['x']] + d
    if k == 'sum': return lambda **v: total(p['i'], v[p['x']])
    if k == 'ipl': return next(a for a in range(1, 40) if total(3, a) == p['s'])
    if k == 'isq': return next(a for a in range(1, 40) if total(0, a) == p['s'])
    if k == 'idg': return next(a for a in range(1, 40) if a + a + 8 == p['s'])
