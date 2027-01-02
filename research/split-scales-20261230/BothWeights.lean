import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

namespace BothWeights

theorem equal (C D E : ℝ)
    (weight : ∀ x y : ℝ, C*(7*x+y)^2 ≤ D*x^2+E*y^2) :
    64*C ≤ D+E := by
  have h := weight 1 1
  linarith

theorem determinant (C D E : ℝ)
    (dpos : 0 < D) (epos : 0 < E)
    (weight : ∀ x y : ℝ, C*(7*x+y)^2 ≤ D*x^2+E*y^2) :
    C*(49*E+D) ≤ D*E := by
  have h : C*(49*E+D)*(49*E+D) ≤ D*E*(49*E+D) := by
    linarith [weight (7*E) D]
  exact le_of_mul_le_mul_right h (by linarith)

theorem converse (C D E : ℝ) (dpos : 0 < D) (epos : 0 < E)
    (det : C*(49*E+D) ≤ D*E) (x y : ℝ) :
    C*(7*x+y)^2 ≤ D*x^2+E*y^2 := by
  apply le_of_mul_le_mul_right _ (show 0 < 49*E+D by linarith)
  linarith [mul_le_mul_of_nonneg_right det (sq_nonneg (7*x+y)), sq_nonneg (D*x-7*E*y)]

#print axioms equal
#print axioms determinant
#print axioms converse

end BothWeights
