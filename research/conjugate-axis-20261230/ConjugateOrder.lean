import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Int.Basic

namespace ConjugateOrder

theorem commonHigh (s b D r : ℤ) (hs : 0<s) (hb : 0<b)
    (hr : 0<r) (h : s*b+(s-D)*r≤0) : s<D := by
  by_contra bad
  have : D≤s := by omega
  nlinarith

theorem forceIndex (s l m d q : ℤ)
    (hs : 0<s) (hl : 1≤l)
    (h1 : l*q=s*(l+1)+(s+1)*m)
    (h2 : q≤(s+1)*d-2) (h3 : l*d≤m+l+1) :
    l=1 ∧ d=m+2 ∧ q=(s+1)*d-2 := by
  have hlq := mul_le_mul_of_nonneg_left h2 (show 0≤l by omega)
  have hld := mul_le_mul_of_nonneg_left h3 (show 0≤s+1 by omega)
  have eq : l=1 := by nlinarith
  subst l
  have hd : d=m+2 := by
    by_contra h
    have : d≤m+1 := by omega
    nlinarith
  subst d
  refine ⟨rfl,rfl,?_⟩
  nlinarith

theorem otherIndex (s v d : ℤ) (hs : 0<s)
    (h : (s+1)*(v+2)-2≤(s+1)*d-2) (hb : d≤v+2) : d=v+2 := by
  by_contra hbad
  have : d≤v+1 := by omega
  nlinarith

theorem coefficient (l u v k m : ℤ)
    (hu : k=l-1-u) (hm : m=u+l*v) : m+l+1+k=l*(v+2) := by
  nlinarith

theorem lowBudget (a r h n j e : ℤ)
    (hn : 0<n) (ha : n*j=h*a) (hh : 0<h)
    (he : 0<e) (hcost : r*a+e≤n) : r*j<h := by
  have h1 := mul_le_mul_of_nonneg_left hcost hh.le
  have h2 := congrArg (fun t => r*t) ha
  change r*(n*j)=r*(h*a) at h2
  have h3 : n*(r*j)<n*h := by nlinarith
  exact lt_of_mul_lt_mul_left h3 hn.le

theorem noCancellation (l J g r : ℤ) (hj : 0<J) (hg : 0≤g)
    (hr : r=J*l) (hcount : J*(l+g)≤r) : g=0 := by
  by_contra h
  have : 0<g := by omega
  nlinarith

theorem excess (r D l s m J g : ℤ) (hr : r=J*l)
    (hD : l*D=s*(l+1)+(s+1)*m) (hg : g=s-J*m) :
    r*D-s*(r+s+1)-s = s*(J-1)-(s+1)*g := by
  linear_combination (D-s)*hr + J*hD + (s+1)*hg

theorem outsideCount (s J g : ℤ) (hs : 0<s) (hj : 1<J)
    (h : (s+1)*g≤s*(J-1)) : g≤J-2 := by
  by_contra hb
  have : J-1≤g := by omega
  nlinarith

theorem traceOrder (j s I : ℤ) (hj : 0<j) (hi : 2≤I)
    (h : j=s-I+1) : 2≤s := by omega

theorem boundary (s r x : ℤ) (hs : 2≤s)
    (hr : 0<r) (hx : 0≤x) : 0<(s-1)*r+x := by nlinarith

#print axioms commonHigh
#print axioms forceIndex
#print axioms otherIndex
#print axioms coefficient
#print axioms lowBudget
#print axioms noCancellation
#print axioms excess
#print axioms outsideCount
#print axioms traceOrder
#print axioms boundary

end ConjugateOrder
