"""Independent filters on the existing Puiseux profiles and symbolic projection checks."""
from pathlib import Path
import sys
from fractions import Fraction as Q
import sympy as s

base=Path("research") if __file__=="<stdin>" else Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/"quartic-support-20261230"))
from profiles71 import profiles


def check():
    table=profiles(6)
    kept=[]
    for a,t,roots,bounds in table:
        h=a.denominator
        if t==1 and (a>0 or h+a.numerator<2+6-h):
            continue
        kept.append((a,t,roots,bounds))
    print("Sixth-degree profiles",len(table),"after the single-match tests",len(kept))
    assert {(a,t) for a,t,_,_ in kept}=={
        (Q(-1,2),2),(Q(-2,5),1),(Q(-1,5),1),(Q(1,3),2),(Q(1,2),3)}
    assert len(kept)==7
    for a,t,roots,bounds in kept:
        print("alpha",str(a),"matches",t,"roots",*map(str,roots),"bounds",*bounds)
        if (a,t)==(Q(-2,5),1):
            assert bounds==(2,1,1,0,0,0)
        if (a,t)==(Q(-1,2),2):
            rest=list(roots)
            for _ in range(4):
                rest.remove(a)
            x,y=rest
            if x==y:
                assert x==1 and bounds==(1,2,1,1,0,0)
            else:
                assert x+4*max(a,y)<4
    z,u=s.symbols("z u")
    for n in [2,4,5]:
        P=z**3+z+1
        R=z**n+2*z+5
        p=s.cancel((P-P.subs(z,u))/(z-u))
        r=s.cancel((R-R.subs(z,u))/(z-u))
        F=s.Poly(s.resultant(p,r,z),u)
        assert F.degree()==2*(n-1)
    print("Divided differences with a cubic, coprime degrees 2,4,5")
    x,b,A,H,g,v,C,D,L,Y=s.symbols("x b A H g v C D L Y")
    f=A*b**5*x**2+b**3*H*x+g
    y=b*(2*A*b**2*x+H)
    assert s.expand(y**2-b*(b*H**2-4*A*g+4*A*f))==0
    f=A*b**4*x**2+b**2*H*x+g
    y=2*A*b**2*x+H
    assert s.expand(y**2-H**2+4*A*g-4*A*f)==0
    assert s.expand(f.diff(x)-b**2*y)==0
    for e in range(1,10):
        M=-D/(C*v**(e+2)*L)
        assert s.cancel(L/((L*b)**2*M*Y)*(-D/v**2)-C*v**e/(b**2*Y))==0
        for d in range(1,11):
            assert ((e+1)*d==2)==(e==d==1)
    print("Two square completions, derivative and relative volume")
    H0,H1,H2,H3=s.symbols("H0 H1 H2 H3")
    bp=L*b/v**2
    xp=(Y/v-(H0+H1*bp+H2*bp**2+H3*bp**3))/(2*A*bp**2)
    assert s.cancel(xp*v**2).subs(v,0)==-H3*L*b/(2*A)
    print("Remaining linear discriminant forces pole order two")


if __name__=="__main__":
    check()
