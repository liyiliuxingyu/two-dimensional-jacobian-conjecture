"""G3548-51. Exact rational identities in independent coordinates T and R."""
from sympy import cancel, diff, symbols, expand

t,r,x,z,u,d,k,tau,M,H=symbols("t r x z u d k tau M H")
i=-1-r
L=t/(t-1)
J=d*(i+L*r)
# In log X, log Z rows, the columns are partials in t,r.
Xrow=(-d/t, -1/i)
Zrow=(-d/(t-1),1/r)
def wedge(A,B):
    return A[0]*B[1]-A[1]*B[0]
def logrow(f):
    return tuple(diff(f,a)/f for a in (t,r))
den=wedge(Xrow,Zrow)
assert cancel(den)!=0
assert cancel(wedge(logrow(t),logrow(r))/den+i/J)==0
factor=cancel(wedge(logrow(t-1),logrow(J))/den)
assert cancel(factor+d*L*(L-1)*i*r/J**2)==0
assert cancel(L*(L-1)-t/(t-1)**2)==0
print("both wedges over Q(t,r,d): verified")
e=((d-1)*tau-M-d*(d-2)*H)/d
assert expand(d*(tau-(d-2)*k-2*e)-2*M-(d-2)*(2*d*H-d*k-tau))==0
print("degree identity: verified")
for n in range(2,18):
    F=1+x*t**n+z*(t-1)**n
    D=diff(F,t)
    crit={x:-t**(1-n),z:(t-1)**(1-n)}
    assert cancel(F.subs(crit))==cancel(D.subs(crit))==0
    Phi=u**n+x+z*(1-u)**n
    assert cancel(u**n*F.subs(t,1/u)-Phi)==0
    assert cancel(D.subs(t,1/u)+u**(2-n)*diff(Phi,u)-n*u**(1-n)*Phi)==0
    assert cancel(t*D-n*(-1+z*(t-1)**(n-1))-n*F)==0
print("critical values, reciprocal derivative, Euler relation: d=2..17")
