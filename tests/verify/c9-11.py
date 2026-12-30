"""Class 9 chapter 11, The World of Algorithms: every answer worked out again by running the recipe itself, step by step."""
from math import gcd, isqrt, lcm


def digits(a, b):
    return list(zip(str(a).zfill(9)[::-1], str(b).zfill(9)[::-1]))[:max(len(str(a)), len(str(b)))]


def add(a, b, step5=True):  # the digit recipe → (value, carries)
    c, out, cs = 0, '', []
    for x, y in digits(a, b):
        s = int(x) + int(y) + c
        out, c = str(s % 10) + out, int(s >= 10); cs.append(c)
    if step5 and c: out = '1' + out
    return int(out), cs


def divisors(n): return [j for j in range(1, n + 1) if n % j == 0]


def by_subtracting(m, n):
    k = 0
    while True:
        if m < n: m, n = n, m
        if n == 0: return m, k
        m, n, k = n, m - n, k + 1


def by_dividing(m, n):
    k = 0
    while True:
        if m < n: m, n = n, m
        if n == 0: return m, k
        m, n, k = n, m % n, k + 1


def value(pairs):
    v = 1
    for p, e in pairs:
        assert len(divisors(p)) == 2
        v *= p ** e
    return v


def solve(k, p):
    if k == 'ncarry':
        v, cs = add(p['a'], p['b']); assert v == p['a'] + p['b']; return sum(cs)
    if k == 'nofive': return add(p['a'], p['b'], False)[0]
    if k == 'dots': return (p['a'] + p['b']) // p['m']
    if k == 'cols': return len(digits(p['a'], p['b'])) * p['m']
    if k == 'divs': return divisors(p['n'])
    if k == 'common': return [j for j in divisors(p['m']) if j in divisors(p['n'])]
    if k == 'ndivs': return len(divisors(p['n']))
    if k == 'checks':
        n, j = p['n'], 0
        while (j + 1) * (j + 1) <= n: j += 1
        assert {x for i in range(1, j + 1) if n % i == 0 for x in (i, n // i)} == set(divisors(n)) and j == isqrt(n)
        return j
    if k == 'diff':
        A, B = (p['a'], p['b']) if p['w'] == 1 else (p['b'], p['a']); assert A == sorted(set(A)) and B == sorted(set(B))
        return [x for x in A if x not in B]
    if k == 'moves':
        A, B, i, j, c = p['a'], p['b'], 0, 0, 0
        while i < len(A) or j < len(B):
            c += 1
            if j == len(B) or (i < len(A) and A[i] < B[j]): i += 1
            elif i == len(A) or B[j] < A[i]: j += 1
            else: i, j = i + 1, j + 1
        return c
    if k == 'scan': return [len(range(p['m'])) + len(range(p['n'])), max(p['m'], p['n']), min(p['m'], p['n'])][p['w']]
    if k == 'back':
        c = 0
        for j in range(min(p['m'], p['n']), 0, -1):
            c += 1
            if p['m'] % j == 0 and p['n'] % j == 0: return c
    if k == 'grow': return round(10 ** p['e'] / 10 ** p['d'])
    if k == 'substep':
        v = p['m'] - p['n']; assert gcd(p['m'], p['n']) == gcd(p['n'], v); return v
    if k == 'subcount':
        g, c = by_subtracting(p['m'], p['n']); assert g == gcd(p['m'], p['n']); return c
    if k == 'mod': return p['m'] - p['n'] * (p['m'] // p['n'])
    if k == 'modstep':
        r = p['m'] % p['n']; assert p['m'] > p['n'] and gcd(p['m'], p['n']) == gcd(p['n'], r); return [p['n'], r]
    if k == 'modcount':
        g, c = by_dividing(p['m'], p['n']); assert g == gcd(p['m'], p['n']); return c
    if k == 'gcd':
        g = max(j for j in range(1, min(p['m'], p['n']) + 1) if p['m'] % j == 0 and p['n'] % j == 0)
        assert g == by_subtracting(p['m'], p['n'])[0] == by_dividing(p['m'], p['n'])[0]; return g
    if k == 'psum': return sum(divisors(p['n']))
    if k == 'pcount': return len(divisors(p['n']))
    if k == 'pstep': return sum(j for j in range(1, p['k'] + 1) if j % p['t'] == 0)
    if k in ('rev', 'dsum'):
        n, s = p['n'], 0
        while n: s, n = (10 * s if k == 'rev' else s) + n % 10, n // 10
        return s
    if k == 'hail':
        n, c = p['n'], 0
        while n != 1: n, c = (n // 2 if n % 2 == 0 else 3 * n + 1), c + 1
        return c
    if k == 'unfact': return value(p['f'])
    if k == 'pdiv': return [d for d in divisors(p['n']) if len(divisors(d)) == 2]
    if k == 'fgcd': return gcd(value(p['f']), value(p['h']))
    if k == 'flcm': return lcm(value(p['f']), value(p['h']))
