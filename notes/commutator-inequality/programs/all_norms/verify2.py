import sympy as sp, numpy as np
t=sp.symbols('t',nonnegative=True); r=sp.sqrt(2); q=r-1; D=1+q*t+t**2
e1=sp.expand(sp.simplify(D**2-(t/q)**2-(1-t)**2-t*(1-t)**2*(t+2*r)))
e2=sp.expand(sp.simplify(q*(2*t+q)*D**2-(r*D-1)**2-t*(1-t)**2*((6*r-8)+(9-6*r)*t+(2*r-2)*t**2)))
print('identity 1:',sp.simplify(e1),' identity 2:',sp.simplify(e2)); print([sp.N(v) for v in (6*r-8,9-6*r,2*r-2)])
# test of the key estimate |y-h(a^2x-xb^2)| <= (1-2 tau h)|y| + tau^2 h |x| + C h^2  in several norms, as h->0: derivative
rng=np.random.default_rng(3); Q=np.sqrt(2)-1
def fun(f,a):
    w,u=np.linalg.eigh(a); return (u*f(np.clip(w,0,None)))@u.conj().T
def rnd(n,k): return rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
sv=lambda y:np.linalg.svd(y,compute_uv=False)
bad=-9
for it in range(20000):
    n=int(rng.integers(2,6)); a=rnd(n,int(rng.integers(1,n+1))); a=a@a.conj().T*np.exp(rng.normal()); b=rnd(n,int(rng.integers(1,n+1))); b=b@b.conj().T*np.exp(rng.normal())
    k=int(rng.integers(1,n+1)); x=rnd(n,k)@rnd(k,n); tau=np.exp(rng.normal()*1.5); y=a@x-x@b
    m=lambda v:1/(1+Q*v/tau+(v/tau)**2)
    z=tau/Q*fun(m,a)@y@fun(m,b)      # tau^2 * p(a/tau) x r(b/tau) - ...
    p=lambda v:(v/tau)*m(v)/Q; rr=lambda v:(1-v/tau)*m(v)
    z2=tau**2*(fun(p,a)@x@fun(rr,b)-fun(rr,a)@x@fun(p,b)); assert np.allclose(z,z2)
    for N in [lambda s,j=j:s[:j].sum() for j in range(1,n+1)]+[lambda s:np.sqrt((s**2).sum())]:
        assert N(sv(z))<=tau**2*N(sv(x))*(1+1e-9)
        h=1e-5/(np.linalg.norm(a,2)+np.linalg.norm(b,2)+tau); G=a@y+y@b+z
        lhs=(N(sv(y-h*G))/N(sv(y))-1)/h; bad=max(bad,(lhs+2*tau)/tau)
print('largest value of (d/dh |y-hG|/|y| + 2 tau)/tau (should be <= 0 up to O(h)):',bad)
