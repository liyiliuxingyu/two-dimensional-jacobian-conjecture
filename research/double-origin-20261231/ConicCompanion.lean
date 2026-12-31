import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConicCompanion

theorem conicCoefficient (d u l c m : ℚ) :
    (d*l^2-2*l+u)*m^2+2*c*(d*l-1)*m+c^2*d =
    d*(l*m+c)^2-2*(l*m+c)*m+u*m^2 := by ring

theorem residue (l w c m : ℚ) :
    (l^2-w^2)*m^2+2*c*l*m+c^2=((l-w)*m+c)*((l+w)*m+c) := by ring

theorem reducedDenominator (l w d : ℚ) :
    d*l^2-2*l+(2*w-d*w^2)=(l-w)*(d*(l+w)-2) := by ring

theorem noCommonFactor (l c r d : ℚ) (hc : c ≠ 0)
    (ha : l*d-1=0) (hb : (2*l*r+c)*d-2*r=0) : False := by
  apply hc
  linear_combination l*hb - (2*l*r+c)*ha

theorem doublePoint (l r : ℚ) (h : l*r^2=1) :
    1-3*l*r^2 = -2 := by
  linear_combination -3*h

theorem independentTangents (r : ℚ) (h : r ≠ 0) :
    (2*r)*(-2)-(-2)*(-2*r) ≠ 0 := by
  intro he
  apply h
  linear_combination (-1/8)*he

theorem projection (w l d : ℚ) (h : d*(w+l)=2) :
    (1-d*w) = -(1-d*l) := by
  linear_combination -h

theorem cost (a s j : ℤ) (ha : a=2*s) (hj : s<j) (hj' : j<a) :
    a<s+j ∧ s+j<2*a ∧ a+2<3*a+2-(s+j) := by omega

theorem equalityCase (a s : ℤ) (ha : a=2*s) (hg : s=1) :
    a=2 ∧ 3*a+2-2*a=4 := by omega

#print axioms conicCoefficient
#print axioms residue
#print axioms reducedDenominator
#print axioms noCommonFactor
#print axioms doublePoint
#print axioms independentTangents
#print axioms projection
#print axioms cost
#print axioms equalityCase

end ConicCompanion
