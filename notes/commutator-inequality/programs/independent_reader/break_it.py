# Attempt to break Theorem A, Theorem B (Ky Fan norms), Corollary 4.1 and Theorem C (matrix case)
# by maximizing the ratio left side / right side with exact gradients (L-BFGS), many starts, extreme scales.
# a = diag(alpha), b = diag(beta) without loss of generality; Y = x o F, Z = x o G (Schur products).
import numpy as np, sys, time
from scipy.optimize import minimize

rng = np.random.default_rng(20261223)

def funcs(kind):
    if kind == 'sqrt':   return (lambda t: np.sqrt(t), lambda t: 0.5/np.sqrt(np.maximum(t,1e-300)))
    if kind == 'pick':   return (lambda t: t/(1+t),    lambda t: 1/(1+t)**2)
    if kind == 'log':    return (lambda t: np.log1p(t), lambda t: 1/(1+t))
    if kind == 'pow01':  return (lambda t: t**0.1,      lambda t: 0.1*np.maximum(t,1e-300)**(-0.9))
    if kind == 'pow09':  return (lambda t: t**0.9,      lambda t: 0.9*np.maximum(t,1e-300)**(-0.1))
    raise ValueError

def unpack(v, n):
    la, lb = v[:n], v[n:2*n]
    x = (v[2*n:2*n+n*n] + 1j*v[2*n+n*n:]).reshape(n,n)
    return la, lb, x

def svd(M):
    return np.linalg.svd(M)

# objective: returns log ratio and gradient
def obj_kyfan(v, n, m, kind):
    # S_m(f(a)x - x f(b)) <= m |x| f( S_m(ax-xb)/(m|x|) ),  m = 1 is Theorem A
    f, df = funcs(kind)
    la, lb, x = unpack(v, n)
    al, be = np.exp(la), np.exp(lb)
    F = f(al)[:,None]-f(be)[None,:]; G = al[:,None]-be[None,:]
    Y, Z = x*F, x*G
    uy, sy, vy = svd(Y); uz, sz, vz = svd(Z); ux, sx, vx = svd(x)
    SY, SZ, X = sy[:m].sum(), sz[:m].sum(), sx[0]
    u = SZ/(m*X)
    val = np.log(SY) - np.log(m*X) - np.log(f(u))
    WY = uy[:,:m]@vy[:m,:]        # d S_m = Re tr(W^* dY)
    WZ = uz[:,:m]@vz[:m,:]
    WX = np.outer(ux[:,0], vx[0,:])
    r = df(u)/f(u)
    # d val = Re<WY,dY>/SY - r*( Re<WZ,dZ>/(m X) - u Re<WX,dx>/X ) - Re<WX,dx>/X
    gx = WY*F/SY - r*(WZ*G/(m*X) - u*WX/X) - WX/X
    ty = np.real(np.conj(WY)*x)/SY; tz = np.real(np.conj(WZ)*x)*r/(m*X)
    gla = (ty.sum(1)*df(al) - tz.sum(1))*al
    glb = -(ty.sum(0)*df(be) - tz.sum(0))*be
    g = np.concatenate([gla, glb, gx.real.ravel(), gx.imag.ravel()])
    return -val, -g

def obj_squares(v, n, m, kind=None):
    # sum_{j<=m} s_j(ax-xb)^2 <= |x| sum_{j<=m} s_j(a^2x-xb^2)
    la, lb, x = unpack(v, n)
    al, be = np.exp(la), np.exp(lb)
    G = al[:,None]-be[None,:]; H = (al**2)[:,None]-(be**2)[None,:]
    Z, D = x*G, x*H
    uz, sz, vz = svd(Z); ud, sd, vd = svd(D); ux, sx, vx = svd(x)
    A, B, X = (sz[:m]**2).sum(), sd[:m].sum(), sx[0]
    val = np.log(A)-np.log(B)-np.log(X)
    WZ = (uz[:,:m]*(2*sz[:m]))@vz[:m,:]; WD = ud[:,:m]@vd[:m,:]; WX = np.outer(ux[:,0], vx[0,:])
    gx = WZ*G/A - WD*H/B - WX/X
    tz = np.real(np.conj(WZ)*x)/A; td = np.real(np.conj(WD)*x)/B
    gla = (tz.sum(1) - td.sum(1)*2*al)*al
    glb = -(tz.sum(0) - td.sum(0)*2*be)*be
    return -val, -np.concatenate([gla, glb, gx.real.ravel(), gx.imag.ravel()])

