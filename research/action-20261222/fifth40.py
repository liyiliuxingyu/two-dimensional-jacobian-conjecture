"""G1299–1313. Angular forms and residue in the two remaining charts."""
import sympy as s

v,u,z,a,b,A,B,L,N,Y,S=s.symbols("v u z a b A B L N Y S")
for e in range(2,17):
    for j in range(1,e):
        l=e//s.igcd(e,j)
        h=e//l
        for m in range(1,j//h+1):
            assert (e-h*m<=1)==(h==1 and j==e-1 and m==j)
print("non-axis pole arithmetic (finite cross-check) degrees 2..16")
for N0 in range(2,61):
    for r in range(1,N0):
        for k in range(r+1,N0):
            l1,l2=[N0//s.igcd(N0,i) for i in (r,k)]
            choices={i*k%N0 for i in range(0,N0,l1)}
            assert len(choices)==l2//s.igcd(l1,l2)
print("inertia image counts (finite cross-check) degrees 2..60")
for p in (1,2):
    q=5-p
    T=(v-1)**p*(v-u)**q/v**2
    M=(v-1)**(p-1)*(v-u)**(q-1)
    U=a*v**2/M
    V=b*v/M
    C=(2-p)*u+2-q
    assert s.cancel(T.diff(v)*v**3/M-3*v**2-C*v+2*u)==0
    dW=U*(A*T).diff(v)+V*(B*T).diff(v)
    res=s.residue(dW,v,0)
    assert s.expand(res-B*b*C+2*A*a*u)==0
    print("zero orders",p,q,"residue",res)
alpha,beta,i,j,l,D=s.symbols("alpha beta i j l D")
assert s.expand((beta*i/l-(D-alpha*i/l))-(alpha+beta)*i/l+D)==0
assert s.expand(2*l*(i+j)-4*l*j-2*l*(i-j))==0
print("angular exponent identities")
