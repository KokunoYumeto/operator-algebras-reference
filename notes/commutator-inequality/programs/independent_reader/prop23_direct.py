# Direct control of Proposition 2.3 and of ||z|| <= ||x||, ||y-h(ay+yb+z)|| <= (1-2h+2h^2(K+2)^2)||y|| for tau = 1, in Ky Fan, trace and Schatten norms.
import numpy as np
rng=np.random.default_rng(5); q=2**.5-1; m=lambda t:1/(1+q*t+t*t)
def nrm(M,k):
    s=np.linalg.svd(M,compute_uv=False)
    return s[:k].sum() if k>0 else (s**1.5).sum()**(1/1.5)
worst=[-1e9]*3
for trial in range(60000):
    n=rng.integers(2,7); sc=rng.choice([.3,1,3,10]); al=np.abs(rng.normal(size=n))*sc; be=np.abs(rng.normal(size=n))*sc
    if rng.random()<.4: al[rng.integers(n)]=0; be[rng.integers(n)]=1
    if rng.random()<.3: be=al.copy()
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    if rng.random()<.4: x*=np.exp(2*rng.normal(size=(n,n)))
    G=al[:,None]-be[None,:]; S=al[:,None]+be[None,:]; y=G*x; z=y*m(al)[:,None]*m(be)[None,:]/q
    K=max(al.max(),be.max()); h=10**rng.uniform(-4,1); tau=10**rng.uniform(-1.5,1.5)
    for k in (1,2,n,0):
        if k>n: continue
        X,Y=nrm(x,k),nrm(y,k)
        worst[0]=max(worst[0],nrm(z,k)/X-1)
        worst[1]=max(worst[1],(nrm(y-h*(S*y+z),k)-(1-2*h+2*h*h*(K+2)**2)*Y)/(Y*(1+h*h*(K+2)**2)))
        worst[2]=max(worst[2],(nrm(y-h*S*y,k)-((1-2*tau*h)*Y+tau*tau*h*X+2*h*h*(K+2*tau)**2*Y))/(Y+X)/(1+h*h*(K+2*tau)**2+tau*tau*h))
print('max of ||z||/||x||-1, of the large-part excess, of the excess in Prop. 2.3 (all must be <= 0 up to rounding):',worst)
