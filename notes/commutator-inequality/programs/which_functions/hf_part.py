"""One function, one size: maximize |[f(a),x]| / f(|[a,x]|) for a >= 0, x = x*, |x| = 1. Best case rounded and recomputed with 40 digits."""
import sys, math, time, torch, mpmath as mp
kind, n, m, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
torch.set_num_threads(2); torch.manual_seed(seed); dt = torch.float64
if kind == 'exp': f = lambda t: -torch.expm1(-t); g = lambda t: 1-mp.exp(-t)
else:
    k = int(kind); f = lambda t: t/(1+t**k)**(1/k); g = lambda t: t/(1+t**k)**(mp.mpf(1)/k)
nrm = lambda h: torch.linalg.eigvalsh(h).abs().amax(-1)
def mats(pa, px, ls):
    B = torch.complex(pa[..., 0], pa[..., 1]); a = B @ B.conj().transpose(-1, -2)
    a = a/torch.linalg.eigvalsh(a).amax(-1)[:, None, None]*torch.exp(ls)[:, None, None]
    re, im = px[..., 0], px[..., 1]; x = torch.complex(re+re.transpose(-1,-2), im-im.transpose(-1,-2))/2
    return a, x/nrm(x)[:, None, None]
def ratio(P):
    a, x = mats(*P); w, V = torch.linalg.eigh(a); fa = (V*f(w.clamp_min(0))[:, None, :]) @ V.conj().transpose(-1, -2)
    c = lambda q: 1j*(q @ x - x @ q); N = nrm(c(a)); r = nrm(c(fa))/f(N)
    return torch.where(N > 1e-2, r, torch.zeros_like(r)), a, x
P = [torch.randn(m, n, n, 2, dtype=dt), torch.randn(m, n, n, 2, dtype=dt), torch.rand(m, dtype=dt)*5-1.5]
if len(sys.argv) > 5:                                    # starts near the counterexample for k = 12 (FOR_WHICH_FUNCTIONS.md, Section 3), filled up with small entries for n > 4
    import numpy as np
    L = np.array([[.941,0,0,0],[-.084-.209j,.295,0,0],[.133+.279j,.187-.038j,.277,0],[.013+.01j,.135-.588j,-.558-.545j,.064]])
    U = np.array([[.076,-.047+.062j,.182-.227j,-.396+.282j],[0,.658,.453-.301j,.069-.257j],[0,0,-.283,-.127-.146j],[0,0,0,.075]])
    X = U + U.conj().T - np.diag(np.diag(U)); two = lambda M: torch.tensor(np.pad(np.stack([M.real, M.imag], -1), ((0, n-4), (0, n-4), (0, 0))), dtype=dt)
    s0 = torch.exp(torch.rand(m, dtype=dt)*4-6)[:, None, None, None]
    P[0], P[1] = two(L)[None] + s0*P[0], two(X)[None] + s0*P[1]; P[2] = torch.rand(m, dtype=dt)*2.5-0.8
P = [v.requires_grad_(True) for v in P]; opt = torch.optim.Adam(P, lr=0.03); best, keep, t0, it = 0., None, time.time(), 0
while time.time()-t0 < 42:
    it += 1
    if it == 500:
        for q in opt.param_groups: q['lr'] = 0.004
    r, a, x = ratio(P); r = torch.nan_to_num(r); j = r.argmax().item()
    if r[j].item() > best: best, keep = r[j].item(), (a[j].detach().clone(), x[j].detach().clone(), P[0][j].detach().clone(), P[2][j].item())
    opt.zero_grad(); (-torch.log(r[r > 0]).sum()).backward()
    for v in P: v.grad = torch.nan_to_num(v.grad).clamp(-5, 5)
    opt.step()
print(('seeded ' if len(sys.argv) > 5 else '')+'f=%s n=%d starts=%d steps=%d best %.9f' % (kind, n, m, it, best), flush=True)
if best > 1.00001:
    mp.mp.dps = 40; a, x = keep[0], keep[1]
    L = torch.linalg.cholesky(a + 1e-9*torch.eye(n, dtype=torch.complex128))
    R = lambda z: mp.mpc(round(z.real.item(), 3), round(z.imag.item(), 3))
    Lm = mp.matrix(n, n); X = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            Lm[i, j] = R(L[i, j]) if j <= i else mp.mpc(0)
            X[i, j] = R(x[i, j]) if j > i else (mp.mpc(round(x[i, i].real.item(), 3)) if i == j else mp.conj(R(x[j, i])))
    A = Lm*Lm.H; op = lambda M: max(abs(e) for e in mp.eigh(M)[0])
    w, V = mp.eighe(A); FA = V*mp.diag([g(max(e, mp.mpf(0))) for e in w])*V.H
    nx, N, M = (max(abs(e) for e in mp.eighe(Q)[0]) for Q in (X, mp.mpc(0, 1)*(A*X-X*A), mp.mpc(0, 1)*(FA*X-X*FA)))
    print('  40 digits, entries rounded to 3 decimals: |x|=%s |[a,x]|=%s |[f(a),x]|=%s |x|f(N/|x|)=%s ratio %s' % tuple(mp.nstr(q, 12) for q in (nx, N, M, nx*g(N/nx), M/(nx*g(N/nx)))))
    if n <= 4: print('  L =', [[str(mp.nstr(Lm[i, j], 5)) for j in range(i+1)] for i in range(n)]); print('  x =', [[str(mp.nstr(X[i, j], 5)) for j in range(i, n)] for i in range(n)])
