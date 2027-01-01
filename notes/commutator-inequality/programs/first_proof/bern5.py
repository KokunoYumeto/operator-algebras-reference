# maximize sum_{j<=m} s_j([x,f(A)]) / sum_{j<=m} f(s_j([x,A]))   (Ando type, |x|<=1)   and   |||[x,f(A)]||| / (|||x||| f(|||[x,A]|||/|||x|||)) for Ky Fan m-norms (Herrera 1.8)
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(0); torch.set_num_threads(4)
n=int(sys.argv[1]); B=64
def run(f,m,kind,steps=1200,lr=0.03):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); ls=torch.randn(B,1,requires_grad=True); sc=torch.randn(B,n,requires_grad=True)
    P=[th,re,im,ls,sc]; opt=torch.optim.Adam(P,lr=lr); best=torch.zeros(B)
    for s in range(steps):
        x=torch.sin(th); b=torch.complex(re,im)/n*torch.exp(sc)[:,None,:]; A=b@b.mH*torch.exp(ls)[:,:,None]
        L=(x[:,:,None]-x[:,None,:])*1j
        e,U=torch.linalg.eigh(A+1e-11*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)); e=e.clamp(min=1e-13); fA=(U*f(e)[:,None,:].to(U.dtype))@U.mH
        J=1e-11*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)
        c=torch.linalg.eigvalsh(L*A+J).abs().sort(dim=1,descending=True)[0]; d=torch.linalg.eigvalsh(L*fA+J).abs().sort(dim=1,descending=True)[0]
        if kind=='ando': r=d[:,:m].sum(1)/f(c[:,:m].clamp(min=1e-14)).sum(1)
        else:
            y=x.abs().sort(dim=1,descending=True)[0][:,:m].sum(1); r=d[:,:m].sum(1)/(y*f(c[:,:m].sum(1)/y))
        best=torch.maximum(best,r.detach().nan_to_num(0.)); loss=-(r.nan_to_num(0.)).sum(); opt.zero_grad(); loss.backward()
        for p in P: p.grad.nan_to_num_(0.); p.grad.clamp_(-5,5)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    return round(best.max().item(),8), round(best.median().item(),5)
F=(('t/(1+t)',lambda t:t/(1+t)),('sqrt',lambda t:t.clamp(min=1e-300)**0.5))
for name,f in F:
    for m in range(2,n+1): print(n,name,'m=%d'%m,'Ando type',run(f,m,'ando'),' Herrera 1.8',run(f,m,'h'),flush=True)
