"""Exact checks of algebra and finite edge cases in G3114--3128. Not a JC proof."""
import sympy as sy

assert __debug__
w,p,q,x,y,u,v,X,G=sy.symbols('w p q x y u v X G')
h=sy.Function('h')
f=-sy.diff(h(w),w)
g=h(w)+w*f
assert sy.simplify(sy.diff(g,w)-w*sy.diff(f,w))==0
a1,b1=f+G,g+w*G
assert sy.simplify(sy.Matrix([a1,b1]).jacobian([G,w]).det()-G)==0
assert sy.simplify(b1-h(w)-a1*w)==0
print('G3114 formal sweep, derivative and determinant: exact')

a,b,c,d,i,j,s,t=sy.symbols('a b c d i j s t')
mat=sy.Matrix([[a,b],[c,d]])
assert (mat*mat.adjugate()-mat.det()*sy.eye(2)).applyfunc(sy.expand)==sy.zeros(2)
assert sy.expand((mat*sy.Matrix([[i,j],[s,t]])).det()-(a*d-b*c)*(i*t-j*s))==0
print('G3123-24 integer exponent identities: exact')

n,k,B,D,L,M,r,delta=sy.symbols('n k B D L M r delta')
assert sy.expand(2*a*B-n*(a+B+1)-(a-n)*(B-n)-a*B+n*(n+1))==0
K=k+1
assert sy.expand(K*(2*(n*L+r-k*L)-1-delta)-(n*L+r)
                 -(2*K-1)*((n-K)*L+r)-K*(L-delta-1))==0
print('G3122 and G3127 final comparisons: exact')

def valuation_checks(bound=14):
    # ord(w)<0; tied minima of the tangent equation, including resonance
    checks=[0,0,0]
    for n in range(1,bound+1):
        for a in range(-bound,bound+1):
            for c in range(-bound,bound+1):
                if min(a,c)>=0:
                    continue
                for z in range(-bound,0):
                    m=min((n+1)*z,a+z,c)
                    if ((n+1)*z,a+z,c).count(m)<2:
                        continue
                    assert (n+1)*min(a,n*z)==min((n+1)*a,n*c)
                    checks[0]+=1
        for k in range(1,n):
            for a in range(1,bound+1):
                for c in range(a+1,bound+1):
                    if k*c>(k+1)*a:
                        continue
                    for z in range(1,bound+1):
                        rates=((k+1)*z,a+z,c)
                        if rates.count(min(rates))>=2:
                            assert (k+1)*z==c and k*z<=a
                            checks[1]+=1
        for B in range(n,4*bound+1):
            for delta in range(1,1+B//n):
                for z in range(1,4*bound+1):
                    rates=((n+1)*z,B+z,B+delta)
                    if rates.count(max(rates))>=2:
                        assert n*z<=B
                        checks[2]+=1
    return checks

def endpoint_checks(bound=32):
    trials=ends=0
    for n in range(2,bound+1):
        for K in range(2,n+1):
            for B in range(n,4*n+1):
                L,s=divmod(B,n)
                for delta in range(1,L+1):
                    trials+=1
                    if K*(2*(B-(K-1)*L)-1-delta)>=B:
                        continue
                    assert K==n and B==n*delta
                    assert delta!=1 or (B+delta)%n
                    ends+=1
    return trials,ends

print('G3115, G3119, G3127 tied integer rates (n<=14):',valuation_checks())
print('G3127 comparisons and exceptional endpoints (n<=32, B<=4n):',endpoint_checks())
print('Finite loops check examples only. All assertions passed.')
