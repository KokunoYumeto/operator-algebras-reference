"""Theorem C with random and optimized matrices: sum_{j<=m} s_j(f(a)x-xf(b)) <= sum_{j<=m} f(s_j(ax-xb)), ||x||<=1.
Part (a): f = log(1+t), t^r. Part (b): f = t/(q+t) with q >= ||ax-xb||. Prints the largest quotient found for each case.
Claude Opus 5.6 at effort max, 29 December 2026. usage: sums_of_singular_values.py SEED SECONDS"""
import sys, time
import numpy as np
rng = np.random.default_rng(int(sys.argv[1])); LIMIT = float(sys.argv[2]); t0 = time.time()
def her(n, scale):
    g = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); k = rng.integers(1, n + 1)
    g[:, k:] = 0
    return g
def fun(a, f):
    w, v = np.linalg.eigh(a); return (v * f(np.maximum(w, 0))) @ v.conj().T
def quot(ga, gb, gx, kind, par):
    a, b = ga @ ga.conj().T, gb @ gb.conj().T; x = gx / np.linalg.norm(gx, 2)
    y = a @ x - x @ b; s = np.linalg.svd(y, compute_uv=False)
    if s[0] < 1e-9: return 0
    if kind == 'log': f = lambda t: np.log1p(t)
    elif kind == 'pow': f = lambda t: t ** par
    else:
        q = s[0] * par; f = lambda t: t / (q + t)          # par >= 1 is part (b); par < 1 is the open case
    z = fun(a, f) @ x - x @ fun(b, f); l = np.cumsum(np.linalg.svd(z, compute_uv=False)); r = np.cumsum(f(s))
    return float(np.max(l / r))
best = {}
cases = [('log', 0)] + [('pow', r) for r in (.2, .5, .8)] + [('res', q) for q in (1., 1.5, 3., .5, .1, .01)]
while time.time() - t0 < LIMIT:
    kind, par = cases[rng.integers(len(cases))]; n = int(rng.integers(2, 6)); sc = 10 ** rng.uniform(-1.5, 1.5)
    ga, gb, gx = her(n, 1) * sc, her(n, 1) * sc, her(n, 1)
    if rng.random() < .5: gb = ga.copy()
    q = quot(ga, gb, gx, kind, par); step = .3
    for _ in range(400):
        d = [step * (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) for _ in range(3)]
        c = (ga + sc * d[0], gb + sc * d[1], gx + d[2]); q2 = quot(*c, kind, par)
        if q2 > q: (ga, gb, gx), q = c, q2; step *= 1.15
        else: step *= .96
        if step < 1e-7: break
    k = (kind, par); m, cnt = best.get(k, (0, 0)); best[k] = (max(m, q), cnt + 1)
for k in cases: print(k, 'largest quotient %.9f' % best.get(k, (0, 0))[0], 'starts', best.get(k, (0, 0))[1])
