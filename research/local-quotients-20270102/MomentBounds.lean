import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace MomentBounds

theorem shiftedMass (a b m : ℚ) (h : a+m*b=0) : a= -m*b := by linarith

theorem shiftedSquare (m x : ℚ) :
    (-m*x)^2+m*x^2=(m+m^2)*x^2 := by ring

theorem shiftedCube (m x : ℚ) :
    (-m*x)^3+m*x^3=(m-m^3)*x^3 := by ring

theorem sharedRoot (a b z : ℚ) (ha : a≠0)
    (hb : a^3=b^2) (hz : a*z=b) : z^2=a ∧ z^3=b := by
  have he : a^2*(z^2-a)=0 := by
    rw [← hz] at hb
    linear_combination -hb
  have hw : z^2=a := sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left (pow_ne_zero 2 ha))
  exact ⟨hw,by rw [pow_succ,hw,hz]⟩

theorem noIntegralPole (g : ℤ) (h : 2*g≤1) : g≤0 := by omega

theorem scaledDifference (a b u v z : ℚ) (ha : a=z^2) (hb : b=z^3) :
    z^3*(3*u*b-2*a*v)=a*(3*a^2*u-2*b*v) := by rw [ha,hb];ring

theorem poleCount (k R T D P : ℤ) (hk : 0<k)
    (hd : k*D=R-T) (he : R≤6*D+P) :
    (k-6)*R≤k*P-6*T := by linarith [mul_le_mul_of_nonneg_left he hk.le]

theorem allHeavy (k R : ℤ) (hr : 0<R) (hg : (k-6)*R≤0) : k≤6 := by
  by_contra! h
  exact (not_lt.mpr hg) (mul_pos (sub_pos.mpr h) hr)

theorem logarithmicCoefficient (m a x p : ℚ)
    (ha : m*a+x=0) (hx : 2*x+p=0) : 2*m*a=p := by linarith

theorem cubicCoefficient (m b y p : ℚ)
    (hb : m*b+y=0) (hy : 3*y+p=0) : 3*m*b=p := by linarith

theorem firstNegative (j n : ℤ) (hj : 0<j) (hn : 0<n) :
    -j-n≠0 := by omega

theorem primitiveGap (j R b : ℤ) (h : R-1-j≤b) : R-2-b<j := by omega

theorem powerRecurrence (a h hp A Ap q : ℚ) :
    h*(Ap+q*hp*A)-a*hp*(h*A)=h*(Ap-(a-q)*hp*A) := by ring

theorem multivariateCoefficient (i k w t : ℚ) (hk : k≠0)
    (h : k*w=t*(2*k+i)) : w=t*(2+i/k) := by
  apply (mul_left_cancel₀ hk)
  rw [h]
  have he := div_mul_cancel₀ i hk
  linear_combination -t*he

theorem quarticReduction (b c : ℚ)
    (f : 5-48*c-48*b^2+192*c^2=0)
    (g : 5-24*c-4*b^2=0) :
    8*b^4-80*b^2+5=0 := by
  linear_combination (3/2)*f+(12*c-2*b^2-1/2)*g

theorem parityCap (j q : ℤ) (h : j≤4*q+2) : j-4*q<3 := by omega

theorem parityShift (j q : ℤ) :
    (j+7-4*q)%2=(j+1)%2 := by omega

theorem areaDenominator (a : ℤ) (h : 0≤a) :
    4+11*a≤4*(1+3*a) := by omega

theorem jetSeparation (j q a : ℤ) (ha : 0≤a)
    (hq : 0≤q) (hj : 4*q<j) : q*(4+11*a)<j*(1+3*a) := by
  linarith [mul_nonneg hq ha, mul_le_mul_of_nonneg_right
    (show 4*q+1≤j by omega) (show 0≤1+3*a by omega)]

#print axioms shiftedMass
#print axioms shiftedSquare
#print axioms shiftedCube
#print axioms sharedRoot
#print axioms noIntegralPole
#print axioms scaledDifference
#print axioms poleCount
#print axioms allHeavy
#print axioms logarithmicCoefficient
#print axioms cubicCoefficient
#print axioms firstNegative
#print axioms primitiveGap
#print axioms powerRecurrence
#print axioms multivariateCoefficient
#print axioms quarticReduction
#print axioms parityCap
#print axioms parityShift
#print axioms areaDenominator
#print axioms jetSeparation

end MomentBounds
