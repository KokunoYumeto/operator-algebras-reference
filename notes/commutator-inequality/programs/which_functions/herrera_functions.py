"""For a >= 0 and self-adjoint x with |x| = 1 (operator norm) maximize |[f(a),x]| / f(|[a,x]|). Claude Opus 5.6 at effort max, 1 Jan 2027."""
import torch, math, time
torch.set_num_threads(6); torch.manual_seed(7)
dt, cd = torch.float64, torch.complex128
F = {
 't/(1+t)          [operator monotone]': lambda t: t/(1+t),
 't/sqrt(1+t^2)    [generator -t^3]   ': lambda t: t/torch.sqrt(1+t*t),
 '1-exp(-t)        [his question]     ': lambda t: -torch.expm1(-t),
 't/(1+t^3)^(1/3)  [generator -t^4]   ': lambda t: t/(1+t**3)**(1/3),
 't/(1+t^6)^(1/6)  [generator -t^7]   ': lambda t: t/(1+t**6)**(1/6),
 'smooth min(t,1), width 0.05         ': lambda t: 1-0.05*torch.nn.functional.softplus((1-t)/0.05),
}
def herm(p, n):
    re, im = p[..., 0], p[..., 1]
    return torch.complex(re + re.transpose(-1, -2), im - im.transpose(-1, -2))/2
def nrm(h): return torch.linalg.eigvalsh(h).abs().amax(-1)
def ratio(pa, px, ls, f, n):
    B = torch.complex(pa[..., 0], pa[..., 1]); a = B @ B.conj().transpose(-1, -2)
    a = a/torch.linalg.eigvalsh(a).amax(-1)[:, None, None]*torch.exp(ls)[:, None, None]
    x = herm(px, n); x = x/nrm(x)[:, None, None]
    w, V = torch.linalg.eigh(a); w = w.clamp_min(0)
    fa = (V*f(w)[:, None, :]) @ V.conj().transpose(-1, -2)
    c = lambda m: 1j*(m @ x - x @ m)
    return nrm(c(fa))/f(nrm(c(a)))
for name, f in F.items():
    out = []
    for n in (2, 3, 4, 6):
        t0, m = time.time(), 256
        pa, px = torch.randn(m, n, n, 2, dtype=dt), torch.randn(m, n, n, 2, dtype=dt)
        ls = (torch.rand(m, dtype=dt)*6-2)
        P = [v.requires_grad_(True) for v in (pa, px, ls)]
        opt = torch.optim.Adam(P, lr=0.03); best = 0.0
        for it in range(900):
            if it == 600:
                for g in opt.param_groups: g['lr'] = 0.004
            r = ratio(*P, f, n); ok = torch.isfinite(r)
            best = max(best, r[ok].max().item())
            opt.zero_grad(); (-torch.log(r[ok].clamp_min(1e-12)).sum()).backward()
            for v in P: v.grad = torch.nan_to_num(v.grad).clamp(-5, 5)
            opt.step()
        out.append('n=%d: %.9f' % (n, best))
    print(name, ' '.join(out), flush=True)
