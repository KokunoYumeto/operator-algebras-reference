# Steps of the proof. A >= 0, x = x*, |x| <= 1, C = i[x,A], N = |C|. For unit vectors xi, al = <A xi,xi>, V = |(A-al)xi|^2:
# (L1) al <= N/2  =>  <C xi,xi> <= 2 sqrt(al (N-al));  (L2) <C xi,xi> <= 2 sqrt(V);  (OP) C <= N/(1+sN) (1+sA)^2 for all s > 0;  (T) |[x,f(A)]| <= f(|[x,A]|)
import numpy as np
rng=np.random.default_rng(5); w=dict(L1=9.,L2=9.,OP=9.,T=0.)
def herm(g): return (g+g.conj().T)/2
cnt=0
for it in range(60000):
    n=int(rng.integers(2,8)); k=int(rng.integers(1,n+1))
    b=(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))*np.exp(rng.normal(size=(1,k))*rng.choice([0,1,2,4])); A=b@b.conj().T
    x=herm(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); e,v=np.linalg.eigh(x)
    t=rng.integers(3); e=e/abs(e).max() if t==0 else (np.clip(e*rng.choice([1,3,10]),-1,1) if t==1 else np.linspace(-1,1,n)); x=(v*e)@v.conj().T
    C=herm(1j*(x@A-A@x)); d,U=np.linalg.eigh(C); N=max(d[-1],-d[0]); 
    if N<1e-9: continue
    # test vectors: random, eigenvectors of C, vectors near the kernel of A, optimal ones of C - mu(1+sA)^2
    X=[U[:,-1],U[:,0]]+[ (lambda g:g/np.linalg.norm(g))(rng.normal(size=n)+1j*rng.normal(size=n)) for _ in range(4)]
    for s in np.exp(rng.normal(size=3)*2)/N:
        Q=np.eye(n)+s*A; mu=N/(1+s*N); W=herm(mu*Q@Q-C); q,Y=np.linalg.eigh(W); w['OP']=min(w['OP'],q[0]/max(abs(q).max(),N)); X.append(Y[:,0])
        Qi=np.linalg.inv(Q); X.append((lambda g:g/np.linalg.norm(g))(Qi@np.linalg.eigh(herm(Qi@C@Qi))[1][:,-1]))
    for xi in X:
        al=np.real(xi.conj()@A@xi); V=np.linalg.norm(A@xi-al*xi)**2; c=np.real(xi.conj()@C@xi); cnt+=1
        if al<=N/2: w['L1']=min(w['L1'],(2*np.sqrt(max(al,0)*(N-al))-c)/N)
        w['L2']=min(w['L2'],(2*np.sqrt(V)-c)/N)
    la,Z=np.linalg.eigh(A); la=np.clip(la,0,None)
    for f in (lambda t:t**0.5,lambda t:t**0.2,lambda t:t**0.9,np.log1p,lambda t:t/(1+t)):
        fA=(Z*f(la))@Z.conj().T; w['T']=max(w['T'],np.linalg.norm(x@fA-fA@x,2)/f(N))
print(cnt,'vectors; smallest slack (>= -1e-10 wanted):',{k:v for k,v in w.items() if k!='T'},'; largest quotient |[x,f(A)]|/f(|[x,A]|):',w['T'])
