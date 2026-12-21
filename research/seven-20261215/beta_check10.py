"""G135d. Direct interpolation and plane determinant over Q."""
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")

R,a,z,w,b,n,f,g,q0,q1,q2,r0,r1,r2,s0,s1,s2 = ring(
    "a,z,w,b,n,f,g,q0,q1,q2,r0,r1,r2,s0,s1,s2", QQ)
zero=R.zero
one=R.one


def planes(triangle):
    B=b if triangle else zero
    P=z**3-w**3-3*B*z*w-B**3
    A=a*w+B*a*a
    R0=r0+r1*a+r2*a*a
    q=q0+q1*a+q2*a*a
    Ra=w*w+B*a*w+B*B*a*a
    G=Ra*(w+R0-B*a) if triangle else w**3+R0*w*w+(s0+s1*a+s2*a*a)*w
    assert not P.compose(z,A).rem(a**3-1)

    def interpolate(val):
        val=val.rem(a**3-1)
        e0,e1,e2=[val.coeff_wrt(a,i) for i in range(3)]
        n1=(w*w*e1-B*B*e2).exquo(w**3-B**3)
        n2=(w*e2-B*e1).exquo(w**3-B**3)
        pol=e0-2*B*w*n2+z*n1+z*z*n2
        assert not (pol.compose(z,A)-val).rem(a**3-1)
        return pol

    Y=interpolate(a*Ra*G)+n*w*P
    X=interpolate((a*a*w+q)*a*Ra*G)+(f*z+g*w)*P
    assert X.coeff_wrt(w,6)==one and Y.coeff_wrt(w,4).coeff_wrt(z,1)==one
    assert X.coeff_wrt(z,1).coeff_wrt(w,4)==q0+r1+B
    assert X.coeff_wrt(z,2).coeff_wrt(w,3)==q1+r2
    assert X.coeff_wrt(z,4)==f and Y.coeff_wrt(z,3).coeff_wrt(w,1)==n
    for pol,u,v in [(X,12,6),(Y,11,5),(P,9,3)]:
        assert all(3*i+2*j<=u and i+j<=v for (_,i,j,*_) in pol)
    DX,DY=([P*pol.diff(i)-pol*P.diff(i) for i in (z,w)] for pol in [X,Y])
    D=DX[0]*DY[1]-DX[1]*DY[0]
    return D

def jets(triangle):
    D=planes(triangle)
    coeff={}
    for (ia,iz,iw,*rest),value in D.items():
        assert ia==0
        i,j=36-3*iz-2*iw,15-iz-iw
        assert min(i,j)>=0
        if i+j<=7:
            coeff[i,j]=coeff.get((i,j),zero)+R.from_dict({(0,0,0,*rest):value})
    B=b if triangle else zero
    first={n:one,q0:-r1-B,q1:3*one/2-r2,f:3*one/8}
    coeff={ij:val.compose(first) for ij,val in coeff.items()}
    assert all(not c for (i,j),c in coeff.items() if i+j<3)
    assert [coeff[3-i,i] for i in range(4)]==[
        3*one,r0-2*q2,2*g+3*r1/2,3*one/8]
    tangent={g:9*one/8-3*r1/4,q2:r0/2-9*one/4}
    coeff={ij:val.compose(tangent) for ij,val in coeff.items()}

    # Reuse z,w as t,L in the shifted determinant.
    center=-one/2
    for step in range(1,5):
        shifted=sum((c*z**(i+j-3)*(w+center)**i for (i,j),c in coeff.items()
                     if 3<=i+j<=step+3 and c),zero).coeff_wrt(z,step)
        F,H,M=[shifted.coeff_wrt(w,index) for index in range(3)]
        print(triangle,step,F,H,M)
        if step==1:
            repl={r1:9*one/4,r2:9*one/8}
        elif triangle:
            if step==3:
                assert F==27*one/512
                return
            repl={r0:zero,b:3*one/16}
        elif step==2:
            repl={s1:9*r0/8-27*one/32,s2:3*r0/16+27*one/64}
        elif step==3:
            repl={r0:27*one/16,s0:945*one/1024}
        else:
            assert F==81*one/1024
            return
        assert not F.compose(repl) and not H.compose(repl)
        x,y=repl
        if not triangle and step==3:
            assert H+8*F==(-48*r0+81*one)/256
            assert F.diff(s0)==one/8
        else:
            A,B,C,E=[v.diff(i) for v in (F,H) for i in (x,y)]
            assert all(val.is_ground for val in [A,B,C,E])
            assert A*E-B*C
        center -= z**step*M.compose(repl)/9
        assert center.coeff_wrt(z,step)==(
            [3*one/8,-45*one/64] if triangle else
            [3*one/8,-21*one/32,145*one/128])[step-1]
        print("center",center)
        coeff={ij:val.compose(repl) for ij,val in coeff.items()}


if __name__=="__main__":
    jets(True)
    jets(False)
