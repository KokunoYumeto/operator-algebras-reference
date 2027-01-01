# Theorem A in normed bimodules over M_n whose norm is NOT a unitarily invariant matrix norm: k-tuples x = (x_1,...,x_k) of n x n
# matrices with a.x = (a x_i), x.b = (x_i b) and the norms
#   l1: sum_i ||x_i||      rowcol: ||(x_i) as a row||, + ||(x_i) as a column||     mix: ||x_1|| + ||x_1 + x_2||_1 + 3||x_k||_2
#   proj2: sum_i weights w_i ||x_i||_(Ky Fan 2)     quot: inf over t of ||x_1 - t x_2|| (seminorm-like combination made a norm by adding eps*l1)
# Optimized with L-BFGS on the logarithm of the quotient of the two sides.
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); S=int(sys.argv[2]) if len(sys.argv)>2 else 20
sv=lambda y: np.linalg.svd(y,compute_uv=False)
def l1(y): return sum(sv(y[:,i])[:,0] for i in range(y.shape[1]))
def rowcol(y):
    B,k,n,_=y.shape
    return sv(np.transpose(y,(0,2,1,3)).reshape(B,n,k*n))[:,0]+sv(y.reshape(B,k*n,n))[:,0]
def mix(y): return sv(y[:,0])[:,0]+sv(y[:,0]+y[:,1]).sum(1)+3*np.sqrt((np.abs(y[:,-1])**2).sum((1,2)))
def proj2(y): return sum((1+2*i)*sv(y[:,i])[:,:2].sum(1) for i in range(y.shape[1]))
def colsum(y):  # sup over 24 unit vectors c of the trace norm of sum c_i y_i
    th=np.linspace(0,np.pi,12,endpoint=False); v=[]
    for ph in (1,1j):
        for t in th: v.append(sv(np.cos(t)*y[:,0]+ph*np.sin(t)*y[:,1]).sum(1))
    return np.max(v,axis=0)
norms=dict(l1=l1,rowcol=rowcol,mix=mix,proj2=proj2,colsum=colsum)
fs=dict(pick=lambda t:t/(1+t),sqrt=np.sqrt,log=np.log1p)
def Q(V,n,k,nm,f):
    al,be=np.exp(V[:,:n]),np.exp(V[:,n:2*n]); M=k*n*n
    x=(V[:,2*n:2*n+M]+1j*V[:,2*n+M:]).reshape(-1,k,n,n)
    X=nm(x); Y=nm(x*(al[:,None,:,None]-be[:,None,None,:])); Z=nm(x*(f(al)[:,None,:,None]-f(be)[:,None,None,:]))
    return np.log(Z)-np.log(X)-np.log(f(Y/X))
np.seterr(all='ignore'); t0=time.time(); allbest=0
for name,nm in norms.items():
    for fn,f in fs.items():
        best=-9
        for n in (2,3):
            k=2; N=2*n+2*k*n*n; E=np.eye(N); h=1e-6
            def fg(v):
                r=Q(np.concatenate([v[None],v+h*E,v-h*E]),n,k,nm,f); return -r[0],-(r[1:N+1]-r[N+1:])/(2*h)
            for _ in range(S):
                sc=rng.choice([.3,1,3]); v0=np.concatenate([rng.normal(size=2*n)*sc,rng.normal(size=2*k*n*n)*np.exp(rng.normal(size=2*k*n*n)*rng.choice([0,1.5]))])
                r=minimize(fg,v0,jac=True,method='L-BFGS-B',options=dict(maxiter=200),bounds=[(-40,40)]*N)
                if np.isfinite(r.fun): best=max(best,-r.fun)
        allbest=max(allbest,np.exp(best)); print(f"{name:7s} f={fn:5s} largest quotient {np.exp(best):.10f}  t={time.time()-t0:.0f}s",flush=True)
print('largest of all',f'{allbest:.12f}')
