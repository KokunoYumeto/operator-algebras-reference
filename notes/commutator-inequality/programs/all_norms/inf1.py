"""Infinitesimal problem: E symmetric on a grid x_i in [0,oo) containing 0 and 1,
 (a) S=(x-y)(2+E-x-y) has Schur norm <= t   (b) E=(G1+G2)/2, G1 psd, G2 conditionally negative definite, diag G2 >= diag G1.
 minimise  t, or a linear functional of E with t<=tmax."""
import torch, numpy as np
torch.set_default_dtype(torch.float64)
class Prob:
    def __init__(s,x,tmax=None,obj=None):
        s.x=torch.tensor(x); s.n=len(x); s.iu=torch.triu_indices(s.n,s.n); s.k=s.iu.shape[1]; s.tmax=tmax; s.obj=obj
        X=s.x; s.D=X[:,None]-X[None,:]; s.Sg=X[:,None]+X[None,:]
        n=s.n; Q,_=torch.linalg.qr(torch.cat([torch.ones(n,1),torch.eye(n)[:,:n-1]],1)); s.C=Q[:,1:]
    def sym(s,v):
        M=torch.zeros(s.n,s.n).index_put((s.iu[0],s.iu[1]),v); return M+torch.triu(M,1).T
    def parts(s,z):
        k=s.k; return z[3*k],s.sym(z[:k]),s.sym(z[k:2*k]),s.sym(z[2*k:3*k])
    def barrier(s,z,mu):
        t,E,G1,P=s.parts(z); G2=2*E-G1; S=s.D*(2+E-s.Sg)
        A=torch.cat([torch.cat([P,S],1),torch.cat([-S,P],1)],0); d1=t-torch.diagonal(P); d2=torch.diagonal(G2)-torch.diagonal(G1)
        if (d1<=0).any() or (d2<=0).any(): return None
        tot=(t if s.obj is None else (s.obj*E).sum())/mu
        if s.tmax is not None:
            if t>=s.tmax: return None
            tot=tot-torch.log(s.tmax-t)
        for B,w in ((G1,1.),(-s.C.T@G2@s.C,1.),(A,.5)):
            L,info=torch.linalg.cholesky_ex((B+B.T)/2)
            if info: return None
            tot=tot-2*w*torch.log(torch.diagonal(L)).sum()
        return tot-torch.log(d1).sum()-torch.log(d2).sum()
    def start(s):
        n=s.n; iu=s.iu; X=s.x
        E=s.Sg+0.0; # W1-2=x+y : S=(x-y)*2, large t
        # G2 = 2E-G1 = 2x+2y-G1, G1 = small psd ; add a cnd part |x-y|
        E=s.Sg+0.5*torch.abs(s.D)**0.5+0.5; G1=0.2*torch.eye(n)+0.05
        S=s.D*(2+E-s.Sg); nrm=torch.linalg.norm(S,2)+1
        P=nrm*torch.eye(n); return torch.cat([E[iu[0],iu[1]],G1[iu[0],iu[1]],P[iu[0],iu[1]],(nrm*1.5)[None]])
    def solve(s,z=None,mu=10.,mu_end=1e-6,fac=.25,verbose=False):
        if z is None: z=s.start()
        while mu>mu_end:
            f=lambda y:s.barrier(y,mu)
            for it in range(80):
                zz=z.clone().requires_grad_(True); val=f(zz); g,=torch.autograd.grad(val,zz)
                H=torch.autograd.functional.hessian(f,z,vectorize=True)
                d=torch.linalg.solve(H+1e-14*H.diagonal().abs().max()*torch.eye(len(z)),-g); dec=-(g@d); a=1.
                while True:
                    nv=f(z+a*d)
                    if nv is not None and nv<=val-1e-4*a*dec+1e-10*abs(val): break
                    a*=.5
                    if a<1e-9: break
                z=z+a*d
                if dec<1e-5: break
            if verbose: print('mu %.1e t %.8f it %d'%(mu,z[-1].item(),it),flush=True)
            mu*=fac
        return z
if __name__=='__main__':
    np.set_printoptions(precision=4,suppress=True,linewidth=220)
    x=[0.,.25,.5,.75,1.,1.5,2.,4.]
    p=Prob(x); z=p.solve(); t,E,G1,P=p.parts(z); print('t =',t.item())
    print('E'); print(E.numpy()); print('G1'); print(G1.numpy()); print('S'); print((p.D*(2+E-p.Sg)).numpy()); print('P'); print(P.numpy())
    i0=x.index(0.); i1=x.index(1.)
    # range of g=E(0,0) with t<=1+1e-4
    for sg in (1,-1):
        O=torch.zeros(p.n,p.n); O[i0,i0]=sg; q=Prob(x,tmax=1+1e-3,obj=O); z2=z.clone(); 
        z2[-1]=min(z2[-1].item()+2e-4,1+9e-4); w=q.solve(z2,mu=1e-2,mu_end=1e-6); print('g',('min' if sg==1 else 'max'),q.parts(w)[1][i0,i0].item(),'t',w[-1].item())
