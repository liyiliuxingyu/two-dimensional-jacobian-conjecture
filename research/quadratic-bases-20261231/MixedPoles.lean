import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.RingDivision
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith


namespace MixedPoles
open Polynomial

variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem vanishLinear (F G : K[X]) :
    (derivative (F.comp (X^2) + X^5 * G)).eval 0 = 0 := by
  rw [derivative_add,derivative_comp,derivative_mul]
  simp [derivative_pow]

theorem oneRoot (a c : K) (ha : a ≠ 0) (hc : c ≠ 0)
    (n : ℕ) (hn : 0 < n) :
    (derivative (C c * (X - C a)^n)).eval 0 ≠ 0 := by
  have hcast : (n:K) ≠ 0 := by exact_mod_cast hn.ne'
  simp [derivative_mul,derivative_pow,ha,hc,hcast]

theorem incompatible (F G : K[X]) (a c : K)
    (ha : a ≠ 0) (hc : c ≠ 0) (n : ℕ) (hn : 0 < n) :
    F.comp (X^2) + X^5*G ≠ C c * (X - C a)^n := by
  intro he
  have hv := vanishLinear F G
  rw [he] at hv
  exact oneRoot a c ha hc n hn hv

theorem budget (d s : ℕ) (h : (s+1)*d+4 ≤ 4*d) : s ≤ 2 := by
  by_contra! hb
  have hr := Nat.mul_le_mul_right d (show 4 ≤ s+1 by omega)
  omega

theorem valuation (d : ℤ) (h : 0 < d) : 0 < -2*d-2+5*d := by
  omega

#print axioms vanishLinear
#print axioms oneRoot
#print axioms incompatible
#print axioms budget
#print axioms valuation

end MixedPoles
