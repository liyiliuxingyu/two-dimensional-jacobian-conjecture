import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace PairedRays

theorem largeNumerator (e S x : ℚ) (he : 7≤e) (hs : e+2≤S)
    (hx : (S*(e+4)-1)*x=e*(2*e+7)) : 0<x ∧ x<2 := by
  have hp : 0≤S*(e+4)-1 := by nlinarith
  constructor
  · apply pos_of_mul_pos_right _ hp
    nlinarith
  · apply lt_of_mul_lt_mul_left _ hp
    nlinarith [mul_le_mul_of_nonneg_right hs (show 0≤e+4 by linarith)]

theorem strictWeight (e x c : ℚ) (he : 7≤e) (h : 0<x) (hx : x<2)
    (hc : (e+4)*c=e*(4+x)) : 2<c ∧ c<6 := by
  have hp : 0≤e+4 := by linarith
  constructor
  · apply lt_of_mul_lt_mul_left _ hp
    nlinarith
  · apply lt_of_mul_lt_mul_left _ hp
    nlinarith

theorem residueFive (c : ℤ) (h0 : 2<c) (h1 : c<6) (hm : c%3=2) :
    c=5 := by omega

theorem tiedSystem (e S x : ℚ) (he : 7≤e)
    (hx : (S*(e+4)-1)*x=e*(2*e+7))
    (hc : (e+4)*5=e*(4+x)) :
    (e+20)*(S-2*e+41)=825 := by
  apply mul_left_cancel₀ (show e+4≠0 by linarith)
  linear_combination e*hx+(S*(e+4)-1)*hc

theorem strictRows (k e : ℤ) (he : e%3=1)
    (hp : e≤3*k) (hr : e≤2*e-3*k) : False := by omega

theorem leadingRow (i r b : ℤ) (hi : 0≤i)
    (h : i+145*r≤4*b-1) (hs : i+5*b-140*r≤125) (hb : 0≤b) :
    0≤r ∧ 1≤b ∧ (b=1 → r=0 ∧ i≤3) := by omega

theorem negativeRows (i r b : ℤ) (hi : 0≤i)
    (hs : i+5*b-140*r≤165) (hb : 0≤b) (hr : r<0) :
    r = -1 ∧ b≤5 ∧ i≤25-5*b := by omega

theorem poleCost (i b : ℤ) (h : i≤25-5*b) :
    i+(b-1)*5≤20 := by omega

theorem areaBound (a g c f : ℤ) (ha : a≤145) (hg : g≤3)
    (hc : c≤5) (hf : f≤20) : a+g+c+f-1<289 := by omega

theorem areaRemainder (s A B C D f u : ℚ) (ht : s^2+A*s+C=0) :
    s*((u*(s+A)+f*B)*(2*s+A)-f*(B*s+D)) =
      -((2*C*u+D*f)*s+C*(A*u+B*f)) := by
  linear_combination (u*(2*s+A)+B*f)*ht

theorem areaProduct (C D f u : ℚ) (ha : 2*C*u+D*f=0) :
    D*f^2+2*C*f*u=0 := by linear_combination f*ha

theorem centralSlope (e S x : ℚ) (he : 5≤e) (hs : e+2≤S)
    (hx : (4*S-1)*x=e) : 0<x ∧ x<1/4 := by
  have hp : 0≤4*S-1 := by linarith
  constructor
  · apply pos_of_mul_pos_right _ hp
    linarith
  · apply lt_of_mul_lt_mul_left _ hp
    linarith

theorem centerMoment (e l x : ℚ) (he : 5≤e) (hx : x<1/4)
    (hl : 2*l=e-x) : e+4<e*l := by
  nlinarith [mul_pos (show 0<e by linarith) (show 0<l-2 by linarith)]

theorem secondPower (e p : ℤ) :
    p*(-e-2-e+(2*e+4)-2)=0 := by ring

theorem pairedScale (e : ℚ) (h : 2≤e) :
    e+1<e+3 ∧ 2*e+4≤2*(e+3) ∧ e+1<2*e := by
  constructor
  · linarith
  constructor <;> linarith

theorem dividedStep (j e h s : ℚ) (he : 0<e) (hh : 1<h)
    (hj : 0<j) (hu : j≤h-1) (hl : (h-1)*s<h*e) :
    j*s<(j+1)*e := by
  apply lt_of_mul_lt_mul_left _ (show 0≤h-1 by linarith)
  linarith [mul_lt_mul_of_pos_left hl hj, mul_le_mul_of_nonneg_right hu he.le]

theorem boundedProduct (B p L r : ℚ) (hr : r=B-L) :
    p*B-p*r-p*L=0 := by
  linear_combination -p*hr

#print axioms largeNumerator
#print axioms strictWeight
#print axioms residueFive
#print axioms tiedSystem
#print axioms strictRows
#print axioms leadingRow
#print axioms negativeRows
#print axioms poleCost
#print axioms areaBound
#print axioms areaRemainder
#print axioms areaProduct
#print axioms centralSlope
#print axioms centerMoment
#print axioms secondPower
#print axioms pairedScale
#print axioms dividedStep
#print axioms boundedProduct

end PairedRays
