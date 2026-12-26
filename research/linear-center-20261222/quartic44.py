"""G1636-1638. Exact polynomial elimination over the rationals."""
from sympy import (Poly, Rational, diff, div, expand, factor, gcd,
                   gcdex, ilcm, linear_eq_to_matrix, resultant, symbols)

if not __debug__:
    raise RuntimeError("Enable assertions")

w=symbols("w")
b,e,m,n,d,c=symbols("b e m n d c")
def f(P):
    return diff(P,w)

def leading(H):
    D=w**6
    for j in range(5,0,-1):
        z=expand(3*D*f(H)-2*f(D)*H).coeff(w,3+j)
        D=expand(D-w**j*z/(12-2*j))
    W=Poly(3*D*f(H)-2*f(D)*H,w)
    assert W.degree()<=3
    return D,W

def classify():
    h1,h2=symbols("h1 h2")
    for u in (0,12):
        _,W=leading(w**4+u*w**3+h2*w**2+h1*w)
        i,j=W.nth(2),W.nth(3)
        r=factor(resultant(i,j,h2))
        assert r==(Rational(750141,2048)*h1**7 if u==0 else
                   -Rational(2250423,8192)*h1**6*(h1-96))
        print("cubic coefficient",u,"resultant",r)
        if u:
            assert Poly(gcd(i.subs(h1,96),j.subs(h1,96)),h2).monic().as_expr()==h2-60

classify()
H=w**4+12*w**3+60*w**2+96*w
D,W=leading(H)
lam=W.nth(1)
assert W.as_expr()==41472*w
print("D,H and W",D,H,W.as_expr())

v=e+b*w+w**2
u=-(2*b+3*w)/4
F=expand(2*H*u+v*f(H))
A=expand(3*D*u+v*f(D))
assert F.coeff(w,5)==Rational(5,2)
assert expand(3*D*f(F)-f(D)*F+2*A*f(H)-2*f(A)*H-lam*e)==0
# Independently check that this family plus A -> A + const*H exhausts the first layer.
av=symbols("a0:8")
fv=symbols("f0:6")
def series(seq):
    return sum(x*w**i for i,x in enumerate(seq))
A0,F0=series(av),series(fv)
first=Poly(3*D*f(F0)-f(D)*F0+2*A0*f(H)-2*f(A0)*H-lam*e,w).all_coeffs()
L,_=linear_eq_to_matrix(first+[fv[0]-96*e,2*fv[5]-5],av+fv)
assert expand(2*H*f(H)-2*f(H)*H)==0
assert L.rank()==len(av+fv)-2 and F.coeff(w,4).coeff(b)!=0
print("affine first layer: variables, rank",L.cols,L.rank())

Bv=symbols("B0:9")
B=series(Bv)
qf=div(F**2,4*H,w)[0]
E=n*w+m*w**2+sum(qf.coeff(w,i)*w**i for i in range(3,7))
j2=Poly(3*D*f(E)+2*A*f(F)-f(A)*F+B*f(H)-2*f(B)*H-lam*d,w)
aa,bb=linear_eq_to_matrix(j2.all_coeffs(),Bv)
ii=list(aa.T.rref()[1])
assert len(ii)==len(Bv) and aa[ii,:].det()!=0
sol=aa[ii,:].inv()*bb[ii,:]
B=expand(series(list(sol)))
res=expand(j2.as_expr().xreplace(dict(zip(Bv,sol,strict=True))))
print("coefficients used to recover B",[j2.degree()-i for i in ii])
print("remaining degree in w",Poly(res,w).degree())

Cp,R=div(2*A*f(E)+B*f(F)-f(B)*F-lam*c,2*H,w)
R2=expand(B*f(E)-Cp*F)
assert expand(R.coeff(w,3)-388800*(3*b-22))==0
b0=Rational(22,3)
n0=-24*e**2-1856*e+10*m+1176
assert expand(res.coeff(w,1).subs(b,b0)+864*(n-n0))==0
sub={b:b0,n:n0}
L=expand(R.coeff(w,2).subs(sub)/288)
M=expand(R.coeff(w,1).subs(sub)/288)
Z=expand(R2.coeff(w,5).subs(sub)/3)
m0=(6*e**3-75*e**2+6075*e-3212)/14
assert expand(M-3*L+14*(m-m0))==0
l0=expand(-2*L.subs(m,m0)*7)
l1=expand(196*Z.subs(m,m0))
assert l0==6*e**4-231*e**3+5449*e**2-73802*e+696936
assert l1==36*e**6-1572*e**5+56125*e**4-936970*e**3+12426265*e**2-46678872*e+45052344
print("residuals",l0,l1,sep="\n")
X,Y,K=gcdex(l0,l1,e)
assert K==1 and expand(X*l0+Y*l1)==1
den=ilcm(*(v.q for z in (X,Y) for v in Poly(z,e).all_coeffs()))
print("integer Bezout identity: multipliers and nonzero constant")
print(expand(den*X),expand(den*Y),den,sep="\n")
