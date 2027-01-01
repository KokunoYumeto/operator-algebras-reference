"""Numerical controls for the inequalities of the paper, and the example in exact arithmetic. No proof uses them.
Claude Opus 5.6 (Anthropic) at effort max, 23 December 2026. Run: python all_statements.py"""
import numpy as np, sympy as sp
rng=np.random.default_rng(20261223); q=np.sqrt(2)-1
F={'t^.5':lambda t:t**.5,'t^.2':lambda t:t**.2,'t^.9':lambda t:t**.9,'log(1+t)':np.log1p,'t/(1+t)':lambda t:t/(1+t)}
def gauss(n,k): return rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
def psd(n):
    k=int(rng.integers(1,n+1)); b=gauss(n,k)*np.exp(rng.normal(size=(1,k))*rng.choice([0,1,2])); return b@b.conj().T
def fun(f,a):
    e,u=np.linalg.eigh(a); return (u*f(np.clip(e,0,None)))@u.conj().T
sv=lambda y:np.linalg.svd(y,compute_uv=False); w={}
def rec(k,v): w[k]=max(w.get(k,-9e9),float(v))
def norms(n):
    N={'S_%d'%m:(lambda s,m=m:s[:m].sum()) for m in range(1,n+1)}
    for p in (1.,1.5,2.,4.): N['p=%g'%p]=lambda s,p=p:(s**p).sum()**(1/p)
    return N
m_=lambda t:1/(1+q*t+t*t)
# Lemma 2.2 and (2.3)
t=np.concatenate([np.linspace(0,5,500001),np.logspace(.7,6,5001)]); rec('(2.1)',((t**2/q**2+(1-t)**2)*m_(t)**2).max()); rec('(2.2)',((np.sqrt(2)-m_(t))**2/(q*(2*t+q))).max())
R=t+m_(t)/(np.sqrt(2)*q)-1/(4*q); n_=m_(t)-1/np.sqrt(2); rec('(2.3), 2/(2R-n^2/q)',(2/(2*R-n_**2/q)).max()); rec('|R|-t-2 (at most 0)',(abs(R)-t-2).max())
T=sp.symbols('t'); r2=sp.sqrt(2); D=1+(r2-1)*T+T**2
assert sp.simplify(sp.expand(D**2-T**2*(r2+1)**2-(1-T)**2-T*(1-T)**2*(2*r2+T)))==0
assert sp.simplify(sp.expand((r2-1)*(2*T+r2-1)*D**2-(r2*D-1)**2-T*(1-T)**2*((6*r2-8)+(9-6*r2)*T+(2*r2-2)*T**2)))==0; print('both identities in the proof of Lemma 2.2: exact')
for it in range(20000):
    n=int(rng.integers(2,6)); a,b=psd(n),psd(n); k=int(rng.integers(1,n+1)); x=gauss(n,k)@gauss(k,n)
    if it%5==0: x=np.linalg.qr(gauss(n,n))[0]
    if it%3==0: b=a
    y=a@x-x@b; sy,sx=sv(y),sv(x); NN=norms(n)
    if sy[0]<1e-8*(np.linalg.norm(a,2)+np.linalg.norm(b,2))*sx[0]: continue
    fs={nm:sv(fun(f,a)@x-x@fun(f,b)) for nm,f in F.items()}
    for nn,N in NN.items():
        key='S_m, m=1' if nn=='S_1' else ('S_m, m>1' if nn[0]=='S' else nn)
        for nm,f in F.items(): rec('Theorem A, %s, %s'%(key,nm),N(fs[nm])/(N(sx)*f(N(sy)/N(sx))))
    # Proposition 2.3 with its constant
    K=max(np.linalg.norm(a,2),np.linalg.norm(b,2))
    for tau in (N(sy)/N(sx),K*np.exp(2*rng.normal())):
        h=np.exp(-3*rng.exponential())/K; s=sv(y-h*(a@a@x-x@b@b))
        for nn,N in NN.items(): rec('Proposition 2.3',N(s)/((1-2*tau*h)*N(sy)+tau**2*h*N(sx)+2*h*h*(K+2*tau)**2*N(sy)))
    # functionals
    ro=psd(n); ro=ro/np.trace(ro).real; e=sv(a@ro-ro@a).sum()
    if e>1e-9*K:
        for nm,f in F.items(): rec('Section 3.1 (states), '+nm,sv(fun(f,a)@ro-ro@fun(f,a)).sum()/f(e))
    X=x/sx[0]; Y=y/sx[0]; s=sy/sx[0]; eps=rng.exponential(); I=np.eye(n)
    rec('Corollary 3.1, log',sv(fun(np.log,a+eps*I)@X-X@fun(np.log,b+eps*I))[0]/np.log(1+s[0]/eps))
    # Section 5: square roots, a and b are the roots
    z=sv(a@a@X-X@b@b)
    for p in (1.,1.3,2.,5.): rec('Theorem B, p=%g'%p,(s**(2*p)).sum()**(1/p)/(z**p).sum()**(1/p))
    for m in range(1,n+1): rec('Proposition 5.3',(s[:m]**2).sum()/z[:m].sum())
    aq,bq=fun(lambda r:r**.25,a),fun(lambda r:r**.25,b); l=sv(aq@X-X@bq)
    for p in (1.,2.): rec('Remark 5.2, r=1/4, p=%g'%p,(l**(4*p)).sum()**(1/p)/(s**p).sum()**(1/p))
    # Section 4
    H=(X+X.conj().T)/2; c=1j*(H@a-a@H); M=np.linalg.norm(c,2)
    if M>1e-8*K:
        L,u=np.linalg.eigh(c); v=u[:,-1] if L[-1]>=-L[0] else u[:,0]; rec('Lemma 4.2, |c|/(2 omega(b))',M/(2*np.real(v.conj()@a@v)))
        for th in rng.uniform(0,np.pi/2,size=4):
            v=np.linalg.eigh(np.cos(th)*c/M-np.sin(th)*a/K)[1][:,-1]; E=np.real(v.conj()@a@v)
            if 1e-9*M<E<=M/2: rec('Corollary 4.3',abs(np.real(v.conj()@c@v))/(2*np.sqrt(E*(M-E))))
