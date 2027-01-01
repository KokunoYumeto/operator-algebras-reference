import numpy as np, sympy as sp
s2=np.sqrt(2); c=1+s2; g=1/c; sig=np.sqrt(c)+np.sqrt(g)
t=np.concatenate([np.linspace(0,3,3000001),np.linspace(3,100,100001)])
low=np.maximum(sig-np.sqrt(2*t+g),0); up=1/np.sqrt(c*t**2+(1-t)**2*g)
print('sigma^2',sig**2,2+2*s2,'min of up-low',(up-low).min(),'at t=',t[(up-low).argmin()], 'second zero near 0:',(up-low)[0], (up-low)[1])
# with k=up:  (sigma-k)^2 <= 2t+g
print('k=up: min of 2t+g-(sigma-k)^2',(2*t+g-(sig-up)**2).min())
y=sp.symbols('y'); r2=sp.sqrt(2); C=sp.sqrt(1+r2); G=1/C; S=sp.symbols('S')
Q=sp.expand((sp.symbols('s')-y)**2*(y**4-r2*y**2+1)-r2)
# factor numerically
import numpy.polynomial.polynomial as P
q=P.polymul(P.polymul([sig,-1],[sig,-1]),[1,0,-s2,0,1]); q[0]-=s2
print('roots',P.polyroots(q),'sqrt c',np.sqrt(c),'sqrt g',np.sqrt(g),'sigma',sig)
# test of the main inequality on matrices for Ky Fan and Schatten norms, with |x| in the same norm
rng=np.random.default_rng(1); worst={}
def sv(y): return np.linalg.svd(y,compute_uv=False)
for it in range(60000):
    n=int(rng.integers(2,6)); k1=int(rng.integers(1,n+1)); k2=int(rng.integers(1,n+1)); 
    a=rng.normal(size=(n,k1))+1j*rng.normal(size=(n,k1)); a=a*np.exp(rng.normal(size=(1,k1))*rng.choice([0,1,2])); a=a@a.conj().T
    b=rng.normal(size=(n,k2))+1j*rng.normal(size=(n,k2)); b=b@b.conj().T*np.exp(rng.normal()); 
    if it%2: b=a
    kx=int(rng.integers(1,n+1)); x=(rng.normal(size=(n,kx))+1j*rng.normal(size=(n,kx)))@(rng.normal(size=(kx,n))+1j*rng.normal(size=(kx,n)))
    I=np.eye(n); fa=a@np.linalg.inv(I+a); fb=b@np.linalg.inv(I+b); z=sv(fa@x-x@fb); w=sv(a@x-x@b); u=sv(x)
    if w[0]<1e-9: continue
    for name,N in [('S%d'%m,(lambda v,m=m:v[:m].sum())) for m in range(1,n+1)]+[('p1.5',lambda v:(v**1.5).sum()**(1/1.5)),('p2',lambda v:np.sqrt((v**2).sum())),('p4',lambda v:(v**4).sum()**.25)]:
        r=N(w)/N(u); q0=N(z)/(N(u)*r/(1+r)); worst[name]=max(worst.get(name,0),q0)
print(worst)
