# minimize sum_{j<=m} w_j (2 al_j - c_j) / sum_{j<=m} w_j c_j ; C=i[x,A] on H+H with x+(-x), A+A, i.e. use |C|: eigenvectors of C with the m largest |c_j|, sign absorbed
# w_j = c_j^p * (1+r c_j)^-2 : test p=1,r=inf <=> w=1/c_j ; w=1 ; w=c_j
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(int(sys.argv[2]) if len(sys.argv)>2 else 0); torch.set_num_threads(4)
n=int(sys.argv[1]); B=96; J=1e-11*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)
def run(m,w,steps=1500,lr=0.03):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); sc=torch.randn(B,n,requires_grad=True)
    P=[th,re,im,sc]; opt=torch.optim.Adam(P,lr=lr); best=torch.full((B,),9.)
    for s in range(steps):
        x=torch.sin(th); b=torch.complex(re,im)/n*torch.exp(sc)[:,None,:]; A=b@b.mH; L=(x[:,:,None]-x[:,None,:])*1j
        d,V=torch.linalg.eigh(L*A+J); al=(V.conj()*(A@V)).sum(1).real; ab=d.abs(); o=ab.argsort(dim=1,descending=True)[:,:m]; c=ab.gather(1,o); a=al.gather(1,o)
        ww=w(c); r=(ww*(2*a-c)).sum(1)/(ww*c).sum(1); ok=c[:,m-1]>1e-7*c[:,0]; r=torch.where(ok,r,torch.full_like(r,9.))
        best=torch.minimum(best,r.detach().nan_to_num(9.)); loss=r.nan_to_num(0.).sum(); opt.zero_grad(); loss.backward()
        for p in P: p.grad.nan_to_num_(0.); p.grad.clamp_(-5,5)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    return '%.7f (median %.4f)'%(best.min().item(),best.median().item())
for m in range(1,n+1):
    print(n,'m=%d'%m,'w=c',run(m,lambda c:c),'| w=1',run(m,lambda c:torch.ones_like(c)),'| w=1/sqrt c',run(m,lambda c:c**-.5),'| w=1/c',run(m,lambda c:1/c),flush=True)
