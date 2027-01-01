import numpy as np, sympy as sp, time
t=sp.symbols('t'); s2=sp.sqrt(2); q=s2-1; D=1+q*t+t**2
print('identity (i): ',sp.simplify(sp.expand(D**2-(t/q)**2-(1-t)**2-t*(1-t)**2*(t+2*s2))))
print('identity (ii):',sp.simplify(sp.expand(q*(2*t+q)*D**2-(s2*D-1)**2-t*(1-t)**2*((6*s2-8)+(9-6*s2)*t+(2*s2-2)*t**2))))
rng=np.random.default_rng(20261223); T0=time.time()
def herm(n): 
    g=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); u,_=np.linalg.qr(g); return u
def norms(m):
    s=np.linalg.svd(m,compute_uv=False); n=len(s)
    return np.array([s[0],s.sum(),np.sqrt((s**2).sum()),(s**4).sum()**.25,s[:max(1,n//2)].sum(),(s**1.3).sum()**(1/1.3)])
F=[np.sqrt,lambda v:v**.2,np.log1p,lambda v:v/(1+v),lambda v:v/(1+7*v),lambda v:v**.9]
worst=np.full((len(F),6),-1.0); cnt=0
while time.time()-T0<38:
    n=int(rng.integers(2,7)); k=rng.integers(0,4)
    ea=np.exp(rng.normal(0,2.5,n))*(rng.random(n)<.8); eb=np.exp(rng.normal(0,2.5,n))*(rng.random(n)<.8)
    u=herm(n); v=herm(n) if k else u
    if k==0: eb=ea
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    if k==2: x=herm(n)
    if k==3: x=np.outer(x[0],x[1])+.05*x
    a=(u*ea)@u.conj().T; b=(v*eb)@v.conj().T; X=norms(x); Y=norms(a@x-x@b)
    for i,f in enumerate(F):
        L=norms((u*f(ea))@u.conj().T@x-x@(v*f(eb))@v.conj().T); R=X*f(Y/X); worst[i]=np.maximum(worst[i],L/np.maximum(R,1e-300)); 
    cnt+=1
print(cnt,'random cases; largest quotient left/right for each f (rows) and norm (operator, trace, Hilbert-Schmidt, S4, Ky Fan, S1.3):'); print(np.round(worst,5))
