"""G3184--3192. Exact identity checks and finite diagnostics, not a general proof."""
import sympy as s

assert __debug__
u,z,t,Q,P,a,b,c,d,n,U,V,X,Y=s.symbols("u z t Q P a b c d n U V X Y")
f,g,h=(s.Function(name)(t) for name in ("f","g","h"))
W=lambda A,B:s.diff(A,t)*B-A*s.diff(B,t)
E,W0=W(f,h),W(g,h)
J=s.diff(f,t)+X*s.diff(g,t)+Y*s.diff(h,t)
assert s.expand(J*h-E-X*W0-(f+X*g+Y*h)*s.diff(h,t))==0
for nn in range(2,17):
    A=U**nn+V**nn-U*V**(nn-1)
    C=V**(nn-1)*U
    B=U**(nn-1)*V+3*V**nn
    T=A+P*B
    ww=s.diff(T,U)*s.diff(C,V)-s.diff(T,V)*s.diff(C,U)
    assert s.expand(nn*C*s.diff(T+Y*C,U)-V*ww-nn*(T+Y*C)*s.diff(C,U))==0
print("G3184, G3186, G3188: both eliminations, chart and homogeneous signs")
pairs,three,shallow=0,0,0
for m in range(1,35):
    for j in range(0,35):
        for val in range(1,16):
            for power in range(1,63):
                orders=(m*val,1+j*val,power)
                H=min(orders)
                if orders.count(H)<2:
                    continue
                if j==0 and m*val>1 and power==1:
                    # A nonzero constant plus a multiple of the transcendental Q.
                    continue
                if orders[0]==orders[1]==H:
                    assert m==j+1 and val==1
                    if H<power:
                        shallow+=1
                if orders.count(H)==3:
                    three+=1
                    # Nonzero stationary point of a z^m+b z^j, j=m-1.
                    p=a*z**m+b*z**j+c*Q
                    if j==0:
                        assert s.diff(p,z)==a
                    else:
                        root=-j*b/(m*a)
                        assert s.cancel(s.diff(p,z).subs(z,root))==0
                        assert s.diff(p.subs(z,root),Q)==c
                else:
                    pairs+=1
                S=H-val
                assert 0<=S<=min((m-1)*val,j*val,power-val)
print("G3185: finite two-way, three-way and shallow ties",pairs,three,shallow)
# The CRT/Euclidean argument requires the remainder to have lower degree.
W1,R,H,Z,L,B,C=s.symbols("W1 R H Z L B C")
assert s.expand(W1*(P-L)*H-R*H-B*C-((W1*P-(W1*L+R))*H-B*C))==0
triples=0
for nn in range(2,55):
    for bb in range(1,nn):
        for cc in range(bb):
            i,j=nn-bb,nn-cc
            for uu in range(2,(j-1)//i+1):
                assert bb>=uu and j>uu*i
                triples+=1
                for first,second in ((1,0),(0,1),(2,1)):
                    order=(bb-1)*first+bb*second
                    if second>0:
                        assert order>=uu
                    if order+first+second<=uu:
                        assert (first,second,bb)==(1,0,uu)
print("G3188--3190: finite strict degree triples",triples)
# Reduced fibres survive on the axes even for a contracted line.
for uu in range(1,20):
    y=P**uu*Q
    assert s.diff(y,Q)==P**uu
    assert s.diff(y/P,Q)==P**(uu-1)
print("G3191: jacobian coefficients and the parallel pencil")
print("Arguments about continuous parameter families use the written proofs.")
