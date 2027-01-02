import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CriticalAdjunction

theorem canonicalCount (L n f t : ℚ) :
    L*(n*f-1)-2*n*f-f*n*(L*t-2)= -L*(1+n*f*(t-1)) := by
  ring

theorem terminalComparison (n f t u : ℚ) :
    -f*(1+n*(t-1))+(f-1+u)= -(1+n*f*(t-1))+u := by ring

theorem crossWeight (e j : ℚ) (he : 1<e) (hj : 1<j) :
    2*(e-1)*(j-1)-(e-1)^2/e*(j-1)-(j-1)^2/j*(e-1) =
      (e-1)*(j-1)*(1/e+1/j) := by
  have he' : 0<e := by linarith
  have hj' : 0<j := by linarith
  field_simp
  ring

theorem positiveCorrection (e j z : ℚ) (he : 1<e) (hj : 1<j)
    (hz : 0≤z) :
    0≤(e-1)*(j-1)*(1/e+1/j)*z := by
  have he' : 0<e := by linarith
  have hj' : 0<j := by linarith
  exact mul_nonneg
    (mul_nonneg (mul_nonneg (sub_nonneg.mpr he.le) (sub_nonneg.mpr hj.le))
      (add_nonneg (one_div_pos.mpr he').le (one_div_pos.mpr hj').le)) hz

theorem twoAxes (e j a b z h k : ℚ) (he : 1<e) (hj : 1<j)
    (hz : 0≤z) (ha : h≤e*a+(j-1)*z) (hb : k≤j*b+(e-1)*z) :
    (e-1)^2/e*h+(j-1)^2/j*k ≤ (e-1)^2*a+(j-1)^2*b+2*(e-1)*(j-1)*z := by
  have he' : 0<e := by linarith
  have hj' : 0<j := by linarith
  have h₁ := mul_le_mul_of_nonneg_left ha (div_nonneg (sq_nonneg (e-1)) he'.le)
  have h₂ := mul_le_mul_of_nonneg_left hb (div_nonneg (sq_nonneg (j-1)) hj'.le)
  apply le_trans (add_le_add h₁ h₂)
  rw [mul_add, mul_add ((j-1)^2/j), ←mul_assoc, ←mul_assoc ((j-1)^2/j)]
  rw [div_mul_cancel₀ _ he'.ne', div_mul_cancel₀ _ hj'.ne']
  have h₃ := positiveCorrection e j z he hj hz
  have h₄ := congrArg (fun t : ℚ => t*z) (crossWeight e j he hj)
  linarith

theorem oppositeSigns (x y z a b : ℚ)
    (hx : 0<x) (hy : 0<y) (hz : z=0)
    (ha : 0<a) (hb : 0<b) :
    0<b^2*x+a^2*y-2*a*b*z := by
  rw [hz]
  nlinarith [mul_pos (mul_pos hb hb) hx, mul_pos (mul_pos ha ha) hy]

#print axioms canonicalCount
#print axioms terminalComparison
#print axioms crossWeight
#print axioms positiveCorrection
#print axioms twoAxes
#print axioms oppositeSigns

end CriticalAdjunction
