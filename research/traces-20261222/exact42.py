"""G1457 and G1462--1464. Certificate in the regular representation over Q.
Each data row is in increasing powers. Rows 2--7 encode H_i via a linear
equation with the last entry multiplying H_i. No root approximation is used.
"""
from flint import fmpq,fmpq_mat
import sympy as sp
data=[[-633983835694605795328, 8960527928751415640064, -50669060881594084913664, 143290171865349554098608, -202653783310938364524600, 114669598929649183807803],
[147809020852963849093120, -1671347213794073232764928, 7087885866556637959207440, -13362849636860780235689328, 9450476699791821872443083, 363573750734127848304],
[3328230045140040239661056, -37491455451774112645312512, 158620090996818969673512672, -298581404205503137579726320, 210911003480481553634998158, -177310373561149975019757],
[-31549002500685448680778498048, 356346326438196023709939990528, -1510276037900796762237016952832, 2846439347466917695189545916416, -2012810991365661333368448625920, 1998465220407721368447681147],
[60460335223721951436302700366528512, -682707129055191252288950908175253504, 2892601420054853577744370948411392000, -5450221687719162726914520288138706944, 3853189543933735594696532633712371712, -35236141378606000487643503359126347],
[59930691658041494892863278416314804148895744, -673737339287732184793251720902865308193128448, 2841896278387546551605755328481305138376474624, -5330751229647663409011274233073831767718232064, 3751850224582533906215613018589250129100275712, -1358716583635402838790207335375492428595813289],
[-61563189624901506533312802845866943823167264653312, 693060247627525274191084794019423609811773207609344, -2926982122765422985093899699180957399278182654279680, 5496101739016176431012566436090369990729028436230144, -3871590507957719782457099326037817426848281515786240, 49755493401388377911618382923428802103623384224456431]]
I=fmpq_mat([[int(i==j) for j in range(5)] for i in range(5)])
O=0*I
f=data[0]
x=sp.Symbol('x')
poly=sp.Poly(sum(c*x**j for j,c in enumerate(f)),x,domain=sp.QQ)
print("irreducible",poly.is_irreducible)
assert poly.is_irreducible
T=fmpq_mat([[int(i==j+1) if j<4 else fmpq(-f[i],f[5]) for j in range(5)]for i in range(5)])
def ev(r):
    y=O
    for a in r[::-1]:
        y=y*T+I*a
    return y
assert ev(f)==O
H=[I,T]+[ev(r[:5])*fmpq(-1,r[5]) for r in data[1:]]
assert H[7].det()
d=[I]
for n in range(1,17):
    r=sum(((5*j-1-2*n)*H[j]*d[n-j] for j in range(1,min(n,7)+1)),O)*fmpq(1,2*n+1)
    if n>10:assert r==O
    d.append(r)
assert d[10]*d[10]==H[7]*H[7]*H[7]
print("all coefficients match")

# Solve H N\' - 3 H\' N = R from the top down.

def mul(B,C):
    R=[O]*(len(B)+len(C)-1)
    for i,a in enumerate(B):
        for j,b in enumerate(C):R[i+j]=R[i+j]+a*b
    return R
def der(B):
    return [B[i]*i for i in range(1,len(B))]
def sub(U,V,r=1):
    n=max(len(U),len(V))
    return [a-b*r for a,b in zip(U+[O]*(n-len(U)),V+[O]*(n-len(V)))]
def divpol(P):
    remainder=P[:]
    A=H[-1].inv()
    E=[O]*(len(P)-7)
    for i in reversed(range(len(E))):
        s=remainder[i+7]*A
        E[i]=s*fmpq(1,4)
        for j,g in enumerate(H):remainder[i+j]=remainder[i+j]-s*g
    assert all(x==O for x in remainder[7:])
    return E
def residue(y,z):
    H1=der(H)
    f=sub([h*fmpq(1,2) for h in H],mul([I*y,I],H1))
    V=[O]+mul(f,f)
    E=divpol(V)
    R=sub(mul(V,f),mul(mul(E,H),f),2)
    if z:R=sub(R,mul(mul(H[1:],H),f),fmpq(1,2))
    assert len(R)==23
    inv=H[-1].inv()
    for n in range(16,-1,-1):
        N=[O]*n+[R[n+6]*inv*fmpq(1,n-21)]
        if n:R=sub(R,mul(H,der(N)))
        R=sub(R,mul(H1,N),-3)
        assert R[n+6]==O
    return R[:6]
cols=[residue(y,False) for y in range(4)]
for y in range(2):cols.append(sub(residue(y,True),cols[y]))
C=fmpq_mat([[cols[j//5][i//5][i%5,j%5] for j in range(30)] for i in range(30)])
print('computed',C.nrows(),C.ncols(),flush=True)
det=C.det()
assert det
print('determinant numerator and denominator bits',int(det.numerator).bit_length(),int(det.denominator).bit_length())
print('determinant',det)
print('matrix invertible over Q')