print('largest value of (left side)/(right side); at most 1 is claimed')
for k in sorted(w): print('  %-48s %.10f'%(k,w[k]))
for it in range(3):      # the formula in the proof of Lemma 4.1
    fr=rng.uniform(-2,2,size=5); co=rng.normal(size=5); ph=rng.uniform(0,6,size=5); g=lambda t:(co*np.cos(np.multiply.outer(t,fr)+ph)).sum(-1); dg=lambda t:(-co*fr*np.sin(np.multiply.outer(t,fr)+ph)).sum(-1)
    t0,th=rng.normal(),rng.uniform(.1,3); k=np.arange(-200000,200001); print('formula in Lemma 4.1:',.5*dg(t0)*np.sin(th)-g(t0)*np.cos(th),(np.where(k%2==0,-1.,1.)*np.sin(th)**2/(k*np.pi-th)**2*g(t0+(k*np.pi-th)/2)).sum())
I=sp.I; a=sp.Matrix([[5,6-4*I,1-4*I],[6+4*I,12,6-4*I],[1+4*I,6+4*I,5]]); x=sp.diag(1,0,-1); v=sp.Matrix([1,2,1]); u=sp.Matrix([1,1+I,I]); L=sp.symbols('L')
assert sp.simplify(a-(v*v.T+4*u*u.H))==sp.zeros(3,3); c=I*(x*a-a*x); P=sp.expand(c.charpoly(L).as_expr()); print('Example 6.1: characteristic polynomial of i[x,a]:',P)
B=a*(a+8*sp.eye(3)).inv(); d=(I*(x*B-B*x)).applyfunc(sp.nsimplify).applyfunc(sp.simplify); Pd=sp.expand(sp.simplify(d.charpoly(L).as_expr())); print('of i[x,f(a)]:',Pd)
z=sp.Poly(P,L).nroots(n=20); zd=sp.Poly(Pd,L).nroots(n=20); m=min(abs(r) for r in z); print(z,zd); print('f of the smallest singular value of [a,x]:',m/(m+8),' smallest singular value of [f(a),x]:',min(abs(r) for r in zd))
