"""Integer models of G2397-2401. All rows are computed from the leaves."""
from itertools import product
from math import gcd,lcm


def check(rows,q,groups,steps,good):
    # row = (label, terminal depth, covering degree, image degree, orbit length)
    # groups = list of contact matrices (here one per tree)
    mass = [f*d for _,_,f,d,t in rows]  # j_i=1
    n = len(rows)
    B = gcd(*mass)
    rhs = [rows[i][1]*mass[i]+sum(groups[i][j]*mass[j] for j in range(n) if i!=j)
           for i in range(n)]
    assert len(set(rhs))==1 and rhs[0]%q==0
    P = rhs[0]//q
    dc = gcd(P,B)
    c = B//dc
    for i,(_,e,f,d,t) in enumerate(rows):
        assert e*t%q==0 and t%c==0
    def entrance(ids,t):
        b = q//t
        assert t*b==q
        i0 = ids[0]
        others = [i for i in range(n) if i not in ids]
        for i in ids:
            assert all(groups[i][j]==groups[i0][j] for j in others)
        z = rhs[0]-sum(groups[i0][i]*mass[i] for i in others)
        assert z>0 and z%b==0
        return b,z//b,sum(mass[i] for i in ids)
    ids,t = list(range(n)),1
    for depth,child,kind,nonzero in steps:
        b,p,m = entrance(ids,t)
        g = gcd(b,depth)
        L,k = b//g,depth//g
        G = b*p-depth*m
        assert G>0 and p%(dc*t)==0 and gcd(k,L)==1
        assert all(lcm(dc,rows[i][3])%(dc*t)==0 for i in ids)
        assert all(depth*rows[i][3]%G==0 for i in nonzero)
        if kind=="centre":
            assert L>1 and (m-sum(mass[i] for i in child))%(L*dc*t)==0
        elif kind=="fixed":
            assert L==1
        else:
            assert kind=="grow" and L>1 and set(child)<=set(nonzero)
            assert m%(dc*t*L)==0
            u = p-k*(m//L)
            assert u>0 and G==b*u and u%(dc*t)==0
            assert all(k*rows[i][3]%(L*u)==0 for i in child)
            t *= L
        bc,pc,mc = entrance(child,t)
        assert bc*pc==G+depth*mc
        assert pc%(dc*t)==0 and mc%(dc*t)==0
        ids = child
    assert ids==[good]
    label,e,f,d,ell = rows[good]
    assert t==ell and (d//gcd(d,dc))%t==0
    assert mass[good]%(dc*t)==0
    assert sum(mass)//dc>=t*t+(n-t)*c
    return any((x//gcd(x,dc))%w for _,_,_,x,w in rows)


def growing():
    count = 0
    for L,w,f,z,h in product(range(2,7),range(2,6),range(1,4),range(1,8),range(1,5)):
        q = w*L
        if gcd(f,q)!=1:
            continue
        for d1 in range(w,501,w):
            d2 = d1+z
            if gcd(d1,q)!=w or gcd(d2,w)!=1:
                continue
            if d1%(f*(w*z+h)) or d2%(f*h):
                continue
            ids = list(range(q))
            rows = [(0,d2+h,f,q,q)]*q
            mat = [[d1 if i%L!=j%L else d2 for j in ids] for i in ids]
            branch = list(range(0,q,L))
            path = [(d1,branch,"grow",ids),(d2,[0],"grow",branch)]
            assert not check(rows,q,mat,path,0)
            count += 1
            break
    return count


def centered():
    count = fail = 0
    for q,a,b in product(range(3,18),range(1,7),range(1,7)):
        C = lcm(a,b)
        G = a+b+q*C
        if gcd(G,q*C)!=1:
            continue
        # Set d=q*j-1. Arrange G|d and C|j. The centre next splits at q*j.
        j = C*pow(q*C,-1,G)
        d = q*j-1
        if not d:
            continue
        rows = [(0,q*(j+C//a),1,a,1),(1,q*(j+C//b),1,b,1)]+[(2,d+G,1,1,q)]*q
        ids = list(range(q+2))
        mat = [[q*j if i<2 and k<2 else d for k in ids] for i in ids]
        steps = [(d,[0,1],"centre",ids),(q*j,[0],"fixed",[0,1])]
        fail += check(rows,q,mat,steps,0)
        count += 1
    return count,fail


if __name__=="__main__":
    a = growing()
    b,c = centered()
    assert a and b and c==b
    print("two growth steps",a)
    print("centre then fixed",b,"trees with an off-path failure of the upper bound",c)
    print("Arithmetic models only. Realization and actual nonzero coefficients are not asserted.")
