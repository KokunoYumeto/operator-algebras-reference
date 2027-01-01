import sympy as sp
l=sp.symbols('lambda'); I=sp.I
a=sp.Matrix([[5,6-4*I,1-4*I],[6+4*I,12,6-4*I],[1+4*I,6+4*I,5]]); x=sp.diag(1,0,-1)
v=sp.Matrix([1,2,1]); w=sp.Matrix([1,1+I,I])
print('a = vv*+4ww*:',sp.simplify(a-(v*v.H+4*w*w.H))==sp.zeros(3))
fa=(a*(a+8*sp.eye(3)).inv()).applyfunc(sp.nsimplify).applyfunc(sp.simplify)
c=I*(x*a-a*x); d=(I*(x*fa-fa*x)).applyfunc(sp.simplify)
pc=sp.factor(sp.expand((l*sp.eye(3)-c).det())); pd=sp.expand(sp.simplify((l*sp.eye(3)-d).det()))
print(pc,'|',pd)
rc=sorted(sp.Poly(sp.expand(pc),l).nroots(n=20),key=abs); rd=sorted(sp.Poly(pd,l).nroots(n=20),key=abs)
print([sp.N(r,12) for r in rc],[sp.N(r,12) for r in rd]); s=abs(rc[0]); print('f(s3) =',sp.N(s/(s+8),12),' s3([f(a),x]) =',sp.N(abs(rd[0]),12))
