"""Galois group and phases of the degree-31 factor. Assertions required."""
from functools import cache
from itertools import product
from pair4 import C, Fr, Path, S, add, ceil, conjugate, disk, isolate, mul, point, route, scale, sp, subdivide, sys, val

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
sys.path.insert(0, str(root.resolve() / "research" / "contact-20261214"))
import companions
import verify_seven_orbits as orb
from verify_seven_orbits import U, divides, jet_rows, leading_rows, order, shift


def check():
    rows=jet_rows()
    basis=leading_rows(rows)
    minimal=[]
    for m in sorted(basis,key=order):
        if not any(divides(d,m) for d in minimal):
            minimal.append(m)
    bounds=[min(m[i] for m in minimal if m[i]==sum(m)) for i in range(5)]
    assert bounds==[7,7,3,3,4]
    standard=[k for k in product(*map(range,bounds)) if not any(divides(d,k) for d in minimal)]
    assert len(basis)==1985 and len(minimal)==47 and len(standard)==187
    blocks=[[k for k in standard if order(k)[0]%4==d] for d in range(4)]
    assert list(map(len,blocks))==[55,40,52,40]
    print('1985 pivot rows, 47 minimal leading terms, at most 187 standard monomials.')

    @cache
    def reduce_monomial(k):
        if k in standard:
            return {k:sp.S.One}
        lead=next(m for m in minimal if divides(m,k))
        row=basis[lead]
        result={}
        for m,c in row.items():
            if m==lead:
                continue
            term=tuple(a+b-d for a,b,d in zip(m,k,lead))
            assert order(term)<order(k)
            for a,b in reduce_monomial(term).items():
                result[a]=result.get(a,0)-c*b
        return {a:b/row[lead] for a,b in result.items() if b}

    block=blocks[0]
    mat=sp.eye(len(block))
    for i,m in enumerate(block):
        for k,v in reduce_monomial(shift(m,2)).items():
            mat[i,block.index(k)]+=v
    char=mat.charpoly(U).as_poly()
    seven=131220*U**7-257112*U**6+186459*U**5-71843*U**4+32542*U**3-17298*U**2+4179*U-147
    tail=char.exquo(sp.Poly((U+1)*(U-1)**16*seven,U,domain=sp.QQ))
    f=tail.clear_denoms(convert=True)[1].primitive()[1]
    assert f.degree()==31 and f.LC()%29!=0 and f.set_modulus(29).is_irreducible
    assert sp.Poly(seven,U).count_roots(-1,0)==0
    print('U relation: degrees 1 + 16 + 7 + 31. Degree 31 irreducible modulo 29.')


    assert f.count_roots(-sp.oo,sp.oo)==3
    for p,ds in ((131,[2,3,13,13]),(17,[1,1,29])):
        assert f.LC()%p
        fac=f.set_modulus(p).factor_list()[1]
        assert sorted(a.degree() for a,b in fac if b==1)==ds
    print("K31: three real roots. Cycle types 2+3+13+13 and 1+1+29 verified.")
    p=17
    row=reduce_monomial((0,0,0,4,0))
    to=lambda q:int(q.p)*pow(int(q.q),-1,p)%p
    M=[[to(x) for x in y] for y in mat.tolist()]
    from sympy.polys.matrices import DomainMatrix
    vals={}
    for a,_ in fac:
        if a.degree()!=1:continue
        u=(-int(a.nth(0)))%p
        E=DomainMatrix.from_list([[x-(i==j)*u for j,x in enumerate(y)] for i,y in enumerate(M)], sp.GF(p))
        nv=E.nullspace().to_Matrix()
        assert nv.rows==1
        D=pow(int(nv[0,block.index((0,0,0,0,0))]),-1,p)
        v4=sum(to(b)*int(nv[0,block.index(k)])*D for k,b in row.items())%p
        vals[u]=v4
    assert vals=={9:7,6:13}
    assert pow(7,8,p)==16 and pow(13,8,p)==1
    print("Mod 17 residues U -> V^4: 9 -> 7 (nonsquare), 6 -> 13 (square).")


from math import comb
import mpmath as mp

xs,ys,fs=orb.series_data()
def evp(h,w):
    return sum((disk(Fr(int(c.p),int(c.q)))*term(m,w)
                for m,c in sp.Poly(h,*orb.variables).terms()),disk(0))
def term(m,w):
    r=disk(1)
    for i,j in enumerate(m):
        if j:r=r*w[i]**j
    return r
