# is s_j([x,f(A)]) <= f(s_j([x,A])) for each single j? f = t/(1+t). And the sum over j <= m for larger n
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(1); torch.set_num_threads(4)
def run(n,f,m,kind,steps=1000,lr=0.03,B=64):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); ls=torch.randn(B,1,requires_grad=True); sc=torch.randn(B,n,requires_grad=True)
    P=[th,re,im,ls,sc]; opt=torch.optim.Adam(P,lr=lr); best=torch.zeros(B); J=1e-11*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)
    for s in range(steps):
        x=torch.sin(th); b=torch.complex(re,im)/n*torch.exp(sc)[:,None,:]; A=b@b.mH*torch.exp(ls)[:,:,None]; L=(x[:,:,None]-x[:,None,:])*1j
        e,U=torch.linalg.eigh(A+J); e=e.clamp(min=1e-13); fA=(U*f(e)[:,None,:].to(U.dtype))@U.mH
        c=torch.linalg.eigvalsh(L*A+J).abs().sort(dim=1,descending=True)[0]; d=torch.linalg.eigvalsh(L*fA+J).abs().sort(dim=1,descending=True)[0]
        r=d[:,m-1]/f(c[:,m-1].clamp(min=1e-9)) if kind=='single' else d[:,:m].sum(1)/f(c[:,:m].clamp(min=1e-14)).sum(1)
        best=torch.maximum(best,r.detach().nan_to_num(0.)); loss=-(r.nan_to_num(0.)).sum(); opt.zero_grad(); loss.backward()
        for p in P: p.grad.nan_to_num_(0.); p.grad.clamp_(-5,5)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    return round(best.max().item(),8), round(best.median().item(),5)
f=lambda t:t/(1+t)
for n in (3,4,6): print(n,'single j=2',run(n,f,2,'single'),'single j=3',run(n,f,3,'single'),flush=True)
for n,m in ((6,2),(6,4),(8,3)): print(n,m,'sum',run(n,f,m,'sum'),flush=True)
