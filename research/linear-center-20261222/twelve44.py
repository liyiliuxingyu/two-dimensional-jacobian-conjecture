"""Fourth powers on the degree-nine face, with both moving centers."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

w,z=s.symbols("w z")
a,b,c,d,e,f,g,h,j=s.symbols("a b c d e f g h j")
Q=[w**12+w,a*w**8,b*w**4,s.Integer(0),c*w**7,d*w**3,e*w**10,f*w**6,g*w**2+ h*w**13]
P=[sum(s.binomial(s.Rational(11,3),i)*w**(44-11*i) for i in range(5))]
for r in range(9):
 if r:
    V=range((44-4*r)%11,45+r//8,11)
    ys=[s.Symbol("p%d_%d"%(r,i)) for i in V]
    P.append(sum(u*w**i for u,i in zip(ys,V)))
 J=s.expand(sum((11-i)*P[i]*Q[r-i].diff(w)-(3-r+i)*P[i].diff(w)*Q[r-i] for i in range(r+1)))
 if r==0:
    assert J==s.Rational(1210,243)
    print('leading bracket',J)
    continue
 u=[None,a,b,None,c,d,e,f,g][r]
 v=ys+([u] if u else [])
 M,Y=s.linear_eq_to_matrix(s.Poly(J,w).all_coeffs(),v)
 free={1:a,2:ys[-1],4:c,5:ys[-2],6:e,7:f,8:ys[1]}.get(r)
 assert M.rank()==M.row_join(Y).rank()==len(v)-int(free is not None)
 sol=next(iter(s.linsolve((M,Y),v)))
 sol={k:s.factor(o) for k,o in zip(v,sol)}
 assert [k for k in v if sol[k]==k]==([] if free is None else [free])
 print('layer',r,'rank',M.rank(),'free',free,'solution',*(sol[k] for k in v))
 sol={k:o.subs({x:0 for x in ys if sol[x]==x})for k,o in sol.items()}
 P[r]=s.expand(P[r].subs(sol))
 Q[r]=s.expand(Q[r].subs(sol))
assert Q==[w**12+w,a*w**8,0,0,c*w**7,0,e*w**10,f*w**6,h*w**13]
print('reduced Q',Q)

# Expand in two variables, x=1/w and z=1/s. Retain the coefficient of z^r x^(4*l+k).
x=s.Symbol("x")
def coeff(l,r,k):
    N=4*l+k
    U=s.expand(sum((Q[i].subs(w,1/x) if Q[i]!=0 else 0)*x**12*z**i for i in range(r+1))-1)
    # Any z^r term has x-degree at least -floor(r/8).
    # At most r factors of positive z-degree and at most floor((N+1)/11) factors x^11.
    L=s.S.One
    val=0
    for i in range(r+(N+1)//11+1):
        val+=s.binomial(s.Rational(l,3),i)*L.coeff(x,N).coeff(z,r)
        L=s.expand(L*U)
        L=s.S.Zero+sum(o for o in L.as_ordered_terms() if o.as_powers_dict().get(z,0)<=r and o.as_powers_dict().get(x,0)<=N+1)
    return s.factor(val)

vals=[coeff(*key) for key in [(1,4,1),(1,7,2),(2,8,2),(2,0,3)]]
print("coefficients",vals)
v1,v2,v3,v4=vals
assert v1==c/3 and s.expand(v2.subs(c,0)-f/3+2*a*e/9)==0
assert s.expand(v3.subs({c:0,f:2*a*e/3})+2*h/9)==0 and v4==s.Rational(2,3)
u=s.Symbol("u")
L=2+1/(1-u)
M=-2-1/(1+u)
det=s.factor(-L*(1+2*M)+M*(1-2*L))
assert s.gcd(s.fraction(det)[0],7*u**4-18*u**2+27)==1
print("determinant",det,"gcd 1")
