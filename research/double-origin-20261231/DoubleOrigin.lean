import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DoubleOrigin

theorem exactChange (c z u : ℚ) :
    (1+c*z/2)^2-z^2*(u+c^2/4)=1+c*z-z^2*u := by ring

theorem squareCover (z u Z : ℚ) (h : Z^2=1-z^2*u) :
    (z*Z)^2=z^2*(1-z^2*u) := by
  linear_combination z^2*h

theorem tangentConic (w d : ℚ) :
    1-d*(2*w-d*w^2)=(1-d*w)^2 := by ring

theorem tangentDouble (k : ℚ) :
    1-k^2*(3-2*k)=(1-k)^2*(1+2*k) := by ring

theorem bParameter (b : ℚ) :
    1-((b^2-1)/2)^2*(4-b^2)=(b*(b^2-3)/2)^2 := by ring

theorem determinant (b : ℚ) :
    -2*b*(4-b^2)+b*(b^2-1)=6*(b*(b^2-3)/2) := by ring

theorem finitePole (j : ℤ) (hj : 1 ≤ j) :
    2-3*j < 0 ∧ (0 ≤ 1-j ↔ j=1) := by omega

theorem infinityIsPole (a : ℤ) (ha : 1 ≤ a)
    (hr : 2*a-2 ≤ a-1) : a=1 := by omega

theorem infinityFinite (a r b : ℤ) (hr : 1 ≤ r)
    (hb : b ≤ a-1) (he : 2*a-2=a-r+b) :
    r=1 ∧ b=a-1 := by omega

theorem leadingOrder (a : ℤ) (ha : 0 < a) :
    2*a ≠ 3*a ∧ a ≠ 2*a := by omega

theorem twist (w z y : ℚ) (h : z^2*y=2-z^2*w) :
    1-z^2*y = -(1-z^2*w) ∧
    2*y-z^2*y^2=2*w-z^2*w^2 := by
  constructor
  · linear_combination -h
  · linear_combination (w-y)*h

#print axioms exactChange
#print axioms squareCover
#print axioms tangentConic
#print axioms tangentDouble
#print axioms bParameter
#print axioms determinant
#print axioms finitePole
#print axioms infinityIsPole
#print axioms infinityFinite
#print axioms leadingOrder
#print axioms twist

end DoubleOrigin
