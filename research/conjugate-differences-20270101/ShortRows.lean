import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace ShortRows

theorem firstDivisor (e d t : ℤ) (he : 2≤e) (hd : 3≤d)
    (ht : (d-1)*t=e+d) : 0<t-1 ∧ t-1<e+d-1 := by
  constructor
  · by_contra! h
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0≤d-1 by omega) h]
  · by_contra! h
    nlinarith [mul_le_mul_of_nonneg_left h (show 0≤d-1 by omega)]

theorem integerObstruction (e d t m : ℤ) (he : 2≤e) (hd : 3≤d)
    (ht : (d-1)*t=e+d) (hm : (e+d-1)*m=e*(t-1)) : False := by
  obtain ⟨hp,hq⟩ := firstDivisor e d t he hd ht
  have hv : (e+d-1)*((t-1)*(t-1)-t*m) = t-1 := by
    linear_combination (t-1)*ht-t*hm
  rcases le_or_gt ((t-1)*(t-1)-t*m) 0 with h|h
  · nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0≤e+d-1 by omega) h]
  · have h1 : 1≤(t-1)*(t-1)-t*m := by omega
    nlinarith [mul_le_mul_of_nonneg_left h1 (show 0≤e+d-1 by omega)]

theorem widthSign (e t : ℚ) (he : 2≤e) (ht : 1<t) :
    (2*e+3)*(t-1)<2*(t-1)*(2*e+1) := by
  nlinarith [mul_pos (show 0<2*e-1 by linarith) (sub_pos.mpr ht)]

theorem simpleLow (e : ℤ) (he : 2≤e) (t : ℤ) (ht : 2≤t) :
    2*e+3<(e+2)*t := by
  nlinarith

theorem oddHalf (e t : ℤ) : 2*t≠2*e+3 := by omega

theorem nextSimple (e t : ℤ) (he : 3≤e) (ht : 2≤t) :
    2*e+4<(e+3)*t := by
  nlinarith

theorem nextWidth (e t : ℚ) (he : 3≤e) (ht : 1<t) :
    (2*e+4)*(t-1)<2*(t-1)*(2*e+1) := by
  nlinarith [mul_pos (show 0<2*e-2 by linarith) (sub_pos.mpr ht)]

theorem centralSize (e S x : ℚ) (he : 5≤e) (hs : e+2≤S)
    (hx : (4*S-1)*x=2*e) : 0<x ∧ x<1/2 := by
  constructor
  · apply pos_of_mul_pos_right _ (show 0≤4*S-1 by linarith)
    linarith
  · apply lt_of_mul_lt_mul_left _ (show 0≤4*S-1 by linarith)
    linarith

theorem singlePower (e p q x : ℚ) (hq : 2≤q) (hx : 0<x)
    (h : (4*(p+q)-1)*x=2*e) : 2*p*x<e := by
  nlinarith [mul_pos (show 0<4*q-1 by linarith) hx]

theorem simpleWeight (e x l : ℚ) (he : 7≤e)
    (hx : x<1/2) (hl : 4*l=2*e-3*x) : e+4<e*l := by
  nlinarith [mul_pos (show 0<e by linarith) (show 0<l-3 by linarith)]

theorem doubleWeight (e x l : ℚ) (he : 5≤e)
    (hx : x<1/2) (hl : 4*l=2*e-x) : 2<e*l := by
  nlinarith [mul_pos (show 0<e by linarith) (show 0<l-2 by linarith)]

theorem largeCenter (e S x : ℚ) (he : 7≤e) (hs : e+2≤S)
    (h : (S*(e+4)-1)*x=e*(2*e+7)) : x<2 := by
  apply lt_of_mul_lt_mul_left _ (show 0≤S*(e+4)-1 by nlinarith)
  nlinarith [mul_le_mul_of_nonneg_right hs (show 0≤e+4 by linarith)]

theorem twoMoments (e x l : ℚ) (he : 7≤e) (hx : x<2)
    (hl : (e+4)*l=e-x) : 2<e*l := by
  have hu : 0<l := by
    apply pos_of_mul_pos_right _ (show 0≤e+4 by linarith)
    linarith
  nlinarith [mul_le_mul_of_nonneg_right he hu.le]

theorem correctedRoot (a b c : ℚ) :
    2*(a^2-b*a+(b^2-c)/2)=(a-b)^2+(a^2-c) := by ring

theorem halfCenter (e S x : ℚ) (h : (4*S-1)*x=e) :
    2*(e-2*S*x)=e-x := by linarith

#print axioms firstDivisor
#print axioms integerObstruction
#print axioms widthSign
#print axioms simpleLow
#print axioms oddHalf
#print axioms nextSimple
#print axioms nextWidth
#print axioms centralSize
#print axioms singlePower
#print axioms simpleWeight
#print axioms doubleWeight
#print axioms largeCenter
#print axioms twoMoments
#print axioms correctedRoot
#print axioms halfCenter

end ShortRows