def obj_C(v, n, p, kind=None):
    # ||ax-xb||_{2p}^2 <= |x| ||a^2x-xb^2||_p
    la, lb, x = unpack(v, n)
    al, be = np.exp(la), np.exp(lb)
    G = al[:,None]-be[None,:]; H = (al**2)[:,None]-(be**2)[None,:]
    Z, D = x*G, x*H
    uz, sz, vz = svd(Z); ud, sd, vd = svd(D); ux, sx, vx = svd(x)
    X = sx[0]; z0, d0 = sz[0], sd[0]
    a_ = ((sz/z0)**(2*p)).sum(); b_ = ((sd/d0)**p).sum()
    val = 2*(np.log(z0)+np.log(a_)/(2*p)) - np.log(d0) - np.log(b_)/p - np.log(X)
    WZ = (uz*(2*(sz/z0)**(2*p-1)/(a_*z0)))@vz
    WD = (ud*((sd/d0)**(p-1)/(b_*d0)))@vd
    WX = np.outer(ux[:,0], vx[0,:])
    gx = WZ*G - WD*H - WX/X
    tz = np.real(np.conj(WZ)*x); td = np.real(np.conj(WD)*x)
    gla = (tz.sum(1) - td.sum(1)*2*al)*al
    glb = -(tz.sum(0) - td.sum(0)*2*be)*be
    return -val, -np.concatenate([gla, glb, gx.real.ravel(), gx.imag.ravel()])

def start(n):
    sc = rng.choice([0.3, 1.0, 3.0, 8.0])
    la, lb = rng.normal(size=n)*sc, rng.normal(size=n)*sc
    if rng.random() < 0.3: lb = la.copy()
    x = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    t = rng.random()
    if t < 0.25: x = x*np.exp(rng.normal(size=(n,n))*2)
    elif t < 0.45:
        u,_,w = np.linalg.svd(x); x = u@w
    elif t < 0.6: x = x + x.conj().T
    return np.concatenate([la, lb, x.real.ravel(), x.imag.ravel()])

def gradcheck():
    for fun, args in [(obj_kyfan,(3,2,'log')),(obj_squares,(3,2)),(obj_C,(3,1.7))]:
        v = start(3); f0,g = fun(v,*args); h=1e-6
        num = np.array([(fun(v+h*e,*args)[0]-fun(v-h*e,*args)[0])/(2*h) for e in np.eye(len(v))])
        print(fun.__name__,'gradient error',np.abs(num-g).max(), 'size', np.abs(g).max())

def run(fun, args_list, dims, starts, label):
    for args in args_list:
        for n in dims:
            if fun is not obj_C and args[0] > n: continue
            best = -np.inf; bestv=None; rbest=-np.inf
            for _ in range(starts):
                v = start(n)
                try:
                    f0,_g = fun(v, n, *args); rbest = max(rbest, np.exp(-f0))
                    r = minimize(fun, v, args=(n,)+tuple(args), jac=True, method='L-BFGS-B',
                                 bounds=[(-25,25)]*(2*n)+[(None,None)]*(2*n*n), options=dict(maxiter=400))
                    val = np.exp(-r.fun)
                except (np.linalg.LinAlgError, FloatingPointError, ValueError):
                    continue
                if np.isfinite(val) and val > best: best, bestv = val, r.x
            la, lb, x = unpack(bestv, n)
            print(f"{label} args={args} n={n}: best random {rbest:.6f}, best after optimization {best:.12f}", flush=True)

if __name__ == '__main__':
    np.seterr(all='ignore')
    gradcheck()
    t0 = time.time()
    S = int(sys.argv[1]) if len(sys.argv)>1 else 30
    kinds = ['sqrt','pick','log','pow01','pow09']
    run(obj_kyfan, [(1,k) for k in kinds], [2,3,4,6], S, 'Theorem A')
    print('time', time.time()-t0, flush=True)
    run(obj_kyfan, [(m,k) for m in (2,3) for k in kinds], [2,3,4,6], S, 'Theorem B, Ky Fan')
    print('time', time.time()-t0, flush=True)
    run(obj_squares, [(m,) for m in (1,2,3)], [2,3,4,6], S, 'Corollary 4.1')
    print('time', time.time()-t0, flush=True)
    run(obj_C, [(p,) for p in (1.0,1.25,2.0,5.0)], [2,3,4,6], S, 'Theorem C')
    print('time', time.time()-t0, flush=True)
