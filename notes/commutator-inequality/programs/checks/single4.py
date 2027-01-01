import numpy as np, itertools
x=np.array([1.,0.,-1.]); X=np.diag(x); L=1j*(x[:,None]-x[None,:]); rng=np.random.default_rng(0)
G=[complex(a,b) for a in range(-2,3) for b in range(-2,3)]
Q=np.array([q for q in itertools.product(G,repeat=3) if any(q)]); print(len(Q))
W=Q[:,:,None]*Q[:,None,:].conj(); out=[]
for p in [(5,9,5),(5,10,5),(6,11,6),(7,13,7),(8,15,8),(10,19,10),(1,2,1),(2,4,2),(3,6,3),(4,8,4),(3,5,3),(4,7,4),(10,20,10),(20,38,20)]:
    P=np.outer(p,p); A=P[None]+W; C=L*A; s=np.sort(abs(np.linalg.eigvalsh(C)),axis=1)[:,::-1]
    for l in (1,2,3,5,8,10,15,20,30,50):
        R=np.linalg.inv(A+l*np.eye(3)); T=l*R@C@R; T=(T+T.conj().transpose(0,2,1))/2; t=np.sort(abs(np.linalg.eigvalsh(T)),axis=1)[:,::-1]
        r=np.where(s[:,2]>1e-6,t[:,2]/(s[:,2]/(s[:,2]+l)+1e-300),0); i=np.argsort(-r)[:2]
        for j in i:
            if r[j]>1.004: out.append((r[j],p,l,Q[j].tolist(),s[j].round(5).tolist(),t[j].round(6).tolist()))
out.sort(key=lambda r:(max(r[1]),-r[0])); print(len(out))
for r in out[:10]: print(r)
out.sort(key=lambda r:-r[0])
for r in out[:5]: print('best',r)
