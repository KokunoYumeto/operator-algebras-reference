# maximize |[x,f(A)]| / f(|[x,A]|) over x diagonal in [-1,1], A >= 0; f = t/(1+t), t^r. If the maximum is 1 the conjecture of Herrera (operator norm) is plausible
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(int(sys.argv[2]) if len(sys.argv)>2 else 0); torch.set_num_threads(4)
n=int(sys.argv[1]); B=64
def run(f,g,steps=1500,lr=0.03):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); ls=torch.randn(B,1,requires_grad=True)
    opt=torch.optim.Adam([th,re,im,ls],lr=lr); best=torch.zeros(B)
    for s in range(steps):
        x=torch.sin(th*1.0); b=torch.complex(re,im)/n; A=b@b.mH*torch.exp(ls)[:,:,None]
        L=(x[:,:,None]-x[:,None,:])*1j
        e,U=torch.linalg.eigh(A+1e-12*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)); e=e.clamp(min=1e-14)
        fA=(U*f(e)[:,None,:].to(U.dtype))@U.mH
        c=torch.linalg.eigvalsh(L*A)[:,-1]; c2=-torch.linalg.eigvalsh(L*A)[:,0]; c=torch.maximum(c,c2)
        d=torch.linalg.eigvalsh(L*fA)[:,-1]
        r=d/f(c); best=torch.maximum(best,r.detach().nan_to_num(0.)); loss=-(r.nan_to_num(0.)).sum(); opt.zero_grad(); loss.backward()
        for p in (th,re,im,ls): p.grad.nan_to_num_(0.)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    return best.max().item(), best.median().item()
for name,f in (('t/(1+t)',lambda t:t/(1+t)),('t^(1/2)',lambda t:t.clamp(min=1e-300)**0.5),('t^(1/3)',lambda t:t.clamp(min=1e-300)**(1/3)),('t^(3/4)',lambda t:t.clamp(min=1e-300)**0.75),('log(1+t)',lambda t:torch.log1p(t))):
    print(n,name,run(f,None),flush=True)
