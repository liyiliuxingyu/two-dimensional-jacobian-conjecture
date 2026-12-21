"""Independent polynomial identity checks for G759-763, G788-792."""
import sympy as sp

w,Q,t,z,b,s,x,y,c2,c3=sp.symbols("w Q t z b s x y c2 c3")


def jac(U,V,u,v):
    return U.diff(u)*V.diff(v)-U.diff(v)*V.diff(u)


def eq(a,b=0):
    assert sp.cancel(a-b)==0, (a,b)


def chart(k, c2, c3):
    # k=3 and k=4 refer to t^k z in the coordinate w.
    if k==3:
        Z=w*Q**3-b*Q**2-Q
        Y=s**3*z+s**2
    else:
        Z=w*Q**4-(c3*(b*b-c3)+2*b*c2)*Q**3-(c2+b*c3)*Q**2-c3*Q
        Y=s**4*z+c3*s**3+c2*s**2
    W=sp.expand((z-Z.subs({w:0,Q:1/t}))*t**k)
    eq(Z.subs({w:W,Q:1/t}),z)
    eq(jac(1/s,Y,s,z),-s**(k-2))
    eq(jac(W,1/t,t,z),t**(k-2))
    eq((-s/t).subs(s,t-z-b).subs({z:Z,t:1/Q}),Q*(Z+b)-1)
    # Two Laurent substitutions, without any series truncation.
    y_series=sp.expand(Y.subs(s,1/Q-z-b).subs(z,Z))
    assert sp.Poly(y_series,Q).nth(0).diff(w)==1
    zxy=sp.solve(Y.subs(s,1/x)-y,z)[0]
    wxy=sp.expand(W.subs(t,1/x+z+b).subs(z,zxy))
    assert sp.Poly(wxy,x).nth(0).diff(y)==1
    eq(jac(wxy,1/(1/x+zxy+b),x,y),-(1+x*(zxy+b))**(k-2))
    print("chart",k,"y at Q=0:",sp.Poly(y_series,Q).nth(0),
          "w at x=0:",sp.Poly(wxy,x).nth(0))
    return W


def unrestricted_coefficients():
    # Symbols represent values and first derivatives at an arbitrary w!=0.
    B,D,A,Bp,Dp=sp.symbols("B D A Bp Dp")
    Ap=(A-B+3*w*Bp+b/2)/w
    C=(D-3*B**2+2*A*B)/w
    Cp=(Dp-6*B*Bp+2*Ap*B+2*A*Bp-C)/w
    Gp=(6*B**2+3*b*B-w-3*D+2*w*Dp)/(3*w**2)
    Fp=Gp+2*B*Bp/w-B**2/w**2
    Tp=(Bp*C+A*Fp-B*Cp-b/2)/w
    Uw=Q**2+2*Bp*Q+Fp
    Uq=2*w*Q+2*B
    Vw=Q**3+Ap*Q**2+Cp*Q+Tp
    Vq=3*w*Q**2+2*A*Q+C
    J=w*Q**4-b*Q**3-Q**2+b*Q-1
    E=(3*D**2-2*w*D*Dp-(6*B**2+3*b*B-w)*D
       +3*(B**4+b*B**3-w*B**2-b*w**2*B-w**3))
    eq(3*w**3*(Uw*Vq-Uq*Vw-J),-E)
    eq(Uw.subs(Q,-B/w),Gp)
    eq(Vq.subs(Q,-B/w),D/w)
    print("cubic residual exactly -E/(3w^3) at arbitrary first jets")


def plane_check():
    Z=x**3*y-x
    h=1+x*(Z+b)
    R=h*(h*y+1-x**2*y)-b*(Z+b)
    W=h*R
    eq(W,(t**3*z+t**2+b*t).subs({t:h/x,z:Z}))
    eq(W*(x/h)**2-b*x/h,h*(x**2*y-1)+1)
    eq(W*(x/h)**3-b*(x/h)**2-x/h,Z)
    eq(jac(W,x/h,x,y),-h)
    # C* is parametrized by x!=0, not the complete line.
    for Z in (x**3*y-x,x**4*y-c2*x**2-c3*x):
        h=1+x*(Z+b)
        arg=sp.solve(h,y)[0]
        eq(Z.subs(y,arg),-b-1/x)
    print("reverse chart and puncture identities checked")


def count():
    rows=0
    for r in range(1,65):
        for k,d,q,p,I,J,c in ((3,3*r+1,2*r+1,3*r+1,2,3,1),
                              (4,4*r+1,3*r+1,8*r+2,3,8,2),
                              (4,4*r+1,4*r+1,7*r+2,4,7,-1)):
            v=k-2
            assert d==k*r+1
            assert J-I*v==c and I+J-1==(k+1)*(k-2)
            for deg,M,f in ((q,I,1),(p,J,v)):
                # For fixed j only the minimum possible i can maximize k*j-i.
                feasible=[]
                for j in range((k+1)*deg+1):
                    i=max(0,(d*j-deg+r-1)//r)
                    if i+j<=(k+1)*deg:
                        feasible.append((k*j-i,j))
                assert [u for u in feasible if u[0]>=M]==[(M,f)]
                rows+=1
    print("support maxima",rows)


if __name__=="__main__":
    chart(3,c2,c3)
    chart(4,c2,c3)
    unrestricted_coefficients()
    plane_check()
    count()
