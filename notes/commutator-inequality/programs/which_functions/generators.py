"""Infinitesimal test (Proposition 2.3 with another generator -G): for a >= 0, x = x*, |x| = 1, c = i[x,a], cv = Nv with N = |c|, is
<i[x,G(a)]v,v> >= G(N)?  Minimize the quotient.  G = t^p, or G for f(t) = 1-exp(-t), from G(t) = e^t G(1-e^(-t)).
Claude Opus 5.6 at effort max, 1 January 2027."""
import sys, time, torch, numpy as np, sympy as sp
kind, n, m, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
torch.set_num_threads(2); torch.manual_seed(seed); dt = torch.float64
# coefficients of G for 1-exp(-t) from t^2 on, calculated with sympy from G(1-exp(-t)) = exp(-t) G(t)
R = sp.Rational; cs = [R(1,2), R(1,12), R(1,48), R(1,180), R(11,8640), R(1,6720), R(-11,241920), R(-29,1451520), R(493,43545600)]
co = [float(a) for a in cs]
def Gexp(s):
    acc = torch.zeros_like(s)
    for _ in range(70): acc = acc + s; s = -torch.expm1(-s)
    return torch.exp(acc)*sum(a*s**(j+2) for j, a in enumerate(co))
g = Gexp if kind == 'exp' else (lambda s: s**float(kind))
def parts(P):
    B = torch.complex(P[0][..., 0], P[0][..., 1]); a = B @ B.conj().transpose(-1, -2)
    a = a/torch.linalg.eigvalsh(a).amax(-1)[:, None, None]*torch.exp(P[2])[:, None, None]
    re, im = P[1][..., 0], P[1][..., 1]; x = torch.complex(re+re.transpose(-1,-2), im-im.transpose(-1,-2))/2
    x = x/torch.linalg.eigvalsh(x).abs().amax(-1)[:, None, None]
    return a, x
def q(a, x):
    c = 1j*(x @ a - a @ x); e, W = torch.linalg.eigh(c); s = torch.where(e[:, -1] >= -e[:, 0], 1., -1.)
    N = torch.maximum(e[:, -1], -e[:, 0]); v = torch.where((s > 0)[:, None], W[:, :, -1], W[:, :, 0])
    w, V = torch.linalg.eigh(a); Ga = (V*g(w.clamp_min(0))[:, None, :]) @ V.conj().transpose(-1, -2)
    C = 1j*(x @ Ga - Ga @ x); val = torch.einsum('bi,bij,bj->b', v.conj(), C, v).real*s/g(N)
    return torch.where(N > 1e-3, val, torch.full_like(val, 9.))
P = [torch.randn(m, n, n, 2, dtype=dt), torch.randn(m, n, n, 2, dtype=dt), torch.rand(m, dtype=dt)*3.5-1.5]
if len(sys.argv) > 5:                                    # starts near the counterexample for t/(1+t^12)^(1/12) in NOTE.md, part 2
    L = np.array([[.941,0,0,0],[-.084-.209j,.295,0,0],[.133+.279j,.187-.038j,.277,0],[.013+.01j,.135-.588j,-.558-.545j,.064]])
    U = np.array([[.076,-.047+.062j,.182-.227j,-.396+.282j],[0,.658,.453-.301j,.069-.257j],[0,0,-.283,-.127-.146j],[0,0,0,.075]])
    X = U + U.conj().T - np.diag(np.diag(U)); w0, V0 = np.linalg.eigh(L @ L.conj().T); two = lambda M: torch.tensor(np.stack([M.real, M.imag], -1), dtype=dt)
    # the flow f_h(t) = t/(1+12h t^12)^(1/12) of that example: the inequality fails somewhere on the way from h = 0 to h = 1/12
    Bs = [V0*np.sqrt(w0/(1+12*h*w0**12)**(1/12)) for h in np.linspace(0, 1/12, 9)]
    if kind != 'exp':
        k = float(kind)
        for h, B0 in zip(np.linspace(0, 1, 9), Bs):
            A0 = B0 @ B0.conj().T; X1 = X/np.linalg.norm(X, 2); c0 = 1j*(X1@A0-A0@X1); e0, W0 = np.linalg.eigh(c0); i0 = int(np.argmax(abs(e0)))
            w1, V1 = np.linalg.eigh(A0); C0 = 1j*(X1@((V1*w1**k)@V1.conj().T)-((V1*w1**k)@V1.conj().T)@X1)
            if h in (0, .25, .5, .75, 1): print('   on the flow at %.2f: quotient for t^%s is %.3f (N=%.4f)' % (h, kind, np.sign(e0[i0])*np.vdot(W0[:, i0], C0@W0[:, i0]).real/abs(e0[i0])**k, abs(e0[i0])))
    s0 = torch.exp(torch.rand(m, dtype=dt)*4-7)[:, None, None, None]
    P[0] = torch.stack([two(Bs[j % 9]) for j in range(m)]) + s0*P[0]; P[1] = two(X)[None] + s0*P[1]; P[2] = torch.rand(m, dtype=dt)*4.5-1
P = [z.requires_grad_(True) for z in P]; opt = torch.optim.Adam(P, lr=0.02); best, keep, t0, it = 9., None, time.time(), 0
while time.time()-t0 < 32:
    it += 1
    if it == 700:
        for h in opt.param_groups: h['lr'] = 0.003
    a, x = parts(P); r = torch.nan_to_num(q(a, x), nan=9.); j = r.argmin().item()
    if r[j].item() < best: best, keep = r[j].item(), (a[j].detach().numpy().copy(), x[j].detach().numpy().copy())
    opt.zero_grad(); torch.log(r.clamp_min(1e-3)).sum().backward()
    for z in P: z.grad = torch.nan_to_num(z.grad).clamp(-5, 5)
    opt.step()
a, x = keep; c = 1j*(x@a-a@x); e = np.linalg.eigvalsh(c)
print(('seeded ' if len(sys.argv) > 5 else 'random ')+'G=%-4s n=%d starts=%d steps=%d  smallest quotient %.7f   at N=%.4f, |a|=%.3f, gap of c %.1e' % (kind, n, m, it, best, max(abs(e)), np.linalg.eigvalsh(a)[-1], sorted(abs(e))[-1]-sorted(abs(e))[-2]))
if kind == 'exp' and n == 3: print('   G for 1-exp(-t):', ' + '.join('%s t^%d' % (a, j+2) for j, a in enumerate(cs)))
