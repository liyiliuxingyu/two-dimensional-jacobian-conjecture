"""G581--583. Exact scalar identity, parity projections, exhaustive small tests."""
import sympy as S

def exact():
    w,c,B,Bp,D,Dp=S.symbols("w c B Bp D Dp")
    b=-2*c
    E=(3*D**2-2*w*D*Dp-(6*B**2+3*b*B-w)*D+
       3*(B**4+b*B**3-w*B**2-b*w**2*B-w**3))
    T=2*B**2/w
    S0=2*c*B/w
    Z=(B**2-D)/w
    V=2*B*Bp
    thetaZ=V-Z-Dp
    new=3*(Z**2-Z-w-S0*(Z-w))-(T-2*Z)*(V-Z-thetaZ+1)
    assert S.cancel(new-E/w**2)==0
    C2,C3,B2,B3=S.symbols("C2 C3 B2 B3")
    poly=-c**2-w+C2*w**2+C3*w**3
    J=S.Poly(E.subs({B:c+B2*w**2+B3*w**3,D:poly,Dp:poly.diff(w)}),w)
    assert J.nth(0)==J.nth(1)==0
    assert S.expand(J.nth(2)-2*c**2*(3-C2))==0
    assert S.expand(J.nth(3).subs(c,0)-C2+3)==0
    print("Exact cubic remainder identity and initial constraints passed")

def parity():
    z,c,e,o,ie,io,s=S.symbols("z c e o ie io sigma")
    A=e+z*o
    T=A**2/z
    P=c*A/z
    I=ie+io
    Z=P+1+s*z+I+A*o
    Ze=c*o+1+ie+e*o
    before=Z**2+Z+s*z+P*(Z+s*z)+T*(A*o+Ze+1)
    after=I**2+I+s**2*z**2+A*o+T*ie+P*I
    assert S.Poly(S.cancel(z**2*(before-after)),z,c,e,o,ie,io,s,modulus=2).is_zero
    # Extract powers of z after replacing io by z*v.
    v=S.Symbol("v")
    poly=S.Poly(S.cancel((z*after).subs({ie:0,io:z*v})),z,v,c,e,o,s,modulus=2)
    even=sum(coef*z**d*v**i*c**j*e**k*o**l*s**m
             for (d,i,j,k,l,m),coef in poly.terms() if d%2==0)
    assert S.Poly(even-z**2*((1+c*o)*v+o**2),z,v,c,e,o,s,modulus=2).is_zero
    print("Parity identity and odd restriction passed")

def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a<<=1
        b>>=1
    return r

def small():
    # Bit d is the coefficient of z^d. No truncation.
    Even=sum(1<<i for i in range(0,80,2))
    tests=roots=0
    for a in range(0,1<<9):
        if a&2:continue
        c=a&1
        o=(a & ~Even)>>1
        sq=mul(a,a)
        for sig in (0,1):
            for I in range(0,1<<8,2):
                tests+=1
                left=(mul(I,I)^I^(sig<<2)^mul(a,o))<<1
                right=mul(sq,I&Even)^mul(c*a,I)
                if left!=right:continue
                roots+=1
                assert sig==0 and I&Even==0
                assert I==mul(o,o)<<1 and (not c or not o)
                if o:assert a&Even==mul(mul(o,o),o)<<2
                if a:assert (a.bit_length()-1)%2==0
    print("Pairs tested over F2",tests,"solutions of the reduced identity",roots)
    # Nonempty second family, not a characteristic zero solution.
    o=4
    a=(mul(mul(o,o),o)<<2)^(o<<1)
    I=mul(o,o)<<1
    assert (mul(I,I)^I^mul(a,o))==0 and I&Even==0 and a==264
    print("Boundary A=z^8+z^3, I=z^5 verified")

if __name__=="__main__":
    exact()
    parity()
    small()
