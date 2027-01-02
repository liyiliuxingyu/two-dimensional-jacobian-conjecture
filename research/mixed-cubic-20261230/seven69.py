"""Fifth through seventh drops for a=1, including the possible extra fifth drop.
The coordinate u records e/d before homogeneous recovery.  All arithmetic is exact.
"""
from functools import cache
from math import comb
from six69 import S,F,u,b,h,one,zero

w=h
d=one
e=u
n=2*w+h+1
alpha=w+h/3
H=1-4*b
T=H/(2*alpha-n+1)
beta=alpha-one/3
Lam=-3*b*H
g=-n*(b*d*d-4*b*d*e+e*e)/(6*H)

@cache
def coeff(row,j,k):
    assert j>=0 and 0<=k<=11
    if j==0 and k==0:
        return b if not row else -b*d+2*b*e
    if j==0 and k==1:
        return -2*b if not row else 2*b*d-e
    q=(alpha-1 if row==0 else beta)-j+1
    if k>=2:
        z=n+2-k
        return (z*coeff(row,j,k-2)-(q-z)*coeff(row,j,k-1))/(b*(2*q-z))
    r=n*coeff(row,j-1,0)
    s=(2*q-n+1)*coeff(row,j-1,1)
    u0=(2*b*s-r)/(4*b-1)
    v=(2*r-s)/(4*b-1)
    return u0/q if k==1 else coeff(row,j-1,0)-(u0+b*v)/q

def choose(x,j):
    p=one
    for i in range(j):
        p=p*(x-i)/(i+1)
    return p

def level(i,k,c=zero,z3=zero,z4=zero,z6=zero,z7=zero):
    assert 2<=i<=7
    total=zero
    for j,p,r,a in [(0,1/alpha,0,-1),(1,one,1,0),(3,z3,0,0),(4,z4,1,1),(6,z6,0,1),(7,z7,1,2)]:
        if i<j or not p:continue
        for l in range((i-j)//2+1):
            q=i-j-2*l
            scale=p*choose(alpha-F(j)/3,q+l)*comb(q+l,l)
            for s in range(q+1):
                v=scale*comb(q,s)*d**(q-s)*e**s
                for t in range(l+1):
                    total+=v*comb(l,t)*c**(l-t)*g**t*coeff(r,a+q+l,k+s+t)
    return total
c=w*g*T/b-level(2,2)
assert level(2,2,c)==w*g*T/b and level(2,1,c)==0 and level(2,0,c)==w*g*H/n
z3=-level(3,2,c)
R3=-3*(n-1)*level(3,1,c,z3)
def rows(z4=zero):
    def z(i,k):
        return level(i,k,c,z3,z4)
    return [z(4,3)-choose(w,2)*(g/b)**2*T,z(4,2),z(5,3),
        3*(n-2)*z(5,2)+(3*(n-3)-3*alpha+5)*z(5,3)+2*d*(n-2)*z(4,2)+R3*(w-1)*g/b]

def sixth(z4=zero,z6=zero):
    J=lambda i,k:level(i,k,c,z3,z4,z6)
    r4=-3*(n-2)*J(4,2)
    r6=(h-1)*g/b*r4+(h-1)/(2*h*Lam)*R3**2
    return (J(6,4)-choose(h,3)*(g/b)**3*T,
            3*(n-3)*J(6,3)+2*d*(n-3)*J(5,3)+r6)
t0=sixth()
sl=[a-b for a,b in zip(sixth(z6=one),t0)]

a1=36*h-6
b1=-5*h
a2=-36*h
b2=h+3
det=a1*b2-b1*a2
L=(4*b2+a2)*(4*h-3)*b/det
M=(-a1-4*b1)*(4*h-3)/(det*3*(n-3))
assert L*sl[0]+M*sl[1]==1
def sixseven(z4=zero):
    t1,t2=sixth(z4)
    z6=-L*t1-M*t2
    f6=sl[1]*t1-sl[0]*t2
    def seven(z7):
        J=lambda i,k:level(i,k,c,z3,z4,z6,z7)
        r4=-3*(n-2)*J(4,2)
        r5=-3*(n-3)*J(5,3)
        r75=(h-1)*(r4*R3/(h*Lam)+r5*g/b)
        r74=choose(h-1,2)*(g/b)**2*R3
        return (3*(n-4)*J(7,4)+r75,
               3*(n-3)*J(7,3)+(3*(n-4)-3*alpha+7)*J(7,4)+2*d*(n-3)*J(6,3)+c*(n-3)*J(5,3)+r74)
    a,b0=seven(zero)
    sv,tv=seven(one)
    assert seven(F(2))==(2*sv-a,2*tv-b0)
    f7=(sv-a)*b0-(tv-b0)*a
    return rows(z4)+[f6,f7]
V=sixseven()
R=[a-b for a,b in zip(sixseven(one),V)]
def mi(i,j):
    return R[i]*V[j]-R[j]*V[i]

P=mi(0,3).n//(h.n+1)
assert (h.n+1)*P==mi(0,3).n
U4,U5=mi(0,4).n,mi(0,5).n
W4,W5=mi(3,4).n,mi(3,5).n
assert sixseven(F(2))==[s+2*r for s,r in zip(V,R)]
assert L==2*b*(4*h-3)/(3*(3*h-1))
assert M==(4*h-3)/(9*(3*h-1)*(3*h-2))
assert sl[0]==((36*h-6)*b-5*h)/(b*(4*h-3)*(4*b-1))
assert sl[1]==-3*(3*h-2)*(36*b*h-h-3)/((4*b-1)*(4*h-3))
weights=[4,4,5,5,6,8]
for i,r in enumerate(R):
    assert r.n.degrees()[0]==weights[i]-3
    assert V[i].n.degrees()[0]==weights[i]
for z in V+R+[mi(i,j) for i,j in [(0,3),(0,4),(3,4),(0,5),(3,5)]]:
    for q,k in z.d.factor()[1]:
        assert q in [b.n,4*b.n-1,3*h.n-1,4*h.n-3,4*h.n-1]
assert [p.degrees()[0] for p in (P,U4,W4,U5,W5)]==[6,7,8,9,10]


def quotient(v,t):
    q,r=divmod(v,t)
    assert not r and q*t==v
    return q


def exceptional():
    z,t,m=b.n,h.n,4*b.n-1
    A=R[0].n.resultant(V[0].n,0)
    B=R[3].n.resultant(V[3].n,0)
    E0=quotient(A,9*(3*t+1)*z**2*m**3)
    E3=quotient(B,-729*(t+1)*(3*t+1)*z**6*m**8)
    assert [v.degrees() for v in [E0,E3]]==[(0,6,6,0),(0,11,23,0)]
    res=E0.resultant(E3,1)
    val=res.compose(u.n,z,t+2,S.gens()[3])
    assert val.degrees()==(0,0,198,0)
    assert len(val.coeffs())==199 and max(val.coeffs())<0
    return E0,E3


if __name__=="__main__":
    print("Degrees in u, b, h of the five normalized minors")
    for z in [P,U4,W4,U5,W5]:
        print(tuple(z.degrees()[:3]),len(z.coeffs()))
    E0,E3=exceptional()
    print("Exceptional factors",tuple(E0.degrees()[1:3]),tuple(E3.degrees()[1:3]))
    print("Every coefficient of Res_b(E0,E3) at h=2+i is negative, degrees 0..198")
