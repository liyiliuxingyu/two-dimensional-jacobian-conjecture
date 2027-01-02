import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace VectorSeparation

variable {K : Type*} [CommRing K]

theorem cubicCritical (u a : K) :
    (u^3-3*a*u)^2-4*a^3=(u^2-a)^2*(u^2-4*a) := by ring

theorem derivativeRemainder (h d r hp x : K) :
    h*(2*d*r)+2*hp*d^2-2*x*d=2*d*(h*r+hp*d-x) := by ring

theorem ratioNumerator (r m j : ℚ) (hm : 4 ≤ m) (hr : 2 ≤ r)
    (hj : j < 1) : 0 < 3*r*m-1-2*m*j := by
  nlinarith [mul_pos (show 0<m by linarith) (show 0<1-j by linarith)]

theorem leadingFactor (r m j : ℚ) (h : 1-r*m ≠ 0) :
    -1-2*m*(j-r)/(1-r*m)=(3*r*m-1-2*m*j)/(1-r*m) := by
  rw [eq_div_iff h, sub_mul, div_mul_cancel₀ _ h]
  ring

theorem firstVariation (y m v z : K) (h : z= -(1-2*m)*v) :
    2*y*(1-m*y)*v+y^2*z=(2*y-y^2)*v := by
  rw [h]
  ring

theorem firstLoss (u g : K) :
    2*(2+u*g)-(2+u*g)^2=u*(-2*g)+u^2*(-g^2) := by ring

theorem secondVariation (m g V X c : K)
    (h : 4*V= -c*(1-2*m)^2*X) :
    4*g*V-c*(2*m*(1-2*m)*g+(1-2*m)^2)*X =
      -c*(1-2*m)*(g+1-2*m)*X := by
  linear_combination g*h

theorem secondNonzero (m g : ℚ) (hm : 4≤m) (hg : g<0) :
    0<(1-2*m)*(g+1-2*m) := by
  exact mul_pos_of_neg_of_neg (by linarith) (by linarith)

theorem orderGap (e v : ℤ) (hv : 0<v) (he : v<e) :
    -2*e>v-3*e ∧ v-3*e> -3*e ∧ -3*e>v-4*e ∧ v-4*e> -4*e := by omega

theorem zWeightLoss (m l i : ℤ)
    (h : 2*m+2*i+l ≤ 4*m-4-(2*m-3*l)) : i ≤ l-2 := by omega

theorem strictWeightLoss (m l i : ℤ)
    (h : 2*m+2*i+l < 4*m-2-(2*m-3*l)) : i ≤ l-2 := by omega

theorem mixedHead (m l : ℤ) (hm : 4≤m) (hl : 3*l<2*m) :
    0 < -m*(3*l-2*m) :=
  mul_pos_of_neg_of_neg (by omega) (by omega)

theorem largerRatio (m r y v z : ℚ) (hr : 0<r)
    (h : 2*r*(1-m*r)*v+r^2*z=0) :
    2*y*(1-m*y)*v+y^2*z=(2*y-2*y^2/r)*v := by
  have h0 : 2*(1-m*r)*v+r*z=0 := by
    apply (mul_eq_zero.mp (show r*(2*(1-m*r)*v+r*z)=0 by linear_combination h)).resolve_left
    exact ne_of_gt hr
  field_simp
  linear_combination y^2*h0

#print axioms cubicCritical
#print axioms derivativeRemainder
#print axioms ratioNumerator
#print axioms leadingFactor
#print axioms firstVariation
#print axioms firstLoss
#print axioms secondVariation
#print axioms secondNonzero
#print axioms orderGap
#print axioms zWeightLoss
#print axioms strictWeightLoss
#print axioms mixedHead
#print axioms largerRatio

end VectorSeparation
