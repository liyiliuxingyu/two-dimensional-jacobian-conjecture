import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace CubicContact

theorem scale (r m G d s : ℤ) (hd : d=m+2) (hs : s=r*m+G) :
    r*d-(r+s+1)=r-G-1 := by
  subst d s
  nlinarith

theorem matchOne (a b c A B C : ℤ) (h : 0≤A+B+C)
    (hr : a+b+c<0) : a<A ∨ b<B ∨ c<C := by omega

theorem halfPositive (j r d q : ℤ) (hd : d<r)
    (hj : r≤2*j) (hq : 2*j-d≤q) : 0<q := by omega

theorem thirdPositive (j r d q k : ℤ) (hr : 0<r) (hj : 0<j)
    (hd : d<r) (hg : 3*j=r*k) (hq : 2*j-d≤q) (hn : q<0) :
    k=1 := by
  by_contra h
  rcases lt_or_gt_of_ne h with h₁|h₁
  · have : k≤0 := by omega
    nlinarith
  · have : 2≤k := by omega
    nlinarith

theorem halfNegative (j r k : ℤ) (hr : 0<r) (hj : -r<j)
    (hneg : j<0) (hg : 2*j=r*k) : k= -1 := by
  by_contra h
  rcases lt_or_gt_of_ne h with h₁|h₁
  · have : k≤ -2 := by omega
    nlinarith
  · have : 0≤k := by omega
    nlinarith

theorem thirdBranch (r j d q k : ℤ) (hr : 0<r)
    (hd : d<r) (hj : 2*j= -r) (hk : 1≤k)
    (hq : k*r+j-d≤q) (hn : q<0) : k=1 ∧ r<2*d := by
  have h : k=1 := by
    by_contra h
    have : 2≤k := by omega
    nlinarith
  subst k
  constructor
  · rfl
  · nlinarith

theorem singleBound (k m B e : ℤ) (hb : 0<B)
    (hj : e=(k-1)*B-2) (he : m*B≤e) : m+2≤k := by
  by_contra h
  have : k≤m+1 := by omega
  nlinarith

theorem multipleBound (m n g p r : ℤ) (hm : 1≤m)
    (hn : 4≤n) (hp : n≤p) (hg : m*p≤g) (hr : g≤r-2) :
    4*m+2≤r ∧ 6≤r := by constructor <;> nlinarith

theorem cubicRestriction (m R G r : ℤ) (hm : 1≤m)
    (hr : 0<R) (hg : 3*m*R≤G) (hd : r<2*(r-G-1)) :
    6*R+2<r := by nlinarith

#print axioms scale
#print axioms matchOne
#print axioms halfPositive
#print axioms thirdPositive
#print axioms halfNegative
#print axioms thirdBranch
#print axioms singleBound
#print axioms multipleBound
#print axioms cubicRestriction

end CubicContact
