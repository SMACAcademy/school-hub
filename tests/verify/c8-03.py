"""Independent answers for the practice questions of c8-03. solve(kind, params) must not look at the JavaScript answer."""
ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
def unroman(s):
    v = [ROMAN[c] for c in s]
    return sum(-a if i + 1 < len(v) and a < v[i + 1] else a for i, a in enumerate(v))
def landmarks(b, n):
    L = [1]
    while L[-1] * b <= n: L.append(L[-1] * b)
    return L[::-1]
def greedy(n, L):
    out = []
    for m in L: out.append(n // m); n -= out[-1] * m
    return out
def value(c, b): return sum(k * b ** e for e, k in enumerate(c))  # c: ones first
def gumulgal(n):
    w = []
    while n >= 2: w.append('ukasar'); n -= 2
    return '-'.join(w + ['urapon'] * n)
def solve(k, p):
    if k == 'gname': return sum({'ukasar': 2, 'urapon': 1}[w] for w in p['w'])
    if k == 'gcount': return sum(greedy(p['n'], [p['g'], 1]))
    if k == 'gop':
        v = p['a'] + p['b'] if p['s'] else p['a'] - p['b']
        assert [x for x in p['O'] if x == v] == [v]; return gumulgal(v)
    if k == 'rread': return unroman(p['s'])
    if k == 'rwrite':
        ok = [s for s in p['O'] if unroman(s) == p['n']]
        assert len(ok) == 1, ok
        assert not any(c * 4 in ok[0] for c in 'IXC'); return ok[0]
    if k == 'radd': return unroman(p['s']) + unroman(p['t'])
    if k in ('eread',): return value(p['c'], 10)
    if k == 'ecount': return sum(greedy(p['n'], landmarks(10, p['n'])))
    if k == 'ewhich':
        assert p['O'].count(p['n']) == 1 and p['O'][0] == p['n']; return True
    if k == 'land':
        v = 1
        for _ in range(p['e']): v *= p['b']
        return v
    if k == 'howmany':
        L = landmarks(p['b'], p['n']); return greedy(p['n'], L)[L.index(p['b'] ** p['e'])]
    if k == 'shapes': return value(p['c'], p['b'])
    if k == 'trade': return list(divmod(p['n'], p['b']))
    if k == 'eadd': return value(p['a'], 10) + value(p['b'], 10)
    if k == 'badd': return greedy(p['a'] + p['b'], [125, 25, 5, 1])
    if k == 'signs':
        v = 10 ** p['a'] * 10 ** p['b']
        assert 10 ** p['O'][0] == v and len(set(p['O'])) == len(p['O']); return True
    if k == 'eten': return value([0] * p['m'] + p['c'], 10)
    if k == 'which': return next(e for e in range(1, 20) if p['b'] ** e == p['x'] * p['y'])
    if k == 'bten': return value([0] + p['c'], p['b'])
    if k == 'cun': return 10 * p['t'] + p['u']
    if k == 'two60':
        v = 0
        for d in p['d']: v = v * 60 + d
        return v
    if k == 'to60': return greedy(p['n'], [3600, 60, 1][3 - p['k']:])
    if k == 'may': return sum(d * w for d, w in zip(p['d'][::-1], [1, 20, 360, 7200]))
    if k == 'rod':
        assert all(s == ('h' if i % 2 else 'z') for i, (_, s) in enumerate(p['d'][::-1]))
        return value([d for d, _ in p['d'][::-1]], 10)
    if k == 'from': return int(p['t'], p['b'])
    if k == 'to':
        n, s = p['n'], ''
        while n: s = str(n % p['b']) + s; n //= p['b']
        return int(s)
    raise KeyError(k)
