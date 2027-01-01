# Conjecture 0 at fixed scale: maximize  sum_{j<=m} s_j([x,A/(1+A)]) - sum_{j<=m} f(s_j([x,A])), scale of A normalized so that c_1 = K (after normalization), f=t/(1+t)
# Conjecture 1: S_m([x,fA]) - S_m(x) f(S_m([x,A])/S_m(x))
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(int(sys.argv[2]) if len(sys.argv)>2 else 0); torch.set_num_threads(4)
n=int(sys.argv[1]); B=96; J=1e-11*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)
def run(m,K,kind,steps=1200,lr=0.03):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); sc=(2*torch.randn(B,n)).requires_grad_(True)
    P=[th,re,im,sc]; opt=torch.optim.Adam(P,lr=lr); best=torch.full((B,),-9.); keep=None
    for s in range(steps):
        x=torch.sin(th); b=torch.complex(re,im)/n*torch.exp(sc)[:,None,:]; A=b@b.mH; L=(x[:,:,None]-x[:,None,:])*1j
        c0=torch.linalg.eigvalsh(L*A+J).abs().max(1)[0]; A=A*(K/c0)[:,None,None]
        c=torch.linalg.eigvalsh(L*A+J).abs().sort(dim=1,descending=True)[0]
        e,U=torch.linalg.eigh(A+J); e=e.clamp(min=0); fA=(U*(e/(1+e))[:,None,:].to(U.dtype))@U.mH
        d=torch.linalg.eigvalsh(L*fA+J).abs().sort(dim=1,descending=True)[0]
        if kind==0: r=d[:,:m].sum(1)-(c[:,:m]/(1+c[:,:m])).sum(1)
        else:
            y=x.abs().sort(dim=1,descending=True)[0][:,:m].sum(1); z=c[:,:m].sum(1)/y; r=d[:,:m].sum(1)-y*z/(1+z)
        bb=torch.maximum(best,r.detach().nan_to_num(-9.)); best=bb; loss=-r.nan_to_num(0.).sum(); opt.zero_grad(); loss.backward()
        for p in P: p.grad.nan_to_num_(0.); p.grad.clamp_(-5,5)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    return '%.2e (med %.1e)'%(best.max().item(),best.median().item())
for K in (0.5,2.,10.,100.):
    for m in range(1,n+1): print('n=%d K=%g m=%d'%(n,K,m),'conj0',run(m,K,0),'  conj1',run(m,K,1),flush=True)
