"""G3256--3263. Verify degree identities and branch exclusions exactly."""
from itertools import product
import sympy as s

assert __debug__
K,n,u,v,b,g,T,i,d,q,p,h,r,t,e,z,j,H=s.symbols("K n u v b g T i d q p h r t e z j H")
M=s.Matrix([[u,-b],[0,v-b]])
assert M.adjugate()==s.Matrix([[v-b,b],[0,u]])
assert (M.adjugate()*s.Matrix([r-K,r]))[0].expand()==(v*r-(v-b)*K).expand()
local=0
for V in range(2,25):
    for B in range(1,V):
        for R,L in product(range(1,13),repeat=2):
            if V*R<(V-B)*L:
                continue
            for E in range(1,V+1):
                levels=(B+R*E,L*E,V)
                if levels.count(min(levels))!=1:
                    assert V==L*E and B-(L-R)*E>=0
                    local+=1
print("G3256--3258: finite contact and nonnegative rescaling",local)
tau=d-h
S=(n-T+g-j)*d-e*tau
assert s.expand(b*q+(n-2)*d-S+(u*p-b*q)-
                (u*p+(T+j-2-g)*d+e*tau))==0
p0,pv,q0,qf,c,a1,a2=s.symbols("p0 pv q0 qf c a1 a2")
lo=(j+z+r-2)*d+c+a1+a2
hi=u*pv+(T+j-2)*d+e*tau
remain=c-qf+z*d-q0+a1+a2+(u-1)*pv+j*d-p0
assert s.expand(lo+hi-(p0+pv+q0+qf)-
                ((T+j+r-4)*d+remain+e*tau))==0
print("G3259--3260: both degree budgets combine exactly")
choices=0
for D in range(2,26):
    for h0 in range(1,D):
        tau0=D-h0
        for B,G,R in product(range(2,10),range(1,9),range(0,12)):
            if (B+G+R-4)*D+tau0+2<=max(R-1,0)*tau0:
                assert B==2 and G==1 and R==0
                choices+=1
print("G3260: positive-gcd profiles passing the first filter",choices)
cases=[0,0]
for N in range(3,65):
    for G in range(1,N-1):
        for KQ in (N,*range(1,N)):
            if N-G>=KQ:
                continue
            # The second B-root is either simple or a shared C-root.
            if KQ<N and N-KQ>1 and G+N-KQ>N:
                continue
            for U in (G,2*G,3*G):
                assert U%G==0
                if KQ==N:
                    if U>=2:
                        assert (U-1)*(N-G)>=U
                    else:
                        assert G==1
                    cases[0]+=1
                else:
                    assert G<=KQ and U>=G>=2
                    # b/v = (G-s)/KQ.
                    assert U*(G-N+KQ)<=(U-1)*KQ
                    cases[1]+=1
print("G3261--3262: two shared roots / one shared root",*cases)
