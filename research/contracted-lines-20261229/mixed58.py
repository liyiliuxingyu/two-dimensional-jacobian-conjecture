"""G3237--3247. Check local orders, signs and degree arguments exactly."""
from itertools import product
from fractions import Fraction
import sympy as sy

assert __debug__
a,b,u,v,r,t,k,m,n,p,q,h,d,x=sy.symbols("a b u v r t k m n p q h d x")
M=sy.Matrix([[u-a,-b],[-a,v-b]])
assert M.adjugate()==sy.Matrix([[v-b,b],[a,u-a]])
assert sy.expand(M.det()-(u*v-a*v-b*u))==0
assert (M.adjugate()*sy.Matrix([r,r-k]))[1].expand()==sy.expand(u*r-(u-a)*k)
print("G3237--3239: determinant, inverse and order at a shared root")
counts=[0,0,0]
for U in range(2,33):
    for A in range(1,U):
        for R,K in product(range(1,17),repeat=2):
            if U*R<(U-A)*K:
                continue
            for T in range(1,U+2):
                levels=(A+R*T,U,K*T)
                if levels.count(min(levels))<2:
                    continue
                assert K*T==U and min(levels)-T==(K-1)*T
                res=A-(K-R)*T
                assert res>=0
                counts[0 if res==0 else 1]+=1
            if U%K:
                counts[2]+=1
                assert all(sum(x==min(A+R*T,U,K*T) for x in (A+R*T,U,K*T))==1
                           for T in range(1,U+1))
print("G3239: resonant / positive residual / nonintegral axis cases",*counts)
assert sy.expand(a*p-(k-1)*t*p-((1-r)*t*p+(a-(k-r)*t)*p))==0
print("G3241: full contact cost identity")
K,i,j,l,G=sy.symbols("K i j l G")
tau=d-h
# J[J,w] vs the right side in two different charts.
for shift,other in [(0,x),(-x,0)]:
    lhs=2*(-K+shift)-tau-2
    rhs=-(j-1)*tau+2*other-p-q
    if shift==-x:
        rhs+=-x
    expected=p+q-2-2*K+(j-2)*tau-(x if shift==-x else 2*x)
    assert sy.expand(lhs-rhs-expected)==0
assert sy.expand(-2*j*tau+(i+j-2)*tau+(j-i+2)*tau)==0
assert sy.expand(-2*(j-1)*tau+(j-2)*tau+(j-1)*tau+tau)==0
print("G3242--3244: both exterior bounds and substitutions")
checked=bad=0
for D in range(2,25):
    for H in range(1,D):
        T=D-H
        for z in range(0,8):
            for outside in range(0,12):
                for order in range(1,outside+1):
                    # Give the necessary inequality its weakest permitted values.
                    if (z+2*outside-4)*D+3>(order-2)*T:
                        continue
                    assert outside==1 and z<=1
                    checked+=1
        for gap in range(T+1,2*D):
            for z in (2,3):
                for cost in range(1,D+1):
                    minimum=(z-2)*D+cost
                    maximum=(z-1)*D+cost
                    if z==2:
                        minimum=max(minimum,H)
                    assert 2*minimum+gap+2>maximum
                    bad+=1
print("G3243--3245: surviving lone-root inequalities / positive cost exclusions",checked,bad)
m1,m2,K1,K2,L=sy.symbols("m1 m2 K1 K2 L")
N=m1+m2
assert sy.cancel(L*(m1/K1+m2/K2-1)-
                 L/N*(m1*(N-K1)/K1+m2*(N-K2)/K2))==0
eligible=0
for N0 in range(2,36):
    for KP,KQ in product(range(1,N0+1),repeat=2):
        for MP in range(1,N0):
            MQ=N0-MP
            if MP>=KP or MQ>=KQ:
                continue
            frac=Fraction(MP,KP)+Fraction(MQ,KQ)-1
            if frac<=0:
                continue
            assert frac*max(KP,KQ)>=min(N0-KP,N0-KQ)
            eligible+=1
print("G3246: weight gap identity and finite resonant tuples",eligible)
# In G3247, divide by V^n U^k. Check the exponents before using Q'.
assert sy.simplify(n-r-n+(r/n)*n)==0
assert sy.simplify((n-r)+(k-(n-r))-k)==0
for N0 in range(3,24):
    for K0 in range(1,N0):
        for R0 in range(1,N0):
            if N0-R0>=K0:
                continue
            for S0 in range(1,7):
                V0=K0*S0
                B0=(K0-(N0-R0))*S0
                assert (V0+B0-1)*(N0-K0)>=V0
print("G3247: remaining column cost and normalized exponents")
