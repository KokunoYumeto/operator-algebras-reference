"""The generator -G of 1-exp(-t) fails in Proposition 2.3: explicit 4x4 example, 50 digits. Claude Opus 5.6 at effort max, 1 January 2027."""
import mpmath as mp
mp.mp.dps = 50; C = mp.mpc; F = mp.mpf
L = mp.matrix([[F('.941'),0,0,0],[C('-.084','-.209'),F('.295'),0,0],[C('.133','.279'),C('.187','-.038'),F('.277'),0],[C('.013','.01'),C('.135','-.588'),C('-.558','-.545'),F('.064')]])
U = [[F('.076'),C('-.047','.062'),C('.182','-.227'),C('-.396','.282')],[0,F('.658'),C('.453','-.301'),C('.069','-.257')],[0,0,F('-.283'),C('-.127','-.146')],[0,0,0,F('.075')]]
X = mp.matrix(4,4)
for i in range(4):
    for j in range(4): X[i,j] = U[i][j] if j >= i else mp.conj(C(U[j][i]))
co = [F(1)/2, F(1)/12, F(1)/48, F(1)/180, F(11)/8640, F(1)/6720, F(-11)/241920, F(-29)/1451520, F(493)/43545600]
def G(t):
    if t <= 0: return F(0)
    acc = F(0)
    while t > F('0.004'): acc += t; t = 1-mp.exp(-t)
    return mp.exp(acc)*sum(c*t**(k+2) for k, c in enumerate(co))
def fun(A, g): w, V = mp.eighe(A); return V*mp.diag([g(e) for e in w])*V.H
nx = max(abs(e) for e in mp.eighe(X)[0]); x = X/nx; A1 = L*L.H
print('check G(t) = e^t G(1-e^-t) at t=3:', mp.nstr(G(F(3))-mp.exp(3)*G(1-mp.exp(-F(3))), 5), ' G(0.1) =', mp.nstr(G(F('.1')), 12), ' |LL*| =', mp.nstr(mp.eighe(A1)[0][3], 8), '|X| =', mp.nstr(nx, 10))
for s in (1, 2, 4, 6, 8, 10, 12, 15, 20):
    a = s*A1; c = C(0,1)*(x*a-a*x); e, W = mp.eighe(c); i = 3 if e[3] >= -e[0] else 0; sg = 1 if i == 3 else -1; v = W[:, i]; N = abs(e[i])
    Ga = fun(a, G); val = sg*mp.re((v.H*(C(0,1)*(x*Ga-Ga*x))*v)[0]); f = lambda t: 1-mp.exp(-t); fa = fun(a, f)
    M = max(abs(q) for q in mp.eighe(C(0,1)*(x*fa-fa*x))[0])
    print('s=%2d  N=%s  <i[x,G(a)]v,v>=%s  G(N)=%s   |[f(a),x]|=%s  1-e^-N=%s' % (s, mp.nstr(N, 8), mp.nstr(val, 8), mp.nstr(G(N), 8), mp.nstr(M, 8), mp.nstr(f(N), 8)))
