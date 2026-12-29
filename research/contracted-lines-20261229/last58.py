"""G3248--3255. Exact arithmetic for the positive common power."""
from itertools import product
from fractions import Fraction as R
import sympy as s

assert __debug__
r,u,v,b,k,a,z,t,n,e,H,p,q,x=s.symbols("r u v b k a z t n e H p q x")
E=s.Matrix([[r+u,-b],[r,v-b]])
assert E.det().expand()==(r*v+u*v-u*b).expand()
assert E.adjugate()==s.Matrix([[v-b,b],[-r,r+u]])
assert s.expand((-r)*(a-k)+(r+u)*(-k)+r*a+u*k)==0
triples=0
for R0,U,V,B in product(range(1,11),repeat=4):
    if (R0+U)*V<=B*U:
        continue
    for I,J in product(range(1,16),repeat=2):
        l0,l1,l2=B*J,(R0+U)*I,R0*I+V*J
        assert l2>min(l0,l1)
        triples+=1
print("G3248--3250: minimum directions and Laurent endpoints",triples)
cnt=[0,0,0]
for K,S in product(range(2,12),range(1,12)):
    for R0,U in product(range(1,34),repeat=2):
        if R0*S>U*K:
            continue
        for w in range(1,35):
            levels=((K+S)*w,R0+U,R0+S*w)
            if levels.count(min(levels))<2:
                continue
            assert w*K==R0 or w*S==U
            D=(K+S)*w-min(levels)
            assert D>=0 and R0-w+D==(K-1)*w>=1
            if R0*S==U*K:
                cnt[0]+=1
            elif w*K==R0:
                cnt[1]+=1
                assert D==0 and U-S*w>0
            else:
                cnt[2]+=1
                assert D>0
print("G3251: equal / first / second order ties",*cnt)
w=s.symbols("w")
B=s.Function("B")(w)
for K in range(2,14):
    U=a+w**K*B
    expr=s.diff(U,w)*w**K-U*K*w**(K-1)
    assert s.expand(expr-w**(K-1)*(w**(K+1)*s.diff(B,w)-K*a))==0
tau=s.symbols("tau")
assert s.expand((2*(tau-H)-tau-2)-(-(2*k+e-1)*tau+2*(k+e)*tau-p-q)
                -(p+q-2-2*H-e*tau))==0
print("G3252--3253: derivative elimination, exterior bound, sign of contact")
tests=[0,0,0,0,0]
# Use q=1, so all following comparisons are homogeneous and exact.
for K,S in product(range(2,13),repeat=2):
    for B,V in product(range(1,28),repeat=2):
        d=R(V,S)
        x0=K*d+V-B
        if x0<=0:
            continue
        for e0 in (0,1,2,S):
            if e0>S:
                continue
            # e0=0 records a nonzero limiting value, h=d.
            h=d if e0==0 else d-x0/(K+e0)
            q0=K*h/B
            qf=1-q0
            if not 0<=q0<=1 or (q0 and B%K):
                continue
            assert B*q0==K*h
            unitcost=max(B-V,0)+max(1,(min(B,V)+S-1)//S)
            # At a finite nonzero root of B_* of multiplicity m<=S:
            # cost is max(B-V,0)+min(B,V)/m, an integer.
            HH=max((e0 or 1)*h,unitcost*qf)
            if not e0:
                assert HH*2+x0>=d+1
                tests[0]+=1
            else:
                tau0=d-h
                assert e0*tau0+(B-V)*qf==V*q0
                assert HH*2+e0*tau0>=d+1
                if e0>1 or h==0:
                    tests[1]+=1
                elif B>V:
                    assert (B-V)*qf>=q0
                    tests[2]+=1
                elif B>S:
                    assert 2*qf>=1
                    tests[3]+=1
                else:
                    assert 2*q0+h<=1
                    tests[4]+=1
print("G3254--3255: limiting and four endpoint branches",*tests)
