"""Propagate sparse convolutions using only a gap of length j-1 at the high end."""
from math import gcd
def ranges(j,z):
   s=j+z;n=4*z+2-j;l=3*z+1
   assert j<=2*z
   for d in range(l,4*s-n+1):
      e=4*s-d
      if e<l:continue
      def pos(i,sel):
         return i==0 or i==s or (not sel and i==n) or i>=l
      def neg(i):
         return i==0 or i>=j
      M={i for i in range(d+1) if pos(i,True) and neg(d-i)}
      H={i for i in range(e+1) if pos(i,False) and neg(e-i)}
      if not ({0,d}<=M and {0,e,n}<=H):continue
      if len(H)<3 or len(M)<3:continue
      yield d,e,M,H

def propagate(s,n,d,e,M,H):
   must= [{0,d},{0,n,e}]
   D={0,s,2*s,3*s,4*s,n}
   poss=[set(M),set(H)]
   did=True
   while did:
      did=False
      if not all(must[i]<=poss[i] for i in range(2)):return 'missing'
      pairs=[[] for _ in range(4*s+1)]
      for x in poss[0]:
         for y in poss[1]:pairs[x+y].append((x,y))
      for k,P in enumerate(pairs):
         if not P and k in D:return 'no pair'
         if len(P)==1:
            pair=P[0]
            if k in D:
               for i in range(2):
                  if pair[i] not in must[i]:
                     must[i].add(pair[i])
                     did=True
            else:
               for i in range(2):
                  if pair[i] in must[i]:
                     if pair[1-i] in must[1-i]:return 'unique'
                     if pair[1-i] in poss[1-i]:
                        poss[1-i].remove(pair[1-i])
                        did=True
         elif len(P)==2 and k not in D:
            if any(x in must[0] and y in must[1] for x,y in P):
               for pair in P:
                  for i in range(2):
                     if pair[i] not in must[i]:
                        must[i].add(pair[i]);did=True
   for I in poss:
      a=s
      for i in I:a=gcd(i,a)
      if a>1:return "rotation"
   return [poss,must]


from collections import Counter

def run(b):
   count=Counter()
   num=0
   equal=0
   for j in range(4,b+1,2):
      for z in range(j//2,j-1):
         s=j+z
         n=4*z+2-j
         if gcd(n,s)!=1:continue
         assert 2*z<n<3*z and 2*z<s<=3*z
         num+=1
         if j==2*z:equal+=1
         for d,e,M,H in ranges(j,z):
            a=propagate(s,n,d,e,M,H)
            assert isinstance(a,str),(j,z,d,e,a)
            count[a]+=1
   print("through, parameters, j=2z",b,num,equal)
   print("survived initial gaps",sum(count.values()),"excluded",sorted(count.items()))
if __name__=="__main__":run(64)
