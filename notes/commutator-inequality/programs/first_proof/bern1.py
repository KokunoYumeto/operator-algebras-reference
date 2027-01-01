# a >= 0, x = x*, |x| <= 1, D = i[x,a]. Test: (1) 2 Tr(a E) >= Tr(|D| E) for every spectral projection E = 1(|D| > s); (2) sum_{j<=m} s_j(D)^2 <= sum_{j<=m} s_j(aD+Da);
# (3) for the top eigenvector eta of |D|: <i[x,g(a)] eta,eta> >= g(M), g = a^p, a/(1-a); (4) |[x,f(A)]| <= f(|[x,A]|) for f(A) = A/(1+A), A^r
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(1)
def rnd(n,k):
    g=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)); return g
def herm(g): return (g+g.conj().T)/2
w1=9;w2=9;w3={2:9,3:9,1.5:9};w4=0
for it in range(60000):
    n=rng.integers(2,7); k=rng.integers(1,n+1)
    b=rnd(n,k)*np.exp(rng.normal(size=(1,k))*rng.choice([0,1,2])); a=b@b.conj().T
    a/=np.linalg.norm(a,2)
    x=herm(rnd(n,n)); 
    t=rng.integers(3)
    if t==0: x/=np.linalg.norm(x,2)
    elif t==1:
        e,v=np.linalg.eigh(x); e=np.clip(e*rng.choice([1,3,10]),-1,1); x=(v*e)@v.conj().T
    else:
        e,v=np.linalg.eigh(x); e=np.linspace(-1,1,n); x=(v*e)@v.conj().T
    D=1j*(x@a-a@x); D=herm(D); d,V=np.linalg.eigh(D); o=np.argsort(-abs(d)); d=d[o]; V=V[:,o]
    aa=np.real(np.einsum('ij,ik,kj->j',V.conj(),a,V))
    S=np.cumsum(2*aa)-np.cumsum(abs(d)); w1=min(w1,S.min()/abs(d[0]))
    Z=a@D+D@a; s=np.linalg.svd(Z,compute_uv=False); w2=min(w2,(np.cumsum(s)-np.cumsum(d**2)).min()/d[0]**2)
    M=abs(d[0]); sg=np.sign(d[0]); eta=V[:,0]
    e,U=np.linalg.eigh(a); e=np.clip(e,0,None)
    for p in w3:
        ap=(U*e**p)@U.conj().T; val=sg*np.real(eta.conj()@(1j*(x@ap-ap@x))@eta); w3[p]=min(w3[p],val/M**p-1)
print('2Tr(aE)-Tr|D|E, smallest, relative:',w1); print('majorization, smallest, relative:',w2); print('test vector eta, <i[x,a^p]eta,eta>/M^p - 1:',w3)
