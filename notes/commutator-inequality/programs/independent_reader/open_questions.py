# Search for counterexamples to (6.1), (6.2) (Ky Fan norms S_m, f = t/(1+t)) and to the question (6.3).
# Generic batched finite-difference gradients + L-BFGS; complex matrices, several scales.
import numpy as np, sys, time
from scipy.optimize import minimize
seed=int(sys.argv[2]) if len(sys.argv)>2 else 1
rng=np.random.default_rng(seed)

def unpackB(V,n):
    # batch x params -> x (diag, real), a = B B^*
    xi=V[:,:n]; B=(V[:,n:n+n*n]+1j*V[:,n+n*n:]).reshape(-1,n,n)
    a=B@np.conj(np.swapaxes(B,1,2))
    return xi,a

def q63(V,n,m):
    # ratio S_m(c)^2 / (2 S_m(x) Tr(a|c|P)); violation of (6.3) iff ratio > 1
    xi,a=unpackB(V,n)
    c=1j*(xi[:,:,None]-xi[:,None,:])*a
    w,U=np.linalg.eigh(c)
    idx=np.argsort(-np.abs(w),axis=1)[:,:m]
    wa=np.take_along_axis(np.abs(w),idx,axis=1)
    Um=np.take_along_axis(U,idx[:,None,:],axis=2)
    dens=np.real(np.einsum('bik,bij,bjk->bk',np.conj(Um),a,Um))
    S=wa.sum(1); R=(wa*dens).sum(1)
    Sx=-np.sort(-np.abs(xi),axis=1)[:,:m].sum(1)
    return np.log(S**2)-np.log(2*Sx*R)

def fpick(t): return t/(1+t)

def q61(V,n,m,ab=True):
    al,be=np.exp(V[:,:n]),np.exp(V[:,n:2*n])
    x=(V[:,2*n:2*n+n*n]+1j*V[:,2*n+n*n:]).reshape(-1,n,n)
    sx=np.linalg.svd(x,compute_uv=False)
    x=x/sx[:,0][:,None,None]
    Y=x*(fpick(al)[:,:,None]-fpick(be)[:,None,:]); Z=x*(al[:,:,None]-be[:,None,:])
    sy=np.linalg.svd(Y,compute_uv=False)[:,:m].sum(1); sz=fpick(np.linalg.svd(Z,compute_uv=False)[:,:m]).sum(1)
    return np.log(sy)-np.log(sz)

def q62(V,n,m):
    al,be=np.exp(V[:,:n]),np.exp(V[:,n:2*n])
    x=(V[:,2*n:2*n+n*n]+1j*V[:,2*n+n*n:]).reshape(-1,n,n)
    sx=np.linalg.svd(x,compute_uv=False)[:,:m].sum(1)
    Y=x*(fpick(al)[:,:,None]-fpick(be)[:,None,:]); Z=x*(al[:,:,None]-be[:,None,:])
    sy=np.linalg.svd(Y,compute_uv=False)[:,:m].sum(1); sz=np.linalg.svd(Z,compute_uv=False)[:,:m].sum(1)
    return np.log(sy)-np.log(sx*fpick(sz/sx))

def optimize(q,v0,n,m,maxiter=300):
    N=len(v0); h=1e-6; E=np.eye(N)
    def fg(v):
        V=np.concatenate([v[None,:],v+h*E,v-h*E])
        r=q(V,n,m)
        return -r[0], -(r[1:N+1]-r[N+1:])/(2*h)
    return minimize(fg,v0,jac=True,method='L-BFGS-B',options=dict(maxiter=maxiter),bounds=[(-60,60)]*N)

def start63(n):
    xi=rng.normal(size=n)*np.exp(rng.normal()*0.5)
    if rng.random()<0.4: xi=np.sign(xi)*np.abs(xi)**rng.choice([0.2,3])
    B=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))*np.exp(rng.normal(size=(1,n))*rng.choice([0.3,1.5,3]))
    return np.concatenate([xi,B.real.ravel(),B.imag.ravel()])
def start6(n):
    sc=rng.choice([0.3,1,3,6]); la,lb=rng.normal(size=n)*sc,rng.normal(size=n)*sc
    if rng.random()<0.4: lb=la.copy()
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    if rng.random()<0.4: x*=np.exp(rng.normal(size=(n,n))*2)
    if rng.random()<0.3: x=x+x.conj().T
    return np.concatenate([la,lb,x.real.ravel(),x.imag.ravel()])

np.seterr(all='ignore')
S=int(sys.argv[1]) if len(sys.argv)>1 else 20
t0=time.time()
for name,q,st in [('(6.3)',q63,start63),('(6.1)',q61,start6),('(6.2)',q62,start6)]:
    for n in (3,4,5,6):
        for m in (2,3,4):
            if m>n: continue
            best=-np.inf; vals=[]
            for _ in range(S):
                v0=st(n)
                try: r=optimize(q,v0,n,m)
                except Exception: continue
                if np.isfinite(r.fun):
                    vals.append(np.exp(-r.fun))
                    if -r.fun>best: best=-r.fun; bv=r.x
            vals=np.array(vals)
            print(f"{name} n={n} m={m}: max ratio {np.exp(best):.10f}  (starts {len(vals)}, share above 0.999: {np.mean(vals>0.999):.2f})  t={time.time()-t0:.0f}s",flush=True)
            if best>1e-7:
                np.save(f"violation_{name[1:4]}_{n}_{m}_{seed}.npy",bv); print('   >>> VIOLATION saved')
