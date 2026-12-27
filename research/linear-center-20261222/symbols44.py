"""Formal calculations over Q(N,p,x), no specialization of the exponents."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

n,p,x=s.symbols("N p x")
a=s.symbols("a1:4")
b=s.symbols("b1:4")
A=(s.S.One,)+a
B=(s.S.One,)+b

def prod(F,G):
    return tuple(s.expand(sum(F[j]*G[i-j] for j in range(i+1))) for i in range(4))

def power(F,m):
    # F (F^m)' = m F' F^m, F(0)=1
    assert F[0]==1
    ans=[s.S.One]
    for i in range(1,4):
        ans.append(s.expand(sum(((m+1)*j-i)*F[j]*ans[i-j] for j in range(1,i+1))/i))
    return tuple(ans)

def euler(F):
    return tuple(i*f for i,f in enumerate(F))

def add(F,G,sign=1):
    return tuple(f+sign*g for f,g in zip(F,G,strict=True))

def zero(f):
    assert s.cancel(f)==0, s.factor(f)

# Original determinant in T,w restricted to homogeneous terms of each layer.
jac=prod(power(A,p+1),add(prod(add(A,euler(A),-1),add(B,euler(B))),
                          prod(euler(A),euler(B))))
root=prod(A,power(B,n))
goal=power((s.S.One,1,0,0),p+1)
sol={}
for i in (1,2,3):
    aa,bb=a[i-1],b[i-1]
    # Determine six unknowns without the substitution A=B^(-N).
    f,g=root[i],jac[i]-goal[i]
    zero(f-aa-n*bb-f.subs({aa:0,bb:0}))
    zero(g-(p+2-i)*aa-(1+i)*bb-g.subs({aa:0,bb:0}))
    v=s.factor(f.subs({aa:0,bb:0}).subs(sol))
    w=s.factor(g.subs({aa:0,bb:0}).subs(sol))
    den=i+1-n*(p+2-i)
    sol[bb]=s.factor(((p+2-i)*v-w)/den)
    sol[aa]=s.factor(-v-n*sol[bb])
    zero(f.subs(sol))
    zero(g.subs(sol))
    print("layer",i,"determinant",s.expand(den))

d,e,g=(sol[v] for v in b)
zero(d+(p+1)/(n*p+n-2))
c=(3*n*(p+1)+p-3)/((p+1)*(n*p-3))
delta=2*p*(n+1)**2*(p+3)*(n*p+n-2)**2/((p+1)**2*(n*p-3)**2*(n*p-n-4))
zero(n+1-2*e/d**2-c)
P=prod(A,power(B,x))
P2,P3=(s.factor(P[i].subs(sol)) for i in (2,3))
zero(P2-d**2*(x-n)*(x-c)/2)
zero(P3-d**3*(x-n)*((x-c)*(x+n-2*c)+delta)/6)
zero(3*d*P3-(d**2*(x+2)+4*e-(n+4)*d**2)*P2-d**4*delta*(x-n)/2)

# Coefficient signs for all N>=6, p>=3, t>=0 and x=-N-t.
t=s.symbols("t")
for name,L in (("c",c),("delta",delta),("P3",P3.subs(x,-n-t))):
    num,den=s.cancel(L.subs({n:n+6,p:p+3})).as_numer_denom()
    for r in (num,den):
        poly=s.Poly(r,n,p,t)
        assert min(poly.coeffs())>0 and poly.coeff_monomial(1)>0
    print(name,"positive")
print("G1608 and G1609 exact identities passed.")
