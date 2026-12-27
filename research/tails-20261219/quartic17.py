"""G230. The (4,3) fiber degrees with (5,4) global weights."""
from itertools import combinations
import sympy as S
from sympy.polys.matrices import DomainMatrix


def leading():
    z=S.symbols('z')
    a=S.symbols('a1:5')
    b=S.symbols('b1:4')
    A=1+sum(j*z**i for i,j in enumerate(a,1))
    B=1+sum(j*z**i for i,j in enumerate(b,1))
    eq=S.Poly(A*B+z*(5*A*B.diff(z)-4*A.diff(z)*B)-1,z).all_coeffs()
    for i in range(1,4):
        g=S.groebner(eq+list(a[:i])+[a[i]-1],*a,*b,order='grevlex',domain=S.QQ)
        assert list(g)==[1]
    print("first nonzero index 2,3,4 rejected over QQ")
    gs=list(S.groebner(eq+[a[0]-1],*b,*a[1:],a[0],order='lex',domain=S.QQ))
    f=S.Poly(gs[-2],a[3],domain=S.QQ)
    assert len(gs)==7 and gs[-1]==a[0]-1
    assert f.degree()==5 and f.is_irreducible
    print("last parameter satisfies",f.clear_denoms(convert=True)[1].as_expr())
    K=S.QQ.alg_field_from_poly(f,alias='z')
    def ev(g):
        t=K.zero
        for c in S.Poly(g,a[3],domain=S.QQ).all_coeffs():
            t=t*K.unit+K.convert(c)
        return t
    sol={a[0]:K.one,a[3]:K.unit}
    for x,g in zip(b+a[1:3],gs[:5]):
        assert g.coeff(x)==1 and (g-x).free_symbols<={a[3]}
        sol[x]=ev(x-g)
    return K,[K.one]+[sol[x] for x in a],[K.one]+[sol[x] for x in b]


def trial(K,ap,bq,u,e):
    P={0:dict(enumerate(reversed(ap))),1:{3:u},2:{3:-e}}
    Q={0:dict(enumerate(reversed(bq))),1:{},2:{2:-e}}
    logs=[]
    for i in range(1,5):
        p=P.setdefault(i,{})
        q=Q.setdefault(i,{})
        unknown=[('P',j) for j in range(min(5-i,2)+1)]
        unknown+=[('Q',j) for j in range(min(4-i,2)+1)
                  if (i<2 or j<2) and (i,j)!=(4,0)]

        def coefficients():
            eq=[K.zero]*min(6,7-i)
            for h in range(i+1):
                for j,a in P[h].items():
                    for l,b in Q[i-h].items():
                        r=j+l-1
                        if 0<=r<len(eq):
                            eq[r]+=a*b*((5-h)*l-(4-i+h)*j)
            if i==3:
                eq.append(e*u+p.get(2,K.zero)-q.get(1,K.zero))
            return eq

        rhs=coefficients()
        cols=[]
        for name,j in unknown:
            d=p if name=='P' else q
            d[j]=K.one
            cols.append([a-b for a,b in zip(coefficients(),rhs)])
            d[j]=K.zero
        r=len(unknown)
        mat=DomainMatrix(cols,(r,len(rhs)),K).transpose()
        for ys in combinations(range(len(rhs)),r):
            sub=mat.extract(ys,tuple(range(r)))
            if sub.det()!=K.zero:
                break
        else:
            raise AssertionError('no pivot')
        values=(sub.inv()*DomainMatrix([[-rhs[l]] for l in ys],(r,1),K)).to_list()
        for (name,j),(v,) in zip(unknown,values):
            (p if name=='P' else q)[j]=v
        out=coefficients()
        assert all(out[h]==K.zero for h in ys)
        logs.append((i,ys))
        if i==1:
            assert q[2]==K.zero
        if i==4:
            y,=[v for h,v in enumerate(out) if h not in ys]
            if e==K.zero:
                assert P[1]=={j:u*v for j,v in Q[0].items()}
                assert all(t==K.zero for row in (P,Q) for n,row_n in row.items()
                           for t in row_n.values() if n>=2 or (row is Q and n==1))
            return logs,y


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    K,P,Q=leading()
    samples=[trial(K,P,Q,K.convert(i),K.one) for i in range(5)]
    print("pivot rows",samples[0][0])
    print("first sample",K.to_sympy(samples[0][1]))
    assert all(r==samples[0] for r in samples) and samples[0][1]!=K.zero
    print("five identical nonzero values for a polynomial of degree at most four")
    for i in range(5):
        logs,value=trial(K,P,Q,K.convert(i),K.zero)
        assert value==K.zero and logs==samples[0][0]
    print("b1=0 leaves only the top forms and a multiple of Y added to X")
