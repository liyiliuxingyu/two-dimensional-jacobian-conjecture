"""Exact numerical tests for the remaining two-piece models."""
from fractions import Fraction as Q
from itertools import combinations,product,combinations_with_replacement
from math import gcd, floor
def compositions(n,w,b=1):
    if not w:
        if n==0:yield ()
        return
    for x in range(b,n//w[0]+1):
        for v in compositions(n-x*w[0],w[1:],b):
            yield (x,)+v

# a,b=pq/M1,pq/M2, nmax, h1,h2, m, L=p+q+1, KL at n=U=0
DATA={
 "13a":(12,2,13,1,3,7,8,-7),
 "13b":(3,4,6,2,2,7,8,-7),
}
def models(label):
    a,b,nmax,h1,h2,m,L,C=DATA[label]
    h=h1+h2
    for n in range(1,nmax+1):
        # Green matrix at the two ends and all intermediate vertices.
        def B(i,j):
            return Q((a-min(i,j))*(b-n+max(i,j)),a+b-n)
        for r in range(1,(m-1)//2+1):
         for ed in combinations_with_replacement([(2,1),(3,1),(4,1)],r):
          e,d=zip(*ed)
          if sum(e)>m-1:continue
          s=[v-1 for v in e]
          for j in compositions(h,s):
           for t in product(*(range(v*n+1) for v in j)):
            if sum(w*v for w,v in zip(t,s))!=n*h2: continue
            if any(e[i]==e[i+1] and (j[i],t[i])>(j[i+1],t[i+1]) for i in range(r-1)):continue
            u=range(r)
            # A fractional position hits the two neighboring vertices.
            pos=[Q(y,x) for x,y in zip(j,t)]
            interior=[i for i in u if 0<pos[i]<n]
            if sum(j[i]*s[i] for i in interior)<2:continue
            pairs=list(combinations(u,2))
            contact=[[z//j[i] for z in range(t[i],t[i]+j[i])] for i in u]
            k=[h2*(n-v)-sum(s[i]*sum(max(0,l-v) for l in contact[i]) for i in u)
               for v in range(n+1)]
            ki=[sum(k[l] for l in contact[i]) for i in u]
            M=[[sum(B(v,w) for v in contact[i] for w in contact[l]) for l in u] for i in u]
            for E in range(m-sum(e)):
             for c in product(*(range(1+E) if y==3 else range(1) for y in e)):
              if sum(c)>E:continue
              U=sum(s)+E-sum(c)
              KL=C+U-n
              gamma=[ki[i]+c[i]-L*j[i] for i in u]
              # Weighted adjunction with the self-intersections eliminated.
              rhs=KL-sum(Q(s[i]*(gamma[i]-2*s[i]),e[i]) for i in u)
              if rhs<0:continue
              weights=[Q(2*s[i]**2,e[i]) for i in u]
              weights+=[Q(s[i]*s[l]*(e[i]+e[l]),e[i]*e[l]) for i,l in pairs]
              for sol in compositions(rhs,weights,0):
               delta=sol[:r]
               if any((j[i]==1 and delta[i]) or
                      (t[i]%j[i] and gcd(t[i],j[i])==1 and
                       2*delta[i]!=(t[i]%j[i]-1)*(j[i]-t[i]%j[i]-1)) for i in u): continue
               I=[[0]*r for i in u]
               for (i,l),z in zip(pairs,sol[r:]):
                if pos[i]!=pos[l] and (pos[i]%1==0 or pos[l]%1==0 or floor(pos[i])!=floor(pos[l])):
                    if z:break
                elif pos[i]%1:
                    lo=min((j[i]-t[i]%j[i])*(t[l]%j[l]),(j[l]-t[l]%j[l])*(t[i]%j[i]))
                    if z<lo or pos[i]!=pos[l] and z!=lo: break
                I[i][l]=I[l][i]=z
               else:
                if len(set(pos[i] for i in interior))==1 and pos[interior[0]]%1==0:
                    if all(i==l or I[i][l] for i in interior for l in interior):continue
                X=[Q(2*delta[i]-2-gamma[i]-sum(I[i][l]*s[l] for l in u),e[i]) for i in u]
                if any(y%1 for y in X):continue
                # Schur complement of the boundary and the A1 chains.
                R=[[M[i][l]-I[i][l] if i!=l else M[i][i]-X[i]-Q(c[i],2) for l in u] for i in u]
                for i in u:
                    if R[i][i]<=0:break
                    for v in range(i+1,r):
                        for w in range(i+1,r):
                            R[v][w]-=R[i][w]*R[i][v]/R[i][i]
                else:
                    yield n,U,e,j,t,E,c,delta,sol[r:],tuple(map(int,X))

def pair_check():
    for label in DATA:
        rows=list(models(label))
        print(label, 'n U e j t E c delta I square')
        for row in rows:print(*row)
        if label=='13a':
            assert len(rows)==8
            kept=[row for row in rows if any(
                sum(z*z for z in weights)==14-row[0]
                and sum(z*(z-1) for z in weights)==6
                for weights in combinations_with_replacement(range(1,4),7-row[1]))]
            assert len(kept)==2
            assert all(r[0:2]==(2,3) for r in kept)
            print('plane quartic',*kept,sep='\n')
        else:
            assert len(rows)==14
            for n,U,e,j,t,E,c,delta,I,X in rows:
                assert n%2 and all(2*l==n*v for l,v in zip(t,j))
                assert all(z>0 for z in I)
                assert sum((w-1)*v for w,v in zip(e,j))==4

def critical_test():
    import sympy as s
    u,v,t,z,w,a,b,c,d,e,f,g,h,i,j,k,l=s.symbols('u v t z w a b c d e f g h i j k l')
    r=s.Rational
    P=t**3+a*t**2+b*t
    T=t**4+a*t**3+(b+i/3)*t**2+e*t
    B=r(4,3)*t**2+g*t+h
    Q=i*t**3+j*t**2+k*t+l
    X=T+t*u+B*v+r(2,9)*v**2
    Y=P+u+t*v
    M=s.Matrix([u*v-Q,X,Y]).jacobian([t,u,v])
    F=s.expand(s.cancel(M.det().subs(u,Q/v)*v**2))
    G=s.Poly(F.subs({t:z**-2,v:w/z**3})*z**15,z)
    W=[s.factor(G.nth(n)) for n in range(9)]
    A=list(s.symbols('A:8'))
    # Keep a double root at w=1 to order eight.
    sol={i:r(4,9),g:(3*a-8)/27}
    assert s.factor(W[0].subs(sol)-r(4,9)*w*(w*w-1)**2)==0
    assert s.diff(W[0],w,2).subs(sol).subs(w,1)!=0
    X=s.Integer(1)
    for n in range(1,9):
        F1=s.Poly(sum(W[j].subs(sol)*z**j for j in range(n+1)),z,w)
        def coeff(k):
            return s.factor(sum(v*s.expand(X**m).coeff(z,k-p) for (p,m),v in F1.terms() if p<=k))
        val=coeff(n)
        print('order',n,val)
        if n==8:
            assert s.gcd(first.as_numer_denom()[0], val.as_numer_denom()[0]).is_number
            print('order seven and eight numerators are coprime')
            break
        if n==7:
            first=val
        else:
            uvar={1:a,2:j,3:h,4:k,5:b,6:l}[n]
            assert s.diff(val,uvar).is_number and s.diff(val,uvar)!=0
            res=s.solve(val,uvar)[0]
            sol={t1:t2.subs(uvar,res) for t1,t2 in sol.items()}
            sol[uvar]=res
            X=X.subs(uvar,res)
        X+=A[n]*z**n
        F1=F1.diff(w)
        X=X.subs(A[n],s.solve(coeff(n).subs(sol),A[n])[0])
    print('double root impossible')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    pair_check()
    critical_test()
