"""Weighted two-color test in G3759. Use only rational/integer arithmetic."""
from fractions import Fraction as F
from itertools import product

def data(n,e1,e7):
    p,q=n-1,n//2
    rho=1-F(5,7*p)
    h1=1+p*(rho-1)
    h7=1+7*p*(rho-1)
    assert (h1,h7)==(F(2,7),-4)
    b=(p-1)*q-p*rho
    assert b==(p-1)*(q-1)-F(2,7)
    P=(n-1)*(n-4)
    T=2*(n-1)*(n-2)
    return b,P*h1+T*e1,P*h7+T*e7

def admissible(n,e1,e7):
    b,A,B=data(n,e1,e7)
    diag=A-2*b
    diag2=B-98*b
    det=diag*diag2-(14*b)**2
    check=(diag>=0 and diag2>=0 and det>=0)
    assert check==(A>0 and B>0 and 2*b*(1/A+49/B)<=1)
    return check

for n in range(32,40,2):
    possible=[(e1,e7) for e1,e7 in product(range(n-4),repeat=2)
              if e1+e7<=n-5 and admissible(n,e1,e7)]
    b,A,B=data(n,0,n-5)
    gap=128*b-A-B
    print(n,"equal gap",gap,"all admissible (E1,E7)", possible)
    assert possible==([] if n<=36 else [(4,29)])
    p,q=n-1,n//2
    C=(p-1)*(q-1)
    q10=2*(C-2)*100-(n-1)*((n-4)*10+2*(n-2)*(n-1)-2*(3*n-4))
    d10=(C-1)*100-10-(n-1)*(n-4)-(n-1)*(n-2)*(n-3)
    assert min(q10,d10)>0
    print("K>=10 baseline",q10,d10)
