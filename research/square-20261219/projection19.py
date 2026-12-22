"""Independent finite checks on projections, local expansions and coefficient bounds."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, comb
import sympy as sy

if not __debug__:
    raise RuntimeError("Assertions required")


def local():
    k=0
    v,a=sy.symbols("v a")
    for ell,n,m in product(range(2),range(1,12),range(1,24)):
        d=m*n+1-ell
        terms=[d-(m+ell)*j for j in range(n+1)]
        assert (0 in terms)==(ell==1 and n%(m+1)==0)
        if 0 in terms:
            continue
        lhs=sum(Q((-1)**(n-j)*comb(n,j),x) for j,x in enumerate(terms))
        rhs=sy.factorial(n)*(m+ell)**n/sy.prod(terms)
        assert lhs==rhs and lhs
        if n<=3:
            p=sum(comb(n,j)*(-a)**(n-j)*v**j/terms[j] for j in range(n+1))
            assert not sy.expand(d*p-(m+ell)*v*p.diff(v)-(v-a)**n)
        k+=1
    print("G268 local sums and nonvanishing cases",k)
    a,b,c,d,e,f,t,z=sy.symbols("a b c d e f t z")
    J=sy.expand(sy.det(sy.Matrix([a*t**2+b*t*z+c*z**2,
                                  d*t**2+e*t*z+f*z**2]).jacobian([t,z])))
    assert sy.expand(J-2*(a*e-b*d)*t*t-4*(a*f-c*d)*t*z-2*(b*f-c*e)*z*z)==0
    i,j,r,x,y,g,h=sy.symbols("i j r x y g h")
    # f=common tangent factor, g=common normal factor, h=normal derivative of g
    # Along Z=0, differentiating the determinant once leaves the following terms.
    det=sy.det(sy.Matrix([[h*x+g*i,g*x],[h*y+g*j,g*y]]))
    assert not sy.expand(det+g**2*(x*j-y*i))
    print("G293 binary quadrics and derivative determinant: exact")


def branches():
    z,X,v=sy.symbols("z X v")
    examples=[
        (2,5,[(0,-1,[1,-1]),(1,-5,[1,-1])]),
        (2,2,[(z**3+z,-1,[0,1]),(z**3-z,-3,[1,2,3,4]),(1,-2,[0,2])]),
        (3,0,[(z**2,-1,[1,2,3]),(z**2+1,-2,[0,1,2]),(2,-1,[0,2,5])])
    ]
    def pole(u):
        a,b=sy.fraction(sy.cancel(u))
        if not a:
            return -sy.oo
        return int(sy.degree(a,z)-sy.degree(b,z))
    checked=0
    for q,C,groups in examples:
        roots=[[t+a*z**rho for a in A] for t,rho,A in groups]
        rootsum=sum(roots,[])
        n=len(rootsum)//q
        # Recursion using Newton sums, independent of splitting into principal parts.
        for l in [1,2,3]:
            coeff=[sy.Integer(1)]
            for h in range(1,l*n+1):
                coeff.append(sy.expand(-sum(coeff[h-j]*sum(b**j for b in rootsum)
                                      for j in range(1,h+1))*l/(q*h)))
            w=z**(l*C)*sum(a*X**(l*n-i) for i,a in enumerate(coeff))
            if checked==0:
                assert sy.expand(w-z**5*(X*(X-1)-(z**-2+z**-10)/2))==0
            E=[]
            for i,(t,rho,A) in enumerate(groups):
                E.append(C+sum((ri if j==i else pole(t-s))*(len(B)//q)
                           for j,(s,ri,B) in enumerate(groups)))
            for i,(t,rho,A) in enumerate(groups):
                terms=[l*e+r-pole(t-s) for j,((s,r,_),e) in enumerate(zip(groups,E)) if i!=j]
                got=pole(w.subs(X,t+z**rho*v))
                assert got<=max(terms+[l*E[i]])
                checked+=1
    print("G276 polynomial parts on discs",checked)
    S,M,m,l=sy.symbols("S M m l")
    assert not sy.expand((S+l)*(S*m-1)-l*(S*M-1)-S*((S+l)*m-1-l*M))
    print("G279 crossing criterion identity: exact")


def partitions(n,top):
    if not n:
        yield ()
        return
    for i in range(1,min(n,top)+1):
        for v in partitions(n-i,i):
            yield (i,)+v


def capacities():
    ct=0
    for n in range(2,24):
        for m in partitions(n,n-1):
            for d in range(n):
                limits=[1+d*i//n for i in m]
                assert sum(limits)>d and all(a<=b for a,b in zip(limits,m))
                if any(d*i%n for i in m):
                    assert sum((d*i+n-1)//n for i in m)>d
                ct+=1
    print("G297 capacities n<=23",ct)
    for m,beta in [(4,Q(5,7)),(5,Q(4,7))]:
        h=m-3
        assert (3*(m-1)+h)//m==2
        for i in range(1,m):
            assert ceil((m-i)*beta)+Q(3*i,m)>3
        for j in [2,1]:
            total=6-m+ceil(Q(m*j-h,3))
            assert total==2*j+(5-m)
            print("G295 multiplicity, denominator, t cap, necessary zeros",m,j,2*j,total)


def best(S,v,d):
    return max(ceil(min(sum(S[i][j] for j in I if j!=i)-v[i] for i in I))
               for I in combinations(range(len(v)),d+1))


def tables():
    # Start from the full contact sums, subtract upper bounds on omitted entries.
    # For outer pairs of the 30/2 case only the direct lower bound is used.
    for a,o,R,ms,want in [
        (22,2,4,(3,),[5,10,14,16,19]),
        (26,1,5,(2,1,1),[6,10,14,18,22]),
        (26,1,5,(2,2),[6,10,14,18,22]),
        (26,1,5,(3,1),[6,10,14,18,22]),
        (26,1,5,(4,),[6,10,14,18,22]),
        (30,2,4,(3,),[9,12,15,24,27])]:
        R0={22:5,26:6,30:9}[a]
        ind=list(range(-o,0))+[0]+[i for i,m in enumerate(ms,1) for _ in range(m)]
        assert len(ind)==6
        full={}
        C=[[R0 if min(i,j)<0 else R for j in ind] for i in ind]
        for i,node in enumerate(ind):
            if node<0 and a==30:
                for j,t in enumerate(ind):
                    if t<0:
                        C[i][j]=-3
            if node<=0 or ms[node-1]==1:
                continue
            m=ms[node-1]
            rho,v={(4,3):(Q(11,4),Q(3,4)),(5,2):(Q(8,3),Q(2,3)),
                   (5,3):(Q(7,2),Q(1)),(5,4):(Q(19,5),Q(1))}[R,m]
            full[i]=(a-rho,1 if a==30 else v)
            for j,t in enumerate(ind):
                if node==t:
                    C[i][j]=rho

        def bound(i,I):
            if i in full:
                start,v=full[i]
                if all(j==i or ind[j]!=ind[i] for j in I):
                    return sum(C[i][j] for j in I if j!=i)-v
                return start-v-sum(C[i][j] for j in range(6) if j not in I)
            return sum(C[i][j] for j in I if j!=i)

        result=[max(ceil(min(bound(i,I) for i in I)) for I in combinations(range(6),d+1))
                for d in range(1,6)]
        assert all(x>=y for x,y in zip(result,want)),(a,ms,result)
        assert all(6*x>d*a or (a,d)==(30,3) for d,x in enumerate(want,1))
        print("G300 A_c, groups, lower bounds",a,ms,result)
    mtypes=[(2,Q(7,2),Q(3,4)),(3,Q(9,2),Q(1)),(3,Q(13,3),Q(7,6))]
    for ix in [(0,),(0,0),(1,),(2,),(0,1),(0,2)]:
        v=[0]*6
        C=[[6]*6 for _ in v]
        offset=0
        for k in ix:
            m,c,t=mtypes[k]
            for i in range(offset,offset+m):
                v[i]=t
                for j in range(offset,offset+m):
                    C[i][j]=c
            offset+=m
        assert offset<=5
        rows=[best(C,v,d) for d in range(1,6)]
        assert all(x>5*d for d,x in enumerate(rows,1))
        print("G302 positive subtypes, bounds",ix,rows)


if __name__=="__main__":
    local()
    branches()
    capacities()
    tables()
