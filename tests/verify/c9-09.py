"""Independent answers for the practice questions of c9-09. Claims about numbers are settled by brute force up to a limit."""
from math import isqrt
N = 4000
nf = [0] * (N + 1)
for d in range(1, N + 1):
    for m in range(d, N + 1, d): nf[m] += 1
def prime(n): return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))
def fits(d, n):
    k = d[0]
    if k == 'm': return n % d[1] == 0
    if k == 'b': return n % d[1] == 0 and n % d[2] == 0
    if k == 'odd': return n & 1 == 1
    if k == 'sq': return isqrt(n) ** 2 == n
    if k == 'of': return nf[n] % 2 == 1
    if k == 'f2': return nf[n] == 2
    if k == 'f3': return nf[n] == 3
    if k == 'f4': return nf[n] == 4
    if k == 'p2': return any(q * q == n and prime(q) for q in range(2, isqrt(n) + 1))
    if k == 'pr': return prime(n)
    if k == 'd0': return str(n)[-1] == '0'
    if k == 'd5': return str(n)[-1] == '5'
    if k == 'ds': return sum(map(int, str(n))) % 9 == 0
def implies(X, Y): return all(fits(Y, n) for n in range(1, N + 1) if fits(X, n))
def both(a, b, top): return [n for n in range(1, top + 1) if n % a == 0 and n % b == 0]
def solve(k, p):
    if k in ('conv', 'same'):
        s, it, x, y = p['f'][:4]
        return f'If {s} {y}, then {it} {x}.' if k == 'conv' else f'{s[0].upper() + s[1:]} {y} when {it} {x}.'
    if k == 'ver': return {(1, 0): 'Only the statement is true', (0, 1): 'Only its converse is true', (1, 1): 'Both are true', (0, 0): 'Both are false'}[(int(implies(p['X'], p['Y'])), int(implies(p['Y'], p['X'])))]
    if k == 'cex':
        g = [n for n in p['o'] if fits(p['X'], n) and not fits(p['Y'], n)]; assert len(g) == 1; return str(g[0])
    if k == 'small': return next(n for n in range(1, N) if fits(p['X'], n) and not fits(p['Y'], n))
    if k == 'count': return sum(fits(p['X'], n) and not fits(p['Y'], n) for n in range(1, p['M'] + 1))
    if k == 'pf': return next(n for n in range(1, 99) if not prime(p['a'] * n * n + p['b'] * n + p['c']))
    if k == 'nf': return nf[p['n']]
    if k == 'odd':
        g = [n for n in p['o'] if nf[n] % 2]; assert len(g) == 1; return str(g[0])
    if k == 'cnt': return sum(nf[n] % 2 for n in range(p['a'], p['b'] + 1))
    if k == 'tri': s = p['s']; return 'Yes' if any(2 * v * v == sum(w * w for w in s) for v in s) else 'No'
    if k == 'ang': c = (p['x'] ** 2 + p['y'] ** 2 - p['z'] ** 2) / (2 * p['x'] * p['y']); return 'exactly 90°' if c == 0 else 'less than 90°' if c > 0 else 'more than 90°'   # sign of the cosine
    if k == 'hyp': return next(c for c in range(1, 999) if c * c == p['a'] ** 2 + p['b'] ** 2)
    if k == 'leg': return next(b for b in range(1, 999) if b * b + p['a'] ** 2 == p['c'] ** 2)
    if k == 'lcm': c = both(p['a'], p['b'], 400); return max(d for d in range(1, 400) if all(n % d == 0 for n in c))
    if k == 'en': return 'Yes' if all(n % p['c'] == 0 for n in both(p['a'], p['b'], N)) else 'No'
    if k == 'pairs':
        g = [o for o in p['o'] if all(n % p['c'] == 0 for n in both(o[0], o[1], N))]; assert len(g) == 1; return f'{g[0][0]} and {g[0][1]}'
