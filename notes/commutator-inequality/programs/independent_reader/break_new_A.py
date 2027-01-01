# Attempt to break the new Theorem A: |||f(a)x - x f(b)||| <= |||x||| ( f(|||ax-xb|||/|||x|||) - f(0) ) for Ky Fan norms S_m (m = n is the
# trace norm), |||x||| in the SAME norm; also Schatten p-norms and norms sum alpha_j s_j. Exact gradients, L-BFGS, many starts, extreme scales.
import numpy as np, sys, time
from scipy.optimize import minimize
seed=int(sys.argv[2]) if len(sys.argv)>2 else 1
rng=np.random.default_rng(1000+seed)
F={'pick':(lambda t:t/(1+t),lambda t:1/(1+t)**2),'sqrt':(np.sqrt,lambda t:0.5/np.sqrt(np.maximum(t,1e-300))),'log':(np.log1p,lambda t:1/(1+t)),
   'pow01':(lambda t:t**0.1,lambda t:0.1*np.maximum(t,1e-300)**(-0.9))}
def norm_and_dual(M,kind):
    # value and gradient matrix W with d||M|| = Re tr(W^* dM)
    u,s,v=np.linalg.svd(M)
    if kind[0]=='kf': m=kind[1]; return s[:m].sum(), u[:,:m]@v[:m,:]
    if kind[0]=='sch':
        p=kind[1]; s0=s[0]; t=(s/s0)**p; n=s0*t.sum()**(1/p); return n,(u*((s/n)**(p-1)))@v
    if kind[0]=='al': al=kind[1]; return (al*s).sum(),(u*al)@v
def obj(v,n,kind,fk):
    f,df=F[fk]
    la,lb=v[:n],v[n:2*n]; x=(v[2*n:2*n+n*n]+1j*v[2*n+n*n:]).reshape(n,n)
    al,be=np.exp(la),np.exp(lb)
    Fm=f(al)[:,None]-f(be)[None,:]; G=al[:,None]-be[None,:]
    ny,WY=norm_and_dual(x*Fm,kind); nz,WZ=norm_and_dual(x*G,kind); nx,WX=norm_and_dual(x,kind)
    u=nz/nx; val=np.log(ny)-np.log(nx)-np.log(f(u)); r=df(u)/f(u)
    gx=WY*Fm/ny-WX/nx-r*(WZ*G/nx-u*WX/nx)
    ty=np.real(np.conj(WY)*x)/ny; tz=np.real(np.conj(WZ)*x)*r/nx
    gla=(ty.sum(1)*df(al)-tz.sum(1))*al; glb=-(ty.sum(0)*df(be)-tz.sum(0))*be
    return -val,-np.concatenate([gla,glb,gx.real.ravel(),gx.imag.ravel()])
def start(n):
    sc=rng.choice([0.3,1.0,3.0,8.0]); la,lb=rng.normal(size=n)*sc,rng.normal(size=n)*sc
    if rng.random()<0.3: lb=la.copy()
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); t=rng.random()
    if t<0.25: x=x*np.exp(rng.normal(size=(n,n))*2)
    elif t<0.45: q,_,w=np.linalg.svd(x); x=q@w
    elif t<0.6: x=x+x.conj().T
    elif t<0.75: x=np.outer(x[:,0],x[1,:])+0.05*x
    return np.concatenate([la,lb,x.real.ravel(),x.imag.ravel()])
np.seterr(all='ignore'); S=int(sys.argv[1]) if len(sys.argv)>1 else 20; t0=time.time()
v=start(3)
for kind in [('kf',2),('sch',1.5),('al',np.array([3.,1.,.5]))]:
    f0,g=obj(v,3,kind,'log'); h=1e-6; num=np.array([(obj(v+h*e,3,kind,'log')[0]-obj(v-h*e,3,kind,'log')[0])/(2*h) for e in np.eye(len(v))]); print('gradient error',kind[0],np.abs(num-g).max())
worst=0
for n in (2,3,4,5,6):
    kinds=[('kf',m) for m in range(1,n+1)]+[('sch',1.3),('sch',3.0),('al',np.sort(rng.random(n))[::-1])]
    for kind in kinds:
        for fk in ('pick','sqrt','log','pow01'):
            best=-np.inf; hi=0; cnt=0
            for _ in range(S):
                try: r=minimize(obj,start(n),args=(n,kind,fk),jac=True,method='L-BFGS-B',bounds=[(-25,25)]*(2*n)+[(None,None)]*(2*n*n),options=dict(maxiter=500))
                except Exception: continue
                if np.isfinite(r.fun):
                    cnt+=1; val=np.exp(-r.fun); hi+=val>0.999; best=max(best,val)
            worst=max(worst,best); lab=kind[0]+(str(kind[1]) if kind[0]!='al' else '')
            print(f"n={n} norm={lab}{' = trace norm' if kind==('kf',n) else ''} f={fk}: max quotient {best:.12f} (starts {cnt}, above 0.999: {hi})",flush=True)
print('largest quotient of all:',repr(worst),' time',time.time()-t0)
