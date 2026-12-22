"""Check Unequal and curved components via independent operator arithmetic."""
from flint import fmpz_poly as Poly
from curved36 import pair

def cast(a):
    return a if isinstance(a,Rat) else Rat(a)

class Rat:
    # A second implementation over the univariate ring Z[m] only.
    def __init__(self,n,d=1):
        n=n if isinstance(n,Poly) else Poly([n])
        d=d if isinstance(d,Poly) else Poly([d])
        assert d
        g=n.gcd(d)
        self.n,self.d=n//g,d//g
    def __neg__(self):
        return Rat(-self.n,self.d)
    def __add__(self,b):
        b=cast(b)
        return Rat(self.n*b.d+self.d*b.n,self.d*b.d)
    __radd__=__add__
    def __sub__(self,b):
        return self+(-cast(b))
    def __rsub__(self,b):
        return cast(b)+(-self)
    def __mul__(self,b):
        b=cast(b)
        return Rat(self.n*b.n,self.d*b.d)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=cast(b)
        return Rat(self.n*b.d,self.d*b.n)
    def __rtruediv__(self,b):
        return cast(b)/self

def mul(*arrays):
    a=[1]
    for b in arrays:
        t=[0]*min(8,len(a)+len(b)-1)
        for i,r in enumerate(a):
            for j,s in enumerate(b[:8-i]):
                t[i+j]+=r*s
        a=t
    return a

def quotient(a,b):
    assert not (cast(b[0])-1).n and len(a)==len(b)==8
    t=a[:]
    for i in range(8):
        for j in range(i+1,8):
            t[j]-=t[i]*b[j-i]
    return t

def derivative(a,d):
    # Normalized derivative for W^d a(1/W).
    return [(d-i)*v for i,v in enumerate(a)]

def evaluate(y,l):
    n=Rat(Poly([0,1]))
    p=3*n
    m=(p+1)/2
    L=2*n+2
    d=n+1
    # Recover the two root locations and the parameter of the quadratic
    # by centering the polynomial from (960b) with x=1.
    a=-l*m/n
    rho=n/(p+1)
    eta=rho-1
    b=rho+eta
    z=-rho*eta
    lin=a*n*b
    const3=-((2*n+1)*rho*rho*rho+n*eta*eta*eta)/3
    assert not (const3+2*m*z*b/3).n and not (lin+m*b*l).n
    F=[1,1] # x=1
    M=[(2-L)/(2*m),(1-L)/(2*m)]
    # Determine j3 without the factored indicial equation.
    def op(v,J):
        # Apply the RHS of (934a) to W^v, highest term first.
        ff,mm=mul(F,F),mul(M,M)
        return [v*(v-1)*ff[i]+L*v*ff[i]+2*J[i]*v
                +2*m*(mm[i]-([0,l,z][i]/p))
                -2*(3-i-L)*J[i]/p for i in range(3)]
    J=[0,y,0]
    t=op(-Rat(1)/2,J)[2]
    J[2]=1
    J[2]=(-Rat(1)/4-t)/(op(-Rat(1)/2,J)[2]-t)
    assert not (J[2]+n).n
    b=op(d,J)[0]
    J[0]=1
    J[0]=-b/(op(d,J)[0]-b)
    rem=[Rat(0) for i in range(10)]
    s=[]
    for i in range(8):
        a=op(d-i,J)
        if i==0:
            assert not a[0].n
            s.append(Rat(1))
        else:s.append(-rem[i]/a[0])
        for j in range(3):rem[i+j]+=s[-1]*a[j]
        assert not rem[i].n
    # Form P first, then logarithmic derivative and P''/P.
    P=mul(s,s)
    dP=derivative(P,2*d)
    LP=quotient(dP,P)
    L2=quotient(derivative(dP,2*d-1),P)
    h=[(M[i] if i<2 else 0)-v/2 for i,v in enumerate(mul(F,LP))]
    # Directly form 6m B*/P - 6 F*/P in G941. C/P = h^2 to this order.
    T=[m*e/2-3*f+L*g+r-3*u for e,f,g,r,u in
          zip(mul(F,F,F,LP,LP),mul(F,F,M,LP),mul(F,F,F,LP),mul(F,F,F,L2),mul(F,h,h))]
    R=mul(h,h,h)
    def residual(Y):
        # Compute nabla(P Y)/(P W^3) directly from (940), Y scaled by 6m.
        K=mul(P,Y)
        Kp=derivative(K,2*d+4)
        Lk=mul(LP,K)
        G=quotient([Kp[i]-L*K[i]-m*Lk[i] for i in range(8)],P)
        return [G[i]-2*m*p*R[i]+(6*m*z*h[i-2] if i>=2 else 0)
                +(6*m*l*h[i-1] if i>=1 else 0)
                -3*(lin if i==2 else const3 if i==3 else 0)/(m-1) for i in range(8)]
    # Free polynomial of degrees 1..4 in W, instead of using G943a to compute these.
    for i in range(4):
        T[i]=0
        v=residual(T)[i]
        T[i]=1
        T[i]=-v/(residual(T)[i]-v)
    E=residual(T)
    assert all(not a.n for a in E[:4])
    return E

def audit():
    if not __debug__:raise SystemExit("enable assertions")
    from unequal36 import pair as straight
    eq=pair()
    zero=straight()
    for y in range(8):
        for l in range(8):
            E=evaluate(y,l)
            for i,coeff,den in eq:
                u=sum(a*y**b*l**c for (_,b,c),a in coeff.items())
                assert E[i].n*den==u*E[i].d,(i,y,l)
            if l==0:
                for i,(row,den) in enumerate(zero,start=4):
                    assert E[i].n*den==sum(v*y**j for j,v in enumerate(row))*E[i].d
        print("indeterminate n, x=1, y =",y,"l=0..7 checked",flush=True)
    print("four curved residuals, 8 by 8, and both straight ones at l=0 over Q(n)")

if __name__=="__main__":audit()
