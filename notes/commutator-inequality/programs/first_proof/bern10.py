# local forms: e_j eigenvectors of C=i[x,A] for the m largest |c_j|, al_j=<A e_j,e_j>, xi_j=<|x|e_j,e_j>, z_j=|x e_j|
# (a) sum_{j<=m} c_j(2 al_j - c_j/xi_j)/sum c_j^2/xi_j ; (b) the same with z_j ; (c) (S_m(C))^2 <= 2 sum c_j al_j * sum_{j<=m} xi_j ; (d) same with z_j
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(int(sys.argv[2]) if len(sys.argv)>2 else 0); torch.set_num_threads(6)
n=int(sys.argv[1]); B=128; J=1e-11*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)
def run(m,kind,steps=1200,lr=0.03):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); sc=torch.randn(B,n,requires_grad=True)
    P=[th,re,im,sc]; opt=torch.optim.Adam(P,lr=lr); best=torch.full((B,),9.); bv=9.; keep=None
    for s in range(steps):
        x=th; b=torch.complex(re,im)/n*torch.exp(sc)[:,None,:]; A=b@b.mH; L=(x[:,:,None]-x[:,None,:])*1j
        d,V=torch.linalg.eigh(L*A+J); al=(V.conj()*(A@V)).sum(1).real; xi=(V.abs()**2*x.abs()[:,:,None]).sum(1); z=(V.abs()**2*(x**2)[:,:,None]).sum(1).sqrt()
        ab=d.abs(); o=ab.argsort(dim=1,descending=True)[:,:m]; c=ab.gather(1,o); a=al.gather(1,o); w=(xi if kind in 'ac' else z).gather(1,o)
        if kind in 'ab': r=2*(c*a).sum(1)/(c*c/w).sum(1)
        else: r=2*(c*a).sum(1)*w.sum(1)/c.sum(1)**2
        rr=r.detach().nan_to_num(9.); i=rr.argmin().item()
        if rr[i]<bv: bv=rr[i].item(); keep=(x[i].detach().clone(),c[i].detach().clone(),a[i].detach().clone(),w[i].detach().clone())
        best=torch.minimum(best,rr); loss=r.nan_to_num(0.).sum(); opt.zero_grad(); loss.backward()
        for p in P: p.grad.nan_to_num_(0.); p.grad.clamp_(-5,5)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    q=keep[0].abs().max(); print('n=%d m=%d kind %s min %.7f median %.5f'%(n,m,kind,best.min().item(),best.median().item()),'x',[round(v,3) for v in (keep[0]/q).tolist()],'c',[round(v,3) for v in (keep[1]/keep[1].max()).tolist()],'2al xi/c',[round(v,3) for v in (2*keep[2]*keep[3]/keep[1]).tolist()],flush=True)
for m in range(1,n+1):
    for k in 'abcd': run(m,k)
