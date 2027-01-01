# minimize <i[x,g(a)] eta,eta>/g(M), D = i[x,a], D eta = M eta, M = |D|; x diagonal in [-1,1], a >= 0
import torch, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(int(sys.argv[2]) if len(sys.argv)>2 else 0); torch.set_num_threads(4)
n=int(sys.argv[1]); B=96
def run(g,mode,steps=1500,lr=0.03):
    th=torch.randn(B,n,requires_grad=True); re=torch.randn(B,n,n,requires_grad=True); im=torch.randn(B,n,n,requires_grad=True); ls=torch.randn(B,1,requires_grad=True)
    opt=torch.optim.Adam([th,re,im,ls],lr=lr); best=torch.full((B,),9.)
    for s in range(steps):
        x=torch.sin(th); b=torch.complex(re,im)/n; A=b@b.mH*torch.exp(ls)[:,:,None]+1e-12*torch.diag_embed(torch.linspace(1,2,n)).expand(B,n,n)
        L=(x[:,:,None]-x[:,None,:])*1j
        e,U=torch.linalg.eigh(A); e=e.clamp(min=1e-14)
        if mode=='sub': ea=e/(1+e)          # a in [0,1)
        else: ea=e
        a=(U*ea[:,None,:].to(U.dtype))@U.mH
        d,V=torch.linalg.eigh(L*a); M=d[:,-1]; eta=V[:,:,-1:]
        ga=(U*g(ea,M[:,None])[:,None,:].to(U.dtype))@U.mH
        val=(eta.mH@((L*ga)@eta))[:,0,0].real
        r=val/g(M[:,None],M[:,None])[:,0] if mode!='cut' else val/M
        ok=(M>=-d[:,0]-1e-12)
        r=torch.where(ok,r,torch.full_like(r,9.)); best=torch.minimum(best,r.detach().nan_to_num(9.)); loss=(r.nan_to_num(0.)).sum(); opt.zero_grad(); loss.backward()
        for p in (th,re,im,ls): p.grad.nan_to_num_(0.); p.grad.clamp_(-10,10)
        opt.step()
        if s==int(steps*0.7):
            for gr in opt.param_groups: gr['lr']=lr/8
    return best.min().item(), best.median().item()
print(n,'a^3',run(lambda e,M:e**3,'')); print(n,'a^1.5',run(lambda e,M:e**1.5,'')); print(n,'a^6',run(lambda e,M:e**6,''))
print(n,'a/(1-a)',run(lambda e,M:e/(1-e),'sub')); 
for q in (1.0,1.2,1.5,2.0): print(n,'(a-%gM)_+ / M (sign)'%q,run(lambda e,M:(e-q*M).clamp(min=0),'cut'),flush=True)
