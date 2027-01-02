import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace AxisVariation

theorem leading (h d : ℚ) (hd : 0<d) (hh : 4*d<h) :
    3*h/(8*d)-3/8+6*h/(3*h-d)-9*h/(2*h-2*d)+6*h/(h-3*d) =
      9*(d+h)^4/(8*d*(3*h-d)*(h-d)*(h-3*d)) := by
  have h₁ : 0<3*h-d := by linarith
  have h₂ : 0<2*h-2*d := by linarith
  have h₃ : 0<h-3*d := by linarith
  have h₄ : 0<h-d := by linarith
  field_simp
  ring

set_option maxHeartbeats 1200000 in
theorem adjacent (h d n : ℚ) (hd : 0 < d) (hn : 0 < n) (hh : 4*d+n < h) :
    6*h/(4*d+n)-3/2+6*h*(3/(h-3*d-n)+1/(h-3*d))-
    9*h*(2/(2*h-2*d-n)+2/(2*h-2*d))+6*h*(1/(3*h-d-n)+3/(3*h-d))
    -4*d*(9*(d+h)^4/(8*d*(3*h-d)*(h-d)*(h-3*d)))/(h+d) =
    36*h*(d+h)^3/((4*d+n)*(3*h-d-n)*(2*h-2*d-n)*(h-3*d-n)) := by
  have h₁ : 0<3*h-d := by linarith
  have h₂ : 0<2*h-2*d := by linarith
  have h₃ : 0<h-3*d := by linarith
  have h₄ : 0<h-d := by linarith
  have h₅ : 0<3*h-d-n := by linarith
  have h₆ : 0<2*h-2*d-n := by linarith
  have h₇ : 0<h-3*d-n := by linarith
  have h₈ : 0<4*d+n := by linarith
  have h₉ : 0<h+d := by linarith
  have e₁ : -3/2+6*h/(h-3*d)-18*h/(2*h-2*d)+18*h/(3*h-d)
      -4*d*(9*(d+h)^4/(8*d*(3*h-d)*(h-d)*(h-3*d)))/(h+d) = 0 := by
    field_simp
    ring
  have e₂ : 6*h/(4*d+n)+18*h/(h-3*d-n)-18*h/(2*h-2*d-n)+6*h/(3*h-d-n) =
      36*h*(d+h)^3/((4*d+n)*(3*h-d-n)*(2*h-2*d-n)*(h-3*d-n)) := by
    generalize eA : 4*d+n = A at h₈ ⊢
    generalize eB : 3*h-d-n = B at h₅ ⊢
    generalize eC : 2*h-2*d-n = C at h₆ ⊢
    generalize eD : h-3*d-n = D at h₇ ⊢
    field_simp
    rw [← eA, ← eB, ← eC, ← eD]
    ring
  linear_combination (norm := ring1) e₁+e₂

theorem adjacentSign (h d n : ℚ) (hd : 0 < d) (hn : 0 < n) (hh : 4*d+n<h) :
    0 < 36*h*(d+h)^3/((4*d+n)*(3*h-d-n)*(2*h-2*d-n)*(h-3*d-n)) := by
  have h₁ : 0 < h := by linarith
  have h₂ : 0 < 3*h-d-n := by linarith
  have h₃ : 0 < 2*h-2*d-n := by linarith
  have h₄ : 0 < h-3*d-n := by linarith
  positivity

theorem clearOne (l r : ℚ) (h : 5*l = -2) (hr : r=1+l) :
    r=3/5 := by linear_combination hr+h/5

theorem offgrid (M : ℤ) (h : 9 ∣ M+2) : ¬ 9 ∣ M+4 := by omega

theorem precisionGap (E g v a m o : ℤ) (he : E=4*v+a) (hv : 0<v)
    (ha : 0 < a) (hg : 0<g) (hu : 8*a < E)
    (hm : 2*g ≤ m) (ho : o ≤ g) : g*a < (m-o)*v := by
  have h := mul_lt_mul_of_pos_left (show a < v by omega) hg
  have k := mul_le_mul_of_nonneg_right (show g ≤ m-o by omega) hv.le
  exact lt_of_lt_of_le h k

#print axioms leading
#print axioms adjacent
#print axioms adjacentSign
#print axioms clearOne
#print axioms offgrid
#print axioms precisionGap

end AxisVariation
