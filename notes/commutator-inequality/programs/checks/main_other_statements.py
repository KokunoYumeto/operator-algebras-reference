import numpy as np, time
a=np.array([[5,6-4j,1-4j],[6+4j,12,6-4j],[1+4j,6+4j,5]]); x=np.diag([1.,0,-1]); v=np.array([1,2,1]); w=np.array([1,1+1j,1j])
print('a = vv*+4ww*:',np.allclose(a,np.outer(v,v)+4*np.outer(w,w.conj()))); 
f=lambda t:t/(t+8)
def fun(h,g): e,u=np.linalg.eigh(h); e=np.maximum(e,0); return (u*g(e))@u.conj().T
c=1j*(x@a-a@x); print('char. polynomial',np.round(np.poly(c).real,6),'zeros',np.round(np.linalg.eigvalsh(c),4)); s=np.linalg.svd(a@x-x@a,compute_uv=False); fa=fun(a,f); s2=np.linalg.svd(fa@x-x@fa,compute_uv=False); print('singular values',np.round(s,5),'f of them',np.round(f(s),5),'of [f(a),x]',np.round(s2,5))
rng=np.random.default_rng(7); T0=time.time(); w1=w2=w3=-9; n1=0
while time.time()-T0<22:
    n=int(rng.integers(2,6)); g=lambda: rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    u,_=np.linalg.qr(g()); vv,_=np.linalg.qr(g()); ea=np.exp(rng.normal(0,1.8,n))*(rng.random(n)<.8); eb=np.exp(rng.normal(0,1.8,n))*(rng.random(n)<.8); A=(u*ea)@u.conj().T; B=(vv*eb)@vv.conj().T
    X=g(); X/=np.linalg.norm(X,2)
    if rng.random()<.5: X,_=np.linalg.qr(g()); X=X@np.diag(rng.random(n)**.2)
    S=np.linalg.svd(A@X-X@B,compute_uv=False); Q=np.linalg.svd(A@A@X-X@B@B,compute_uv=False)
    w1=max(w1,np.max(np.cumsum(S**2)-np.cumsum(Q))/max(1,Q.sum()))
    p=rng.choice([1,1.5,2,3,5]); w2=max(w2,(S**(2*p)).sum()**(1/p)/max(1e-12,(Q**p).sum()**(1/p)))
    H=(X+X.conj().T)/2; H/=np.linalg.norm(H,2); N=np.linalg.norm(A@H-H@A,2); C=1j*(A@H-H@A)
    for _ in range(20):
        ps=rng.normal(size=n)+1j*rng.normal(size=n); ps=ps*np.exp(rng.normal(0,1.5,n)); ps/=np.linalg.norm(ps); E=(ps.conj()@A@ps).real
        if N>1e-9 and E<=N/2: w3=max(w3,abs((ps.conj()@C@ps).real)/(2*np.sqrt(max(E*(N-E),1e-300))))
    n1+=1
print(n1,'cases; partial sums (must be <= 0):',w1,'; Theorem B quotient (<= 1):',w2,'; Corollary on states quotient (<= 1):',w3)
