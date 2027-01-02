import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace FirstVariation

open Polynomial

variable {F : Type*} [Field F]

theorem difference (A B D : F[X]) (q r : F) :
    D * (A - C q * B) - D * (A - C r * B) = C (r-q) * (D*B) := by
  rw [map_sub]
  ring

theorem changeDegree {A B D : F[X]} {q r : F} (hq : q ≠ r)
    (hb : B ≠ 0) (hd : D ≠ 0) :
    (D * (A - C q * B) - D * (A - C r * B)).natDegree =
      D.natDegree + B.natDegree := by
  rw [difference, natDegree_mul (C_ne_zero.mpr (sub_ne_zero.mpr (Ne.symm hq)))
    (mul_ne_zero hd hb), natDegree_C, zero_add, natDegree_mul hd hb]

theorem unchangedAbove {A B D : F[X]} {q r : F} {i : ℕ}
    (hq : q ≠ r) (hb : B ≠ 0) (hd : D ≠ 0)
    (hi : D.natDegree + B.natDegree < i) :
    (D * (A - C q * B)).coeff i = (D * (A - C r * B)).coeff i := by
  rw [← sub_eq_zero, ← coeff_sub]
  exact coeff_eq_zero_of_natDegree_lt (by
    rw [changeDegree hq hb hd]
    exact hi)

theorem changedAt {A B D : F[X]} {q r : F}
    (hq : q ≠ r) (hb : B ≠ 0) (hd : D ≠ 0) :
    (D * (A - C q * B)).coeff (D.natDegree + B.natDegree) ≠
    (D * (A - C r * B)).coeff (D.natDegree + B.natDegree) := by
  rw [← sub_ne_zero, ← coeff_sub, ← changeDegree (A:=A) hq hb hd]
  apply leadingCoeff_ne_zero.mpr
  rw [difference]
  exact mul_ne_zero (C_ne_zero.mpr (sub_ne_zero.mpr (Ne.symm hq))) (mul_ne_zero hd hb)

theorem boundary {rho m k e : ℕ} (hr : rho ≤ m) (hm : m ≤ k)
    (he : rho ≤ e) (hx : min k e ≤ rho) : rho = min k e :=
  le_antisymm (le_min (hr.trans hm) he) hx

theorem zerosCount {k e lows highs : ℕ}
    (h : e ≤ k) (hc : k ≤ lows)
    (ht : lows + highs = e+1) (hp : 1 ≤ highs) :
    k=e ∧ lows=e ∧ highs=1 := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms difference
#print axioms changeDegree
#print axioms unchangedAbove
#print axioms changedAt
#print axioms boundary
#print axioms zerosCount

end FirstVariation
