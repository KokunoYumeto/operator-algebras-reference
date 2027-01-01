# small integer examples with s_3([x,f(A)]) > f(s_3([x,A])), f(t)=t/(1+t) (or t/(t+l)); x=diag, |x|<=1, A>=0 integer 3x3
import numpy as np, itertools
best=[]
rng=np.random.default_rng(1)
for it in range(400000):
    b=rng.integers(-3,4,size=(3,3))+(1j*rng.integers(-3,4,size=(3,3)) if it%2 else 0)
    A=(b@b.conj().T); x=np.diag([1.,rng.choice([-1,-.5,0,.5,1/3,-1/3]),-1.]); C=1j*(x@A-A@x)
    s=np.sort(abs(np.linalg.eigvalsh(C)))[::-1]
    if s[2]<1e-9: continue
    for l in (1,2,5,10):
        R=np.linalg.inv(A+l*np.eye(3)); T=l*R@C@R; t=np.sort(abs(np.linalg.eigvalsh(T)))[::-1]
        q=t[2]/(s[2]/(s[2]+l)); best.append((q,l,b.tolist(),np.diag(x).tolist(),s.tolist(),t.tolist()))
    if len(best)>200000: best=sorted(best,key=lambda r:-r[0])[:200]
best=sorted(best,key=lambda r:-r[0])[:200]
for r in best[:5]: print(r)
# prefer small real ones
real=[r for r in best if np.isrealobj(np.array(r[2])) or abs(np.array(r[2]).imag).max()==0]
real=sorted(real,key=lambda r:(abs(np.array(r[2])).sum()))
for r in real[:6]: print('real',r)
small=sorted([r for r in best],key=lambda r:abs(np.array(r[2])).sum())
for r in small[:4]: print('small',r)
