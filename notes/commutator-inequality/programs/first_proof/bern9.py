# minimize 2*sum_{j<=m} c_j al_j * S_m(x) / S_m(C)^2, C=i[x,A], c_j=|eigenvalues|, al_j=<A e_j,e_j>; x arbitrary self-adjoint (scale free in x and A)
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(int(sys.argv[2]) if len(sys.argv)>2 else 0); torch.set_num_threads(6)
n=int(sys.argv[1]); B=128; J=1e-11*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)
def run(m,steps=1500,lr=0.03):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); sc=torch.randn(B,n,requires_grad=True)
    P=[th,re,im,sc]; opt=torch.optim.Adam(P,lr=lr); best=torch.full((B,),9.); keep=[None]*4; bv=9.
    for s in range(steps):
        x=th; b=torch.complex(re,im)/n*torch.exp(sc)[:,None,:]; A=b@b.mH; L=(x[:,:,None]-x[:,None,:])*1j
        d,V=torch.linalg.eigh(L*A+J); al=(V.conj()*(A@V)).sum(1).real; ab=d.abs(); o=ab.argsort(dim=1,descending=True)[:,:m]; c=ab.gather(1,o); a=al.gather(1,o)
        Sx=x.abs().sort(dim=1,descending=True)[0][:,:m].sum(1); r=2*(c*a).sum(1)*Sx/c.sum(1)**2
        rr=r.detach().nan_to_num(9.); i=rr.argmin().item()
        if rr[i]<bv: bv=rr[i].item(); keep=[x[i].detach().clone(),A[i].detach().clone(),c[i].detach().clone(),a[i].detach().clone()]
        best=torch.minimum(best,rr); loss=r.nan_to_num(0.).sum(); opt.zero_grad(); loss.backward()
        for p in P: p.grad.nan_to_num_(0.); p.grad.clamp_(-5,5)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    print('n=%d m=%d min %.7f median %.5f'%(n,m,best.min().item(),best.median().item()),'x',[round(v,4) for v in (keep[0]/keep[0].abs().max()).tolist()],'c',[round(v,4) for v in (keep[2]/keep[2].max()).tolist()],'2al/c',[round(v,4) for v in (2*keep[3]/keep[2]/keep[0].abs().max()).tolist()],flush=True)
for m in range(1,n+1): run(m)
