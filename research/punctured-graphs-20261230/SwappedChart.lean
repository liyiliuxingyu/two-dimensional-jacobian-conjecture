import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SwappedChart

theorem unitShift (a b c : ℤ) (h : b*c=a^2-1) :
    b*c-a^2= -1 := by linarith

theorem signBoth (a b d r s e : ℤ) (hb : 0<b) (hd : 0<d)
    (hr : 2≤r) (hs : 0<s) (he : 0<e) :
    d*(a-b-e)<a*d+b*s*(r-1) := by
  have hpos := mul_pos (mul_pos hb hs) (show 0<r-1 by omega)
  nlinarith

theorem signOne (a b d r s e : ℤ) (ha : 1≤a) (hb : 0<b)
    (hd : 0<d) (hr : 2≤r) (hs : 0≤s) (he : 0<e) :
    d*(-b+a-1-e)+d+r-1 < b*(r-1)*s+a*(d+r-1) := by
  have hpos := mul_nonneg (mul_pos hb (show 0<r-1 by omega)).le hs
  nlinarith

theorem swapPositive (d e r s : ℤ) (hd : 0<d) (he : 0<e)
    (hr : 2≤r) (hs : 0≤s)
    (h : (r-1)*s=r-1-d*(1+e)) : s=0 ∧ d*(1+e)=r-1 := by
  have h1 : s=0 := by
    by_contra hn
    have hp : 1≤s := by omega
    nlinarith
  rw [h1] at h
  constructor
  · exact h1
  · linarith

theorem reduced (r j : ℤ) (hr : 3≤r) (hj : 1≤j)
    (he : j-1+r-2=0) : False := by omega

theorem yOrder (d u r e t : ℤ) (hr : 2≤r)
    (hd : d=(r-1)*(u+1)) (he : (r-1)*t=d*(1+e)+r-1) :
    t=1+(e+1)*(u+1) := by
  apply mul_left_cancel₀ (show r-1≠0 by omega)
  linear_combination he+(1+e)*hd

theorem weight (d u r e t s : ℤ) (hd : 0<d)
    (hu : d=(r-1)*(u+1)) (he : (r-1)*t=d*(1+e)+r-1)
    (hs : t+u=d*s) : (r-1)*s=e+2 := by
  apply mul_left_cancel₀ (ne_of_gt hd)
  linear_combination -(r-1)*hs+he-hu

theorem unitDet (u d k : ℤ) (h : d*k=u^2-1) :
    u^2-d*k=1 := by linarith

theorem degreeK (r u d k : ℤ) (hu : 0<u)
    (hd : d=(r-1)*(u+1)) (he : d*k=u^2-1) :
    u=1+(r-1)*k := by
  apply mul_left_cancel₀ (show u+1≠0 by omega)
  linear_combination k*hd-he

theorem collapse (u r k : ℤ) (hp : 1≤k) (hu : u=1+(r-1)*k)
    (he : r*k≤u) : k=1 ∧ u=r := by
  have h1 : k=1 := by nlinarith
  rw [h1] at hu
  exact ⟨h1,by linarith⟩

theorem balanced (r s e : ℤ) (hr : 2≤r-2) (hs : 0<s)
    (he : (r-1)*s=e+2) (hw : e=s) : r=4 ∧ s=1 ∧ e=1 := by
  have h1 : s=1 := by nlinarith
  rw [h1,mul_one] at he
  omega

theorem omitted (s w v t : ℤ) (hs : 0<s) (hw : 1-s≤w)
    (he : t≤ -3*s+v) (hd : -s+w-1≤t)
    (hv : v=0 ∨ w= -5*s) : False := by
  rcases hv with h|h <;> omega

theorem top (h : ℤ) (hp : 1≤h) :
    4+12*h>1+4*h ∧ 4+12*h+1+4*h=5+16*h := by omega

#print axioms unitShift
#print axioms signBoth
#print axioms signOne
#print axioms swapPositive
#print axioms reduced
#print axioms yOrder
#print axioms weight
#print axioms unitDet
#print axioms degreeK
#print axioms collapse
#print axioms balanced
#print axioms omitted
#print axioms top

end SwappedChart
