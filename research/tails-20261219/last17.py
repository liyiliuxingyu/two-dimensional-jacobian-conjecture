"""Last four graphs of G233. Row indices refer to tree17.rows (one-based)."""
from contextlib import redirect_stdout
from io import StringIO
from many17 import scan, single_sequences
from ruled17 import drop, matrix, moment
from resolve17 import sequence
import sympy as S


def verify(graphs):
    assert set(graphs)=={197,350,382,551}
    for i,records in graphs.items():
        print("graph",i,"records",len(records))
        for idx,t,label,G,b,J,c,tags,data,A in records:
            assert idx==i
            if i==197:
                assert G.sq==[-2]*11 and b==3
                h=[1,2,3,4,3,2,1,2,0,0,0]
                assert G.mul(h)==[0]*8+[1,1,0]
                assert G.adj[10]=={9}
                print("K square",10-G.n-b,"H",h,"against boundary",G.mul(h))
            if i==551:
                assert min(c)==2 and G.n>1 and sum(J)==1
                print("one transverse axis",J)
            if i==382:
                assert len(tags)==1 and G.sq==[-3,-1,-4,-2,-2]
                assert tags[0]==(((1,2),),1,1)
                w,d,delta,charge=data[0]
                u,=single_sequences(tags[0][0],delta)
                series=sequence(*u)
                assert d-sum(x*x for x in series)==-28
                print("series",series,"strict square",-28)
            if i==350:
                assert G.sq==[-1]+[-2]*5
                X,K=drop(matrix(G),tuple(G.K),0)
                X,K=drop(X,K,4)
                assert X==((0,1,1,1),(1,-2,0,0),(1,0,-2,0),(1,0,0,-2))
                assert K==(-2,0,0,0)
                assert moment(3,12)=={6}
                if b>4:
                    print("rank",b,"instead of",4)
                    continue
                assert b==4 and all(s==l==1 for v,s,l in tags)
                a=[v[0][1] for v,s,l in tags]
                w=[2*dat[2]-2-dat[1]+2*r for dat,r in zip(data,a)]
                print("bidegrees",list(zip(a,w)),"intersections",A)
                if len(a)==2:
                    assert w==[1,1] and A[0][1]==4
                else:
                    assert a==[4] and w==[2]
                    first=[sequence(*v)[0] for v in single_sequences(tags[0][0],data[0][2])]
                    assert first==[2,3]
                    print("two possible initial multiplicities",first)


def integral():
    t,u,L,a,b,c=S.symbols('t u L a b c')
    den=(u-a)*(u-b)*(u-c)
    P=S.integrate(t*(t-L),(t,0,L))
    assert P==-L**3/6
    residue=S.factor(S.residue(P/den**2,u,a))
    assert S.cancel(residue+P*den.diff(u,2).subs(u,a)/den.diff(u).subs(u,a)**3)==0
    print("integral",P,"residue",residue)
    s,z,p,q=S.symbols('s z p q')
    scaled=S.integrate(t*t-s*s,(t,-s,s))*2*s
    assert scaled==-8*s**4/3
    # At a=z^2 use the regular factor after removing (s-z)^2.
    g=s**4/((s+z)*(s*s-b)*(s*s-c))**2
    r=S.factor(S.diff(g,s).subs(s,z))
    cond=3*den.diff(u)-2*u*den.diff(u,2)
    assert S.cancel(4*den.diff(u).subs(u,a).subs(a,z*z)**3*r-z*cond.subs(u,a).subs(a,z*z))==0
    print("quadratic pullback residue",r)
    poly=u*(u**2+p*u+q)
    cond=S.expand(3*poly.diff(u)-2*u*poly.diff(u,2))
    assert cond==-3*u*u+2*p*u+3*q
    print("one mark at branch value",cond)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    groups={}
    with redirect_stdout(StringIO()):
        for record in scan():
            groups.setdefault(record[0],[]).append(record)
    verify(groups)
    integral()
