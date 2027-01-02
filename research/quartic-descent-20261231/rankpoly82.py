from flint import fmpq_mat, fmpq_poly, fmpq
A=fmpq_poly([0,1,15,72,144])
h=fmpq_poly([0,1,60,768,4608,13824,18432])
w=fmpq_poly([0,1])
C=A//w
def der(P):return P.derivative()
def system(z):
    L=6+2*z
    cols=[der(A)*w**i-2*A*der(w**i) for i in range(L+1)]+[3*h*w**i for i in range(2*z)]
    M=fmpq_mat([[P[i] for P in cols] for i in range(L+4)])
    return M

assert 3*der(A)*h-2*A*der(h)==w
assert (h**2-fmpq(1024,9)*A**3).degree()==4
def column(P):
    # Canonical reduction using pivot degrees 0,1,2,6,7,...
    R=P
    for i in range(P.degree(),5,-1):
        k=w**(i-3)*R[i]/(144*(10-2*i))
        R-=der(A)*k-2*A*der(k)
    for j in (0,1,2):
        k=w**j*R[j]/(1-2*j)
        R-=der(A)*k-2*A*der(k)
    assert R==sum(R[i]*w**i for i in (3,4,5))
    return [R[i] for i in (3,4,5)]
cols=[column(3*h*w**i) for i in range(8)]
for i,f in enumerate(cols):print(i,*f)
print("dets",fmpq_mat([cols[i][:2] for i in (0,1)]).det(),fmpq_mat([cols[i] for i in (0,1,7)]).det())
print("constant",column(w**0))
assert all(p[-1]==0 for p in cols[:7])
assert fmpq_mat([cols[i] for i in (0,1,7)]).det()!=0
for z in range(1,19):
    M=system(z)
    R,r=M.rref()
    piv=[next(i for i in range(M.ncols()) if R[j,i]) for j in range(r)]
    expected=list(range(2*z+9))+([2*z+14] if z>=4 else [])
    assert piv==expected
    print("z",z,M.nrows(),M.ncols(),r,"free",M.ncols()-r)
