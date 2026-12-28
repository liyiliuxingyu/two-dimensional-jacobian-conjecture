"""G133a-c. Characteristic-zero verification from the unscaled (z,v) chart.
No calls or data from the earlier modulo-97 calculation.
"""
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.matrices import DomainMatrix

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def axes():
    cases = set()
    for j in (1,2):
        k=4-j
        for I in range(2,14,2):
            for d in range(14-I):
                f=13-I-d
                if (j==1 and d) or (j==2 and d>f):
                    continue
                x=12*j*j-7*(4*j-1+d-I//2)
                y=12*k*k-7*(4*k-1+f-I//2)
                w=12*j*k-7*I
                if x>0 and x*y>w*w:
                    cases.add((j,d,f,I))
    assert cases=={(1,0,5,8),(1,0,3,10),(2,2,3,8),(2,1,2,10),(2,0,1,12)}
    assert [(j,d,f,I) for j,d,f,I in cases
            if (j==1 and (I%3==0 or f==I-1)) or (j==2 and I<=4*d+2)]==[(2,2,3,8)]
    print("G133a projected pairs",sorted(cases))


def leading():
    z, t, a, b, c = sp.symbols("z t a b c")
    den = z*z-1
    x = (z**4+a*z*z+b)/den
    y = z*(z*z+t)/den
    crit = sp.cancel(den**3*(4*x*y.diff(z)-3*y*x.diff(z)))
    eq = sp.Poly(crit+2*(z*z-c)**4, z)
    assert not any(eq.nth(i) for i in [1, 3, 5, 7, 8])
    repl = {a:2*c+5*t/2, b:c**4/(2*t)}
    assert all(sp.expand(eq.nth(i).subs(repl))==0 for i in [0,6])
    A,B = [sp.expand(t*eq.nth(i).subs(repl)) for i in [4,2]]
    P = 25*c**5-500*c**4+3310*c**3-8100*c**2+3105*c-6912
    assert sp.expand(sp.resultant(A,B,t)+20*c**7*(c-1)**4*P)==0
    poly = sp.Poly(P,c)
    assert poly.is_irreducible
    field = sp.QQ.alg_field_from_poly(poly, alias="c")
    def to_field(f):
        out=field.zero
        for a in sp.Poly(f,c).all_coeffs():
            out=out*field.unit+field.convert(a)
        return out
    rem = sp.Poly(sp.subresultants(A,B,t)[-2],t)
    assert rem.degree()==1
    num,den = -to_field(rem.nth(0)),to_field(rem.nth(1))
    assert den
    C = field.unit
    p = num/den
    q = 2*C+5*p/2
    r = C**4/(2*p)
    assert C*(C-1)*(p+1)*(C+p)*(C**2+q*C+r)
    print("G133b over Q[c]:",P, "irreducible")
    for n,el in zip(("p","q","R"),(p,q,r)):
        print(n,field.to_sympy(el))
    return field,C,p,q,r


K,c,p,q,r0 = leading()
a0 = (1+q+r0)/(1+p)
R,z,v,h,l,b,d,e,f,g,r,k,y,m = ring("z,v,h,l,b,d,e,f,g,r,k,y,m",K)
zero = R.zero
one = R.one
V = v**2-z
L = z-l
B = z*z*(p+1)+b*z+k
C = m*z*z+r*z+y
Y = ((z-h)*v+e*z)*V+B*v+C
X = (z-h)**2*V**2 + L*(((d*z+g)*v+z*z*(q+2)+f*z)*V+(z*B+v*C)*a0)


def jacobian():
    # Compute det d(X/(LV),Y/V) and clear V^3 L^2.
    DX = [X.diff(i)*(L*V)-X*(L*V).diff(i) for i in (z,v)]
    DY = [Y.diff(i)*V-Y*V.diff(i) for i in (z,v)]
    N = (DX[0]*DY[1]-DX[1]*DY[0]).exquo(V)
    # 2 t^14 N(t^-2,v/t)/(1-l*t^2)^2, reusing v for w.
    out = [zero]*6
    for (j,i,*rest),coef in N.items():
        start = 14-2*j-i
        assert start>=0
        mon = R.from_dict({(0,i,*rest):coef})
        for n in range(start,6,2):
            u=(n-start)//2
            out[n] += 2*(u+1)*mon*l**u
    return out


J = jacobian()
T = v*v-c
assert J[0]==-2*T**4
assert all(all(power[1]%2==j%2 for power in val) for j,val in enumerate(J))


def matrix(rows):
    return DomainMatrix(rows,(len(rows),len(rows[0])),K)


def scalar(x):
    assert x.is_ground
    return x.coeff(1)


def odd():
    subs={}
    for n,columns in [(1,[d,e,m]),(3,[g,r]),(5,[y])]:
        val=J[n].compose(subs) if subs else J[n]
        assert sum((i*val.diff(i) for i in columns),zero)==val
        mult=len(columns)
        red = val.rem(T**mult)
        mat=[[red.coeff(x*v**(2*u+1)) for x in columns] for u in range(mult)]
        assert sum((x*v**(2*u+1)*mat[u][j] for u in range(mult)
                    for j,x in enumerate(columns)),zero)==red
        det = matrix(mat).det()
        assert det
        print("odd layer",n,"det",K.to_sympy(det))
        subs.update({i:zero for i in columns})


def rows():
    # Divide by (v^2-c)^2 without any prior specialization of h,l,k,y.
    # Every remainder is retained, and after the first three steps every
    # retained equation must be identically zero under the solved substitutions.
    subs={m:one}
    root=[T*T]
    equations=[]
    for n in range(1,6):
        val=J[n].compose(subs)+sum((2*root[i]*root[n-i] for i in range(1,n)),zero)
        quotient,low=val.div(T*T)
        assert val==quotient*T*T+low
        low0=low.coeff_wrt(v,n%2)
        low1=low.coeff_wrt(v,n%2+2)
        assert low0*v**(n%2)+low1*v**(n%2+2)==low
        equations.extend((low0,low1))
        if n<=3:
            i,j=[(d,e),(b,f),(g,r)][n-1]
            A,B,C,D=[scalar(u.diff(var)) for u in (low0,low1) for var in (i,j)]
            M=low0-i*A-j*B
            N=low1-i*C-j*D
            det=A*D-B*C
            assert det
            subs.update({i:(N*B-M*D)/det,j:(M*C-N*A)/det})
            assert all(not z.compose(subs) for z in equations)
            print("square layer",n,"det",K.to_sympy(det))
        root.append((-quotient/4).compose(subs))
    # Reconstruct J + 2H^2 identically in the polynomial ring through t^5.
    for n in range(1,6):
        lhs=J[n].compose(subs)+sum((2*root[i]*root[n-i] for i in range(n+1)),zero)
        rhs=sum((u*v**(n%2+2*i) for i,u in enumerate(equations[2*n-2:2*n])),zero)
        assert lhs==rhs.compose(subs)
    return subs, equations[-4:]


def span(eqs,variables):
    mons=[one]
    for j in range(3):
        mons.extend(sorted({M*v for M in list(mons) if sum(M.LM)==j
                            for v in variables},key=lambda p:p.LM))
    multiples=[]
    for eq in eqs:
        assert max(map(sum,eq),default=0)<=2
        for v in [one]+variables:
            poly=v*eq
            vec=[poly.coeff(mon) for mon in mons]
            assert sum((m*c for m,c in zip(mons,vec)),zero)==poly
            multiples.append(vec)
    mat=matrix(multiples)
    _,ind=mat.transpose().rref()
    sq=mat.extract(ind,range(len(mons)))
    assert sq.shape==(len(mons),len(mons))
    det=sq.det()
    assert det
    print("cubic span",mat.shape,"minor rows",ind, "det",K.to_sympy(det))
    # A linear identity over the number field proving impossibility.
    target=matrix([[K.one]+[K.zero]*(len(mons)-1)])
    assert target*sq.inv()*sq==target


def eliminate():
    subs,eqs = rows()
    tied = [u.compose({l:h}) for u in eqs]
    remaining=tied[:2]
    for var in (k,y):
        pivot=next(i for i,eq in enumerate(remaining) if eq.diff(var))
        equation=remaining.pop(pivot)
        coeff=scalar(equation.diff(var))
        assert coeff
        repl={var:var-equation/coeff}
        remaining=[u.compose(repl) for u in remaining]
        if var==k:
            remaining.extend([u.compose(repl) for u in tied[2:]])
    assert len(remaining)==2
    span(remaining,[h])
    repl={k:-l*subs[b]-l*l*(1+p), y:-l*subs[r]-l*l}
    span([u.compose(repl) for u in eqs],[h,l])


if __name__=="__main__":
    axes()
    odd()
    eliminate()
