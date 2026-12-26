"""Exact finite checks for G1756--G1765. No polynomial map is inferred."""
from math import comb

def v(n):
    assert n>0
    return (n & -n).bit_length()-1

def jc(m):
    return (4*m).bit_count()+(m-1).bit_count()-(5*m-1).bit_count()

def validate():
    for m in range(1,257,2):
        assert jc(m)==v(comb(5*m-1,m-1))
        assert v(comb(2*m,m))==m.bit_count()
    for e in range(3,8):
        for m in (1,3,5,7,31):
            c=(1<<e)*m
            central=comb(2*c-3,c-1)
            assert v(central)==e-2+m.bit_count()
            for j in range(1,1<<e):
                z=comb(2*c-3,c-1+j)
                if z:
                    assert v(z)-v(central)>=v(j*(j+1))-e
    for e in range(7,15):
        c=1<<e
        choices=[l for l in range(c//2+1,c-2) if (2*(c-1)**2-1)%l==0]
        assert all(4*l<=3*c for l in choices)
        assert choices=={9:[367],14:[10481]}.get(e,[])
        print("e c L above c/2",e,c,choices)
        assert c//4>=30 and e-2>=4
    for e in (15,16):
        u=(e-1)//2
        assert 10*(e+1-u)<=1<<u and (1<<u)**2<=1<<(e-1)
    target=(8,9,12,16)
    assert all(a&(4*a)==0 for a in target)
    assert all(4*a>=3*b for a,b in zip(target,target[1:]))
    print("Step bounds, ratios and central binomials passed.")

def direct(nmax,mod):
    # f=H E(tH), H=1+H E(f), evaluated one pair of coefficients at a time.
    h=[1]
    f=[0]
    for n in range(1,nmax+1):
        f.append(sum(j*h[j-1]*h[n-j] for j in range(1,n+1))%mod)
        h.append(sum(j*f[j]*h[n-j] for j in range(1,n+1))%mod)
    return f

def second(nmax):
    # Exact coefficient recurrence from f(1-Ef)^3=t(1+t^2 f'').
    f=[0]
    g=[1]
    square=[1]
    cube=[1]
    for n in range(1,nmax+1):
        f.append(int(n==1)+(n-1)*(n-2)*f[n-1]
                 -sum(f[j]*cube[n-j] for j in range(1,n)))
        g.append(-n*f[-1])
        square.append(sum(g[j]*g[n-j] for j in range(n+1)))
        cube.append(sum(g[j]*square[n-j] for j in range(n+1)))
        assert 2*f[n]%(n*(n+1))==0
    return f

def run():
    validate()
    mod=1<<18
    nmax=4096
    f=direct(nmax,mod)
    assert f[:97]==[x%mod for x in second(96)]
    for n in range(1,nmax+1,2):
        assert f[n]%2==int((n-1)&(4*n-1)==0)
    total=0
    for s in range(5,13):
        for u in range(2,s-2):
            d=1<<u
            for m in range(1,101,2):
                n=(m<<s)-d+1
                if n>nmax:
                    break
                k=s-u+jc(m)
                if d<10*k:
                    continue
                assert k<18 and f[n]!=0 and v(f[n])==k
                print("m s u n k",m,s,u,n,k)
                total+=1
    assert total>=8
    print("Compared",total,"valuations and all odd coefficients through",nmax-1)

if __name__=="__main__":
    run()
