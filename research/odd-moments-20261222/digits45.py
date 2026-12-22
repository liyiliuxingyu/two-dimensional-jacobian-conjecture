"""Small divisors and ternary witnesses in G1691--G1695."""
from math import comb
def digits(n):
    a=[]
    while n:
        n,b=divmod(n,3)
        a.append(str(b))
    return ''.join(a[::-1]) or '0'
def carries(x,y):
    k=0
    t=0
    while x or y or k:
        k=(x%3+y%3+k)//3
        x//=3
        y//=3
        t+=k
    return t
if __name__=='__main__':
    for e,trial in enumerate(([1],[1,17],[1,7]),5):
        c=3**e
        assert trial==[L for L in range(1,c-2) if (2*(c-1)**2-1)%L==0]
        n=2*c//3+1
        assert c+max(trial)<2*n<=2*c-1 and n%3==1
        assert carries(n-1,6*n-1)==0 and comb(7*n-2,n-1)%3
        print('c',c,'L',trial,'n',n)
    chain=(81,95,104,122,138,162,173,203,208,243)
    for a in chain:
        assert not carries(a,6*a)
        print(a,digits(a),digits(6*a),digits(7*a))
    assert all(23*b<=27*a for a,b in zip(chain,chain[1:]))
    for n in range(1,251):
        assert comb(12*n+2,3*n)%3==comb(4*n,n)%3
        assert bool(comb(4*n,n)%3)==(carries(n,3*n)==0)
    for c in range(9,90001,9):
        B=2*c//3
        P=1
        while 3*P<B:P*=3
        if 3*B<=4*P:n=P
        elif 2*B<=3*P:n=4*P//3
        elif B<=2*P:n=3*P//2
        elif 4*B<=9*P:n=2*P
        else:n=9*P//4
        assert 3*B//4<=n<B and not carries(n,3*n)
        assert 3*c-1<=2*(3*n+1)<=4*c-4
    print('G1694, integer checks through c=90000')
    for d in range(2,36):
        m=3**d+1
        assert not any(carries(i,j) for i,j in ((m,m),(2*m-1,6*m),(m-1,6*m)))
    print('G1691b, m=1+3^d through d=35')
