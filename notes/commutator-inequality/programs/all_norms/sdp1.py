"""Is there, for a grid u_i in (0,1], a pair of Schur multipliers U1 (symmetric), U2 (antisymmetric) with
   V = U1*M + U2, V_ij = u_j-u_i  (f(l_i)-f(l_j), u=1/(1+l)), M_ij = V_ij/(u_i u_j) = l_i-l_j,
   |U1|_Schur <= theta^2 t, |U2|_Schur <= (1-theta)^2 t ?  Smallest t by an interior point method."""
import torch, sys, numpy as np
torch.set_default_dtype(torch.float64)
def solve(u,theta,verbose=False,mu_end=1e-7):
    u=torch.tensor(u); n=len(u); iu=torch.triu_indices(n,n); k=iu.shape[1]
    V=u[None,:]-u[:,None]; UU=u[:,None]*u[None,:]
    def sym(x):
        S=torch.zeros(n,n); S=S.index_put((iu[0],iu[1]),x); return S+torch.triu(S,1).T
    def parts(z):
        K=sym(z[:k]); P1=sym(z[k:2*k]); P2=sym(z[2*k:3*k]); t=z[3*k]
        U1=UU*K; U2=V*(1-K)
        return t,P1,P2,U1,U2
    def barrier(z,mu):
        t,P1,P2,U1,U2=parts(z)
        A=torch.cat([torch.cat([P2,U2],1),torch.cat([-U2,P2],1)],0)
        s1=t*theta**2-torch.diagonal(P1); s2=t*(1-theta)**2-torch.diagonal(P2)
        if (s1<=0).any() or (s2<=0).any(): return None
        tot=t/mu
        for B in (P1+U1,P1-U1,A):
            L,info=torch.linalg.cholesky_ex((B+B.T)/2)
            if info: return None
            tot=tot-2*torch.log(torch.diagonal(L)).sum()*(0.5 if B is A else 1)
        return tot-torch.log(s1).sum()-torch.log(s2).sum()
    # start: K=1 -> U1=UU, U2=0
    z=torch.zeros(3*k+1); z[:k]=1.0
    P1=UU+0.1*torch.eye(n); P2=0.1*torch.eye(n)
    z[k:2*k]=P1[iu[0],iu[1]]; z[2*k:3*k]=P2[iu[0],iu[1]]; z[3*k]=max(1.2/theta**2,0.2/(1-theta)**2)
    mu=1.0
    from torch.func import grad,hessian
    while mu>mu_end:
        f=lambda y: barrier(y,mu)
        for it in range(60):
            zz=z.clone().requires_grad_(True); val=f(zz); g,=torch.autograd.grad(val,zz)
            H=torch.autograd.functional.hessian(f,z,vectorize=True)
            d=torch.linalg.solve(H+1e-13*torch.eye(len(z))*H.diagonal().abs().max(),-g); dec=-(g@d)
            a=1.0
            while True:
                nv=f(z+a*d)
                if nv is not None and nv<=val-1e-4*a*dec+1e-9*abs(val): break
                a*=0.5
                if a<1e-10: break
            z=z+a*d
            if dec<1e-6: break
        if verbose: print(mu,z[-1].item(),it)
        mu*=0.2
    return z[-1].item(),parts(z)
if __name__=='__main__':
    for theta in (0.3,0.5,0.7):
        for n in (4,6,8):
            g=sorted(set([theta,1.0]+list(np.linspace(0.02,1,n-1))))
            t,_=solve(g,theta); print(theta,len(g),'t =',t,flush=True)
