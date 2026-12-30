"""Independent answers for c9-07: every probability by listing the whole sample space, with exact fractions."""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
def P(space, ok): s = list(space); return F(sum(1 for x in s if ok(x)), len(s))
def isp(n): return n > 1 and all(n % d for d in range(2, n))
def bag(c): return [i for i, k in enumerate(c) for _ in range(k)]
def solve(k, p):
    if k == 'word':
        q = P(range(p['n']), lambda x: x < p['a']); return 'Impossible' if q == 0 else 'Certain' if q == 1 else 'Even chance' if q == F(1, 2) else 'Less likely' if q < F(1, 2) else 'More likely'
    if k == 'not': return P(range(p['b']), lambda x: x >= p['a'])
    if k == 'third': return P(range(100), lambda x: x >= p['x'] + p['y'])
    if k == 'rel': return P(range(p['n']), lambda x: x < p['k'])
    if k == 'expect': return sum(1 for t in range(p['n']) if t % p['b'] < p['a'])
    if k == 'gap': return abs(F(p['k'], p['n']) - F(p['a'], p['b']))
    if k == 'est': v = F(p['k'], p['n']) * p['N']; assert v.denominator == 1; return v
    if k == 'est2': v = F(p['c'][p['a']] + p['c'][p['b']], sum(p['c'])) * p['N']; assert v.denominator == 1; return v
    if k == 'letter': return P(p['w'], lambda c: c == p['c'])
    if k == 'bag': return P(bag(p['c']), lambda x: x == p['i'])
    if k == 'card': return P(range(1, p['n'] + 1), {'even': lambda x: x % 2 == 0, 'prime': isp, 'mult': lambda x: x % p['m'] == 0, 'more': lambda x: x > p['m'], 'square': lambda x: x in {i * i for i in range(1, 7)}}[p['t']])
    if k == 'card2': q = P(range(1, p['n'] + 1), lambda x: x % p['a'] == 0 or x % p['b'] == 0); return q if p['t'] == 'or' else 1 - q
    if k == 'sector': return P(range(1, p['n'] + 1), {'odd': lambda x: x % 2 == 1, 'more': lambda x: x > p['m'], 'less': lambda x: x < p['m'], 'mult': lambda x: x % p['m'] == 0}[p['t']])
    if k == 'angle': return P(range(360), (lambda d: d < p['a']) if p['t'] == 'red' else (lambda d: d >= p['a'] + p['b']))
    if k == 'rect': q = P(product(range(p['W']), range(p['H'])), lambda c: c[0] < p['w'] and c[1] < p['h']); return q if p['t'] == 'in' else 1 - q
    if k == 'pairs': return len(set(product(range(p['a']), range(p['b']))))
    if k == 'size' and 'c' in p: return sum(1 for _ in product(*([range(2)] * p['c'] + [range(6)] * p['d'] + ([range(p['k'])] if p['k'] else []))))
    if k == 'size': return next(N for N in range(p['X'], p['X'] * 100) if F(p['k'], p['n']) * N == p['X'])
    if k == 'draws': r = range(p['n']); return sum(1 for _ in (product(r, repeat=2) if p['t'] == 'back' else permutations(r, 2 if p['t'] == 'out' else 3)))
    if k == 'dice':
        v = p['v']; return P(product(range(1, 7), repeat=2), {'sum': lambda s: sum(s) == v, 'ge': lambda s: sum(s) >= v, 'lt': lambda s: sum(s) < v, 'mul': lambda s: sum(s) % v == 0, 'dif': lambda s: abs(s[0] - s[1]) == v, 'one': lambda s: v in s, 'odd': lambda s: s[0] * s[1] % 2 == 1, 'max': lambda s: max(s) == v, 'prime': lambda s: isp(sum(s)) and sum(s) > v, 'first': lambda s: s[0] > s[1]}[p['t']])
    if k == 'coins': return P(product('HT', repeat=p['n']), lambda s: s.count('H') == p['k'] if p['t'] == 'ex' else s.count('H') >= p['k'])
    if k == 'back': return P(product(bag(p['c']), repeat=2), {'same': lambda s: s[0] == s[1], 'dif': lambda s: s[0] != s[1], 'rb': lambda s: s == (0, 1)}[p['t']])
    if k == 'quiz': return P(product(range(p['o']), repeat=p['n']), lambda s: s.count(0) >= 1 if p['t'] == 'al' else s.count(0) == p['k'])
    if k in ('second', 'path', 'two'):
        b = bag(p['v'] if k != 'two' else p['w']); S = [(b[i], b[j]) for i, j in permutations(range(len(b)), 2)]
        if k == 'second': return P([s for s in S if s[0] == p['i']], lambda s: s[1] == p['j'])
        if k == 'path': return P(S, lambda s: s == (p['i'], p['j']))
        return P(S, lambda s: (s[0] == s[1]) == (p['t'] == 'same'))
