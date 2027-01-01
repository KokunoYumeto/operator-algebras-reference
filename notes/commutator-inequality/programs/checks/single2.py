import numpy as np, sympy as sp
from scipy.optimize import minimize
rng=np.random.default_rng(3)
def mats(p):
    x=np.diag(np.sin(p[:3])); b=(p[3:12].reshape(3,3)+1j*p[12:21].reshape(3,3)); return x,b@b.conj().T
def q(p,l=1.0):
    x,A=mats(p); C=1j*(x@A-A@x); R=np.linalg.inv(A+l*np.eye(3)); T=l*R@C@R
    s=np.sort(abs(np.linalg.eigvalsh(C)))[::-1]; t=np.sort(abs(np.linalg.eigvalsh(T)))[::-1]
    return t[2]/(s[2]/(s[2]+l)+1e-300) if s[2]>1e-6 else 0
best=(0,None)
for it in range(60):
    p=rng.normal(size=21)*1.0; r=minimize(lambda v:-q(v),p,method='Nelder-Mead',options=dict(maxiter=20000,maxfev=20000,xatol=1e-9,fatol=1e-12,adaptive=True))
    if -r.fun>best[0]: best=(-r.fun,r.x); print(it,-r.fun,flush=True)
x,A=mats(best[1]); np.set_printoptions(precision=4,suppress=True); print(np.diag(x)); 
o=np.argsort(np.diag(x))[::-1]; A=A[np.ix_(o,o)]; x=np.diag(np.diag(x)[o]); ph=np.array([1,np.exp(1j*np.angle(A[0,1])),np.exp(1j*np.angle(A[0,2]))]); A=np.diag(ph)@A@np.diag(ph.conj()); print(np.diag(x)); print(A); print('eig A',np.linalg.eigvalsh(A)); C=1j*(x@A-A@x); print('C eig',np.linalg.eigvalsh(C)); R=np.linalg.inv(A+np.eye(3)); print('T eig',np.linalg.eigvalsh(R@C@R))
