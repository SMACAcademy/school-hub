"""Independent answers for the practice questions of c8-05."""
from itertools import product
OPT = ['Always true', 'Sometimes true', 'Never true']
def verdict(v): return OPT[0] if all(v) else OPT[1] if any(v) else OPT[2]
def fill(t, d): return [z for z in range(10) if int(t.replace('z', str(z))) % d == 0]
def matches(n, k, pat):  # does n × k really read as pat, with different letters for different digits?
    s = str(n); p = str(n * k)
    if len(p) != len(pat): return False
    m = {}
    for c, d in list(zip('AB', s)) + list(zip(pat, p)):
        if m.setdefault(c, d) != d: return False
    return len(set(m.values())) == len(m)
def solve(k, p):
    if k == 'csum':
        a = next(a for a in range(0, 500) if sum(range(a, a + p['k'])) == p['s']); return a + p['k'] - 1 if p['big'] else a
    if k == 'cx': return lambda **e: [e['p'] * p['c'] + p['st'] * (j - p['k'] // 2) for j in range(p['k'])][p['i']]
    if k == 'evnum':
        v = [eval(s.replace('×', '*').replace('−', '-')) for s in p['o']]; assert v[0] % 2 == 0 and all(x % 2 for x in v[1:]) and min(v) >= 0; return p['o'][0]
    if k == 'evx':
        ev = [all((a * m + b * n + c) % 2 == 0 for m in range(4) for n in range(4)) for a, b, c in p['o']]; assert ev == [True, False, False, False]; return True
    if k == 'signs':
        a = p['a']; reach = {a[0] + sum(s * x for s, x in zip(q, a[1:])) for q in product((1, -1), repeat=3)}; assert all(g in reach for g in p['good']) and p['bad'] not in reach; return p['bad']
    if k == 'asum': return verdict([(p['a'] * x + p['b'] * y) % p['c'] == 0 for x in range(1, 40) for y in range(1, 40)])
    if k == 'aboth': return verdict([n % p['c'] == 0 for n in range(1, 3000) if n % p['a'] == 0 and n % p['b'] == 0])
    if k == 'aform': return verdict([(p['m'] * a + p['x'] + p['m'] * b + p['y']) % p['d'] == 0 for a in range(12) for b in range(12)])
    if k == 'remform':
        r = {(p['m'] * j + (p['a'] - p['m'] if p['s'] else p['a'])) % p['m'] for j in range(1, 9)}; assert len(r) == 1; return r.pop()
    if k == 'remsum':
        r = {((p['m'] * x + p['a']) + p['t'] * (p['m'] * y + p['b'])) % p['m'] for x in range(5, 9) for y in range(4)}; assert len(r) == 1; return r.pop()
    if k == 'remlin':
        r = {(p['u'] * (p['m'] * x + p['a']) + p['w'] * (p['m'] * y + p['b'])) % p['m'] for x in range(5) for y in range(5)}; assert len(r) == 1; return r.pop()
    if k == 'clue': return next(n for n in range(p['min'], 9999) if all(n % m == r for m, r in p['c']))
    if k == 'droot':
        n = p['n']
        while n > 9: n = sum(map(int, str(n)))
        return n
    if k == 'dform':
        r = {solve('droot', {'n': p['b'] * a + p['c'] * b + p['k']}) for a in range(6) for b in range(6)}; assert len(r) == 1; return r.pop()
    if k == 'pickdiv':
        assert len(p['no']) == 3 and all(v % p['d'] for v in p['no']) and p['y'] % p['d'] == 0; return p['y']
    if k == 'rem': return p['n'] - p['d'] * (p['n'] // p['d'])
    if k == 'miss': return fill(p['t'], p['d'])
    if k == 'miss1': r = fill(p['t'], p['d']); assert len(r) == 1; return r[0]
    if k == 'add2':
        r = [(A, B) for A in range(1, 10) for B in range(10) if A != B and 10 * A + p['u'] + 10 * p['t'] + B == p['s']]; assert len(r) == 1; return r[0]['AB'.index(p['w'])]
    if k == 'cmul':
        r = [n for n in range(10, 100) if matches(n, p['k'], p['pat'])]; assert len(r) == 1, r; return r[0]
