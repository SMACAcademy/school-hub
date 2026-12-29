"""Independent answers for the practice questions of c7-11. solve(kind, params) must not look at the JavaScript answer.
Everything is found by plain searching with remainders, not with gcd or lcm formulas."""
def divs(n): return [d for d in range(1, n + 1) if n % d == 0]
def hcf(V): return max(d for d in range(1, min(V) + 1) if all(v % d == 0 for v in V))
def lcm(V):
    m = max(V)
    while any(m % v for v in V): m += max(V)
    return m
def prime(p): return p > 1 and all(p % d for d in range(2, p))
def pf(n):
    out = []
    while n > 1:
        p = next(d for d in range(2, n + 1) if n % d == 0); assert prime(p); out.append(p); n //= p
    return out
def solve(k, p):
    if k == 'pf': return pf(p['n'])
    if k == 'fac': return divs(p['n'])
    if k == 'co': return next(m for m in range(1, p['n'] + 1) if m * p['f'] == p['n'])
    if k == 'notf': assert all(p['n'] % g == 0 for g in p['good']) and p['n'] % p['bad']; return p['bad']
    if k == 'hcf': return hcf(p['V'])
    if k in ('lcm', 'meet'): return lcm(p['V'])
    if k == 'cut':
        g = max(d for d in range(1, p['A'] + 1) if p['A'] % d == 0 and p['B'] % d == 0)
        if not p['more']: return g
        if p['t'] == 1: return p['A'] * p['B'] // (g * g)      # tiles by area
        return len(range(0, p['A'], g)) + len(range(0, p['B'], g))
    if k == 'hcfx': g = {n: hcf([p['a'] * n, p['b'] * n]) for n in (1, 2, 3, 7)}; assert all(g[n] == g[1] * n for n in g); return lambda **e: g[1] * e[p['c']]
    if k == 'lcmx': g = {n: lcm([p['a'] * n, p['b'] * n]) for n in (1, 2, 3, 7)}; assert all(g[n] == g[1] * n for n in g); return lambda **e: g[1] * e[p['c']]
    if k == 'scale': return sum([p['g']] * p['k'])
    if k == 'relL': return p['P'] // p['g'] if p['P'] % p['g'] == 0 else None
    if k == 'relO':
        r = [b for b in range(1, p['L'] + 1) if p['L'] % b == 0 and hcf([p['A'], b]) == p['g'] and lcm([p['A'], b]) == p['L']]; assert len(r) == 1; return r[0]
    if k == 'two':
        D = divs(p['L']); r = [(a, b) for a in D for b in D if a < b and b % a and hcf([a, b]) == p['G'] and lcm([a, b]) == p['L']]; assert len(r) == 1, r; return list(r[0])
