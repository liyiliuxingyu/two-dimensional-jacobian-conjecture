"""Two sign cases and polynomial coefficient equations after the weighted bound."""
import sympy as sp
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions")
rows=[]
for ep,ch,e in product((-1,1),(-1,1),range(1,10)):
    if ep==1: continue  # G4673a
    multiplicity=int(ch*ep**(e+2)==1)
    plus=int(ch==1)
    if e==multiplicity+plus:
        rows.append((ch,e,multiplicity,plus))
assert rows==[(-1,1,1,0),(1,1,0,1),(1,2,1,1)]
print("sign, exponent, line, other curve",rows)
w,Y,k,g,c,Z=sp.symbols("w Y k delta c Z")
assert sp.gcd(Z**4+(Z+1)**4,sp.diff(Z**4+(Z+1)**4,Z))==1
for i,j in product(range(40),repeat=2):
    if (i+j)%2: assert 6*j!=2*i

B,p,v,H,L=map(lambda a:sp.Function(a)(w),["B","p","v","H","L"])
V=H+w*Y**2
def jac(U):
    return sp.diff(V,w)*sp.diff(U,Y)-sp.diff(V,Y)*sp.diff(U,w)
def rhs(Y):
    S=(Y+B)/2
    return 8*(w*S**4-k*S**2+g*S+c)
D=jac(p*Y+w*Y**3)-rhs(Y)-rhs(-Y)
E=jac(L+v*Y**2)-rhs(Y)+rhs(-Y)
assert sp.expand(D-((p-2*w*p.diff(w)+3*w*H.diff(w)-6*w*B**2+4*k)*Y**2+
                    p*H.diff(w)-w*B**4+4*k*B**2-8*g*B-16*c))==0
assert sp.expand(E-2*Y*((v-w*v.diff(w)-2*w*B)*Y**2+
                      H.diff(w)*v-w*L.diff(w)-2*w*B**3+4*k*B-4*g))==0
print("generic odd/even coefficient identities checked")

for q in (1,2):
    B=w**q+sum(sp.symbols(f"b{i}")*w**i for i in range(1,q))
    R=sum(sp.symbols(f"a{i}")*w**i for i in range(2*q+1))
    p=sum(z*w**i/(1-2*i) for (i,),z in sp.Poly(6*w*B**2-4-3*w*R,w).terms())
    E=sp.Poly(p*R-w*B**4+4*B**2-16*c,w)
    gens=sorted(E.as_expr().free_symbols-{w},key=str)
    G=sp.groebner(E.all_coeffs(),*gens,domain=sp.QQ,order="grevlex")
    assert list(G)==[1]
    print("degree",q,"equations",E.degree()+1,"unknowns",len(gens),"basis",list(G))
