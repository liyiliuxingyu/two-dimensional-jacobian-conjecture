import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FormalStep

open Polynomial
variable {L : Type*} [Field L]

theorem constantStep {h : L[X]} {val mult : L} (hm : mult ≠ 0)
    (hh : C mult * h = C val) : h = C (val/mult) := by
  apply mul_left_cancel₀ (C_ne_zero.mpr hm)
  rw [hh, ← map_mul, mul_div_cancel₀ _ hm]

theorem affineStep {u y : L[X]} {N : ℕ} (hu : u.natDegree + 1 = N)
    (hne : u ≠ 0) (hy : (u*y).natDegree ≤ N) : y.natDegree ≤ 1 := by
  by_cases h : y=0
  · simp [h]
  rw [natDegree_mul hne h] at hy
  omega

theorem step {h y u A B : L[X]} {val mult : L} {N : ℕ}
    (hm : mult ≠ 0) (hh : C mult * h = C val)
    (hu : u.natDegree + 1 = N) (hne : u ≠ 0)
    (ha : A.natDegree ≤ N) (hb : B.natDegree ≤ N) (hy : u*y = A-B) :
    h.natDegree = 0 ∧ y.natDegree ≤ 1 := by
  constructor
  · rw [constantStep hm hh, natDegree_C]
  · apply affineStep hu hne
    rw [hy]
    exact (natDegree_sub_le _ _).trans (max_le ha hb)

theorem allSteps (h y : ℕ → L[X]) (N : ℕ)
    (init : (h 0).natDegree = 0 ∧ (y 0).natDegree ≤ 1)
    (eqn : ∀ n : ℕ, 0 < n →
      (∀ i : ℕ, i < n → (h i).natDegree = 0 ∧ (y i).natDegree ≤ 1) →
      ∃ (a b : L) (u A B : L[X]), a ≠ 0 ∧ C a * h n = C b ∧
        u.natDegree + 1 = N ∧ u ≠ 0 ∧ A.natDegree ≤ N ∧
        B.natDegree ≤ N ∧ u * y n = A-B) :
    ∀ n, (h n).natDegree = 0 ∧ (y n).natDegree ≤ 1 := by
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases hz : n = 0
    · subst n
      exact init
    obtain ⟨_,_,_,_,_,hm,hh,hu,hne,ha,hb,hy⟩ :=
      eqn n (Nat.pos_of_ne_zero hz) ih
    exact step hm hh hu hne ha hb hy

theorem nonzeroCount {x n c : ℕ} (hx : x = 2*c) (hn : 0 < n)
    (h : n ≤ x) : 1 ≤ c ∧ 2 ≤ x := by
  omega

theorem strictCount {r s a b shift : ℕ} (hr : r = 2*a) (hs : s = 2*b)
    (h : s=r+shift) (hn : 0 < shift) : a < b ∧ 2 ≤ shift := by
  omega

#print axioms constantStep
#print axioms affineStep
#print axioms step
#print axioms allSteps
#print axioms nonzeroCount
#print axioms strictCount

end FormalStep
