# The special case in Section 1.3 of paper_v7.tex: ay+yb = a^2x-xb^2 = 2y - (x(1-b)^2 - (1-a)^2 x), norm of the bracket <= ||x|| for spectra in [0,2].
import sympy as sp, numpy as np
A,B,X=sp.symbols('a b x',commutative=False); y=A*X-X*B
print('identity:',sp.expand(A*y+y*B-(A**2*X-X*B**2)),sp.expand(A**2*X-X*B**2-(2*y-(X*(1-B)**2-(1-A)**2*X))))
rng=np.random.default_rng(3); w=0
for _ in range(20000):
    n=rng.integers(2,6); al,be=2*rng.beta(.3,.3,size=n),2*rng.beta(.3,.3,size=n)
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); z=x*((1-be)[None,:]**2-(1-al)[:,None]**2)
    for k in (1,2,n):
        s=lambda M:np.linalg.svd(M,compute_uv=False)[:k].sum()
        w=max(w,s(z)/s(x))
print('largest ||bracket||/||x|| (Ky Fan norms):',w)
