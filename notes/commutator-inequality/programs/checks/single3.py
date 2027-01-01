import numpy as np, itertools
x=np.diag([1.,0.,-1.]); out=[]
def test(A,l):
    if np.linalg.eigvalsh(A)[0]<-1e-9: return 0
    C=1j*(x@A-A@x); s=np.sort(abs(np.linalg.eigvalsh(C)))[::-1]
    if s[2]<1e-7: return 0
    R=np.linalg.inv(A+l*np.eye(3)); t=np.sort(abs(np.linalg.eigvalsh(l*R@C@R)))[::-1]; return t[2]/(s[2]/(s[2]+l)),s,t
for v in ((1,2,1),(1,2,-1),(2,4,2),(1,1,1)):
  for N in (10,30,100,1000):
    for d in itertools.product((0,1),(0,1),(0,1)):
      for im in itertools.product((-1,0,1),repeat=3):
        B=np.diag(np.array(d,float)).astype(complex); B[0,1]+=1j*im[0]; B[1,0]-=1j*im[0]; B[0,2]+=1j*im[1]; B[2,0]-=1j*im[1]; B[1,2]+=1j*im[2]; B[2,1]-=1j*im[2]
        A=N*np.outer(v,v)+B
        for l in (1,2,3,5,8,10):
            r=test(A,l)
            if r and r[0]>1.012: out.append((r[0],v,N,d,im,l,r[1].round(5).tolist(),r[2].round(5).tolist()))
out.sort(key=lambda r:(r[2],-r[0])); print(len(out))
for r in out[:12]: print(r)
out.sort(key=lambda r:-r[0])
for r in out[:6]: print('best',r)
