"""G174. Exact contact at the double critical direction of row 121."""
import sympy as sy
if not __debug__:
    raise RuntimeError('Enable assertions')
B,w,r,s,d,c,e,f,g,i,l,A=sy.symbols('B w r s d c e f g i l A')
T1=d*c-f
T2=-c*T1-g
j=-B*T1
k=-B*T2+i*d
m=-d**2+B*d**2+B*c*T2-B*e*d-i*T1
T=w**2-1-A*s**6
b=sy.symbols('b')
# Verify the two series at the end of the sequence of blowups.
T3=-d**2/2-c*T2+e*d
end=-d+T1*s+T2*s**2+T3*s**3
root=1-d*s**3/2
def truncate(p):
    return sy.Poly(p,s).rem(sy.Poly(s**4,s)).as_expr().expand()
assert truncate(root**2-1-end*s**3-b*end*s**5-A*s**6)==0
assert truncate(root*end+c*end*s+d+e*end*s**3+f*root*s+g*s**2)==0
assert truncate(end**2*s**3+B*end+B*d*root+i*end*s**2+
                j*s+k*root*s**2+l*end*s**4+m*s**3)==0
R=1+b*s**2
X=T**2+R*T*(B+i*s**2+l*s**4)+R**2*(B*d*w*s**3+j*s**4+k*w*s**5+m*s**6)
Y=T*(w+c*s+e*s**3)+R*(d*s**3+f*w*s**4+g*s**5)
J=sy.expand((R*(s*X.diff(s)-8*X)-2*s*R.diff(s)*X)*Y.diff(w)
            -(R*(s*Y.diff(s)-7*Y)-s*R.diff(s)*Y)*X.diff(w))
print(sy.factor(J.subs(s,0)))
P=sy.Poly(25*((4*r**2+2)/5)**2-52*((4*r**2+2)/5)+36,r,domain=sy.QQ).monic()
assert P.is_irreducible
print("r minpoly", P.as_expr())
def red(x):
    return sy.Poly(x,r,domain='EX').rem(sy.Poly(P.as_expr(),r,domain='EX')).as_expr().expand()
def inv(x):
    return sy.invert(x,P.as_expr(),domain=sy.QQ)
J=sy.expand(J.subs(B,(4*r**2+2)/5))
den=red(J.diff(w,2).subs({w:r,s:0}))
print("den",den)
assert den != 0
assert red(J.subs({s:0,w:r}))==0
assert red(J.diff(w).subs({s:0,w:r}))==0
U=sy.symbols('u')
Q=sy.Poly(sy.expand(J.subs(w,r+U)), s,U)
table={(a,b):red(cc) for (a,b),cc in Q.terms()}
W=[0]
H={}
for n,target in enumerate([c,i,e,l,g,A,None,None,None],1):
    memo={}
    def coef(j,h):
        if not j:
            return int(h==0)
        if h<j:
            return 0
        if (j,h) not in memo:
            memo[j,h]=red(sum(W[a]*coef(j-1,h-a) for a in range(1,min(len(W),h+1))))
        return memo[j,h]
    def at(der):
        return red(sum((j if der else 1)*cc*coef(j-der,n-h)
                       for (h,j),cc in table.items() if h<=n and j>=der and j-der<=n-h))
    coeff=at(0)
    if target:
        assert all(not sy.sympify(a).has(target) for a in W)
        piv=red(coeff.diff(target))
        assert piv != 0 and piv.free_symbols <= {r}
        assert red(coeff.diff(target,2))==0
        val=red(-inv(piv)*coeff.subs(target,0))
        assert red(coeff.subs(target,val))==0
        print(n,target,"pivot",piv,"sol",val,flush=True)
        if target == A:
            assert val.subs({b:0,d:0,f:0})==0
        if target in (c,e,g):
            assert val.subs(d,0)==0
        table={ab:red(cc.subs(target,val)) for ab,cc in table.items()}
        W.append(red(-inv(den)*at(1)))
    else:
        H[n]=coeff
        print("condition",n,sy.factor(coeff),flush=True)
        W.append(red(-inv(den)*at(1)))

assert H[8].subs(b,0).coeff(f,2) != 0 and H[8].subs({b:0,f:0})==0
assert H[9].subs(b,0).coeff(d,3) != 0 and H[9].subs({b:0,d:0})==0
for n,var,deg in [(8,f,2),(9,d,3)]:
    term=H[n].subs(b,0)
    assert sy.expand(term-term.coeff(var,deg)*var**deg)==0
# After c=e=g=d=0, the full Jacobian is even in s.
zcase=J.subs({c:0,e:0,g:0,d:0})
assert sy.expand(zcase-zcase.subs(s,-s))==0
D=sy.symbols('D')
def solve_one(h,u):
    assert h.diff(u,2)==0 and h.diff(u).free_symbols <= {r}
    sol=red(-h.subs(u,0)*inv(h.diff(u)))
    assert red(h.subs(u,sol))==0
    return sol
f0=solve_one(sy.cancel(H[7].subs(b,1)/d).expand(),f)
D0=solve_one(red(sy.cancel(H[9].subs(b,1)/d).expand().subs({f:f0,d**2:D})),D)
check=red(H[8].subs({b:1,f:f0,d**2:D0}))
print('d!=0 f d^2 H8',f0,D0,check)
assert red(f0-(845373-397380*r**2)/116242)==0
assert red(D0-(253247310*r**2-1054166076)/121647253)==0
assert red(check-(4063884414768*r**2/144291020237-sy.Rational(65031775911972,1010037141659)))==0
assert check!=0
