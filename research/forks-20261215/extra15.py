"""Q205i. Higher precision for the nonzero reduction of S/2."""
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")

n, p, q, T, d, R, B, w, A, I = s.symbols("n p q T d R B w A I")
# p=2 (mod 4), q=2 (mod 4), n=3 (mod 8) in the application.
X=1+A+B
S=p*B+q*B**2+d*w*(1+T*B)+R*w*w+A*X-2*A*B
theta=w*S.diff(w)+n*B*S.diff(B)+I*S.diff(A)
F=s.expand((2*S-X**2)*(theta-X*(n*B+I)) -3*S**2 +S*(d*w+6*X**2-3*X)
           -2*d*w*X**2 - d*R*w**3 -3*X**4 + 3*X**3 - R*w**2*X)
def inv(f):
    return f.xreplace({w:-w,B:-B})
even=s.expand((F+inv(F))/2)
odd=s.expand((X*F-inv(X*F))/2)
for i,U in enumerate((even,odd)):
    if i:
        U-=B*(1+B**2)*((p-2)*A+2*I)
    V=U.subs({n:3+8*n,p:2+4*p,q:2+4*q})
    found=set()
    for (a,b,c,e,*_),v in s.Poly(V,A,I,d,R,n,p,q,w,B,T).terms():
        if not (a or b):
            continue
        # y>1, nu(I)>=y+1, nu(d),nu(R)>1. Targets y+1 and y+2.
        hit=s.multiplicity(2,v)+(a+b-1)+b+c+e
        assert hit>=1+i
        if hit==1+i:
            assert a+b==2 or c+e
        found.add((a,b,c,e))
    print("Q205i","M" if i else "f","coefficient profiles",len(found))