def impl(w):
    x=[[evp(c,w)] for c in xs]
    y=[evp(c,w) for c in ys]
    x[0].append(disk(-1))
    sums=[[disk(6)]]
    for n in range(1,55):
        total=[]
        for j in range(1,min(n,6)+1):
            total=add(total,mul(x[6-j],[disk(n)] if n==j else sums[n-j]))
        sums.append(scale(total,-1))
    mm=[None]
    power=[disk(1)]
    cf=[[disk(1)]]
    for k in range(1,7):
        power=mul(power,y)
        m=[]
        for i,h in enumerate(power):
            m=add(m,scale(sums[i],h))
        mm.append(m)
        total=[]
        for j in range(1,k+1):total=add(total,mul(cf[k-j],mm[j]))
        cf.append(scale(total,disk(-1)/k))
    return cf[::-1]
def normalized(w):
    rows=[[disk(0)]*73 for _ in range(7)]
    neg=[[disk(0)]*25 for _ in range(7)]
    for j,row in enumerate(impl(w)):
        for i,c in enumerate(row):
            for k in range(j+1):
                for p in range(i+1):
                    for l in range(j-k+1):
                        u=30-6*i-9*j+16*k+4*p+4*l
                        v=c*comb(j,k)*comb(i,p)*comb(j-k,l)*(disk(3)/5)**l
                        if u<0: neg[k][-u]+=v
                        else: rows[k][u]+=v
    assert all(v.lo==0 for q in neg for v in q), min([v.lo for q in neg for v in q if v.lo>0])
    return rows

def enclosure():
    proposals=[('-0.01358664830934444573708439462061496971804887356657532478543366087361637843304544762563627', '0.7258795918765599434149288770877633684857174827382379856962036487574488132822258454641373'),
               ('0.4669462044513408267616689303706920592923940529973703441103384434530415457495018238443723', '0.4889302472576404157802808856527698988865693268354278914612853107831343370346323686448588'),
               ('-0.2949216330454340112296923161502445521354244537492740891223271617391981498329653440179824', '0.02874055173811497542296111685982112190284474916685913786275454104966705606731846587206126'),
               ('0.3119716949243660604669364324295875393113456415928488666628151785475649844524702543384663', '-0.2659062306531393420548867817194188013121410858462673724947244018061055985757957085381164'),
               ('0.0187436365809895076620359123770368807178295663941458451342335130019844084179099265103919', '-0.30659458817762689051636322935905507267783866699349152049766855234764489809068809561704')]
    w=[point(x,y) for x,y in proposals]
    box=[C(v.x,v.y,S//10**40) for v in w]
    residual=[evp(f,w) for f in fs[:5]]
    J=[[evp(f.diff(u),box) for u in orb.variables] for f in fs[:5]]
    # mpmath only proposes an approximate inverse. All tests use integer disks.
    with mp.workdps(72):
        R=mp.inverse(mp.matrix([[mp.mpc(x.x,x.y)/S for x in row] for row in J]))
        D=[[C(int(R[i,j].real*S),int(R[i,j].imag*S)) for j in range(5)] for i in range(5)]
    for i,row in enumerate(D):
        assert sum(a*b for a,b in zip(row,residual)).hi*4 < S//10**40
        err=[disk(int(i==j))-sum(a*b for a,b in zip(row,col)) for j,col in enumerate(zip(*J))]
        assert sum(x.hi for x in err)*4 < S
    assert box[2].y>box[2].e and box[3].lo>0
    print("Contraction at a nonreal U with V nonzero, maximum radius 10^-40.")
    return normalized(box)

def run(a):
    q0=isolate(a[0],point('-.6340338457488266','-.6339999781083627'),12)
    a1=route(a,q0);a2=route(conjugate(a),q0)
    b=route(normalized(list(map(disk,[0,0,1,0,0]))),q0)
    Q=[]
    for u in a1[0][:-1]:Q.append(u+(Q[-1] if Q else disk(0)))
    def find(p,t):
        a=[val(r,t) for r in p]
        r=Fr(1,16)
        assert a[0].hi+sum(x.hi*r**j for j,x in enumerate(a[2:],2))<r*a[1].lo
        z=C(0,0,S//16)
        for _ in range(6): z=-a[0]/val(a[1:],z)
        return z, val(a[1:],z)
    def test(t):
        h1,d=find(a1,t)
        h2,_=find(a2,t)
        find(b,t)
        f=-val(Q,t)/d
        assert f.pos() and h2.y>h2.e
        z=h2*f.conj()
        assert z.y>z.e
    print("Certified common ray intervals:",subdivide(test,Fr(0), Fr(1)))

if __name__=="__main__":
    check()
    run(enclosure())
