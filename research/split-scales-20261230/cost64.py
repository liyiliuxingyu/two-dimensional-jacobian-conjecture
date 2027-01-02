"""G3751-3752. Certify the threshold under the indicated geometric inputs."""
from math import gcd

for n in range(20,34,2):
    p,q=n-1,n//2
    assert p==2*q-1 and gcd(p,q)==1 and n==2*q
    A=(p-1)*(q-1)
    def qcost(K,c):
        E=n-1-2*c
        return (2*(A-2)*K*K-(n-1)*(n-4)*(K+c)
                -2*(n-1)*(n-2)*E)
    def single(K):
        return (A-1)*K*K-K-(n-1)*(n-4)-(n-1)*(n-2)*(n-3)
    assert A>2
    assert 32*(A-2)>(n-1)*(n-4)
    assert qcost(8,3)-qcost(8,2)==(n-1)*(3*n-4)>0
    assert qcost(8,2)==2*(A-2)*64-(n-1)*(8*(n-4)+2*(n-2)*(n-1)-2*(3*n-4))
    print(n,qcost(8,2),single(8))
    if n<32:
        assert min(qcost(8,2),single(8))>0
    else:
        assert qcost(8,2)<0<single(8)
        assert qcost(8,3)>0 and qcost(10,2)>0
        assert qcost(8,2)+2*(n-1)*(n-2)>0
print("At 32 the inequalities used here require two colors, K=8, E=27.")
