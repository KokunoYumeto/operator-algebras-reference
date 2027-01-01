# Exact check of Lemma 2.2, of the formulas in the proof of Proposition 2.3 and of Remark 2.4 (sympy, numbers in Q(sqrt 2)).
import sympy as sp
t,h,K,tau,al,be=sp.symbols('t h K tau alpha beta',real=True)
s2=sp.sqrt(2); q=s2-1
print('1/q =',sp.radsimp(1/q),'  1/q - q =',sp.radsimp(1/q-q))
D=1+q*t+t**2; m=1/D
id1=sp.expand(D**2-t**2*sp.radsimp(1/q**2)-(1-t)**2 - t*(1-t)**2*(2*s2+t)); print('identity 1:',sp.simplify(id1))
id2=sp.expand(q*(2*t+q)*D**2-(s2*D-1)**2 - t*(1-t)**2*((6*s2-8)+(9-6*s2)*t+(2*s2-2)*t**2)); print('identity 2:',sp.simplify(id2))
print('coefficients:',[sp.N(c) for c in (2*s2,1,6*s2-8,9-6*s2,2*s2-2)])
n=m-1/s2; R=t+m/(s2*q)-1/(4*q)
print('(2.3) first equality:',sp.simplify(2*R-n**2/q-(2*t+1/q-(s2-m)**2/q)))
# kernels: left variable alpha (spectral value of a), right variable beta (of b); y has the kernel alpha - beta relative to x
M=lambda v:1/(1+q*v+v**2); N_=lambda v:M(v)-1/s2; Rf=lambda v:v+M(v)/(s2*q)-1/(4*q); P=lambda v:v*M(v)/q; Rr=lambda v:(1-v)*M(v)
print('z = p x r - r x p :',sp.simplify(M(al)*M(be)*(al-be)/q-(P(al)*Rr(be)-Rr(al)*P(be))))
print('ay+yb+z formula  :',sp.simplify(al+be+M(al)*M(be)/q-(Rf(al)+Rf(be)+N_(al)*N_(be)/q)))
print('y-h(ay+yb+z) formula:',sp.simplify(1-h*(al+be+M(al)*M(be)/q)-((1-h*Rf(al))*(1-h*Rf(be))-h/q*N_(al)*N_(be)-h**2*Rf(al)*Rf(be))))
# |R| <= K+2 on [0,K]
import numpy as np
T=np.concatenate([np.linspace(0,50,500001),np.logspace(1.7,8,1000)]); qf=float(q); mm=1/(1+qf*T+T*T); RR=T+mm/(2**.5*qf)-1/(4*qf)
print('min(R-t), max(R-t):',(RR-T).min(),(RR-T).max(),' min R:',RR.min())
print('max of (t^2/q^2+(1-t)^2)m^2:',((T**2/qf**2+(1-T)**2)*mm**2).max(),' min of 2R-n^2/q:',(2*RR-(mm-2**-.5)**2/qf).min())
