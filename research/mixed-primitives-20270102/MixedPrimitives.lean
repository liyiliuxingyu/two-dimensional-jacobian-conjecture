import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.RingTheory.Polynomial.Basic

open Polynomial

namespace MixedPrimitives

variable {K : Type*} [Field K]

noncomputable def weighted (h U R : K[X]) (b : K) : K[X] :=
  h * derivative U - C b * derivative h * U - h * R * U

theorem productShift (h U R : K[X]) (b : K) :
    weighted h (h * U) R (b+1) = h * weighted h U R b := by
  unfold weighted
  rw [derivative_mul, map_add, map_one]
  ring

theorem adjustedShift (h U V R : K[X]) (a b : K) (e : weighted h U R b = 1) :
    weighted h (V - C a * (h*U)) R (b+1) = weighted h V R (b+1) - C a * h := by
  have s := productShift h U R b
  rw [e, mul_one] at s
  calc
    _ = weighted h V R (b+1) - C a * weighted h (h*U) R (b+1) := by
      unfold weighted
      rw [map_sub, derivative_C_mul]
      ring
    _ = _ := by rw [s]

theorem orderCoefficient {k i n : ℤ} (hk : 0 < k) (hi : 0 < i) (him : i < k) :
    k*n - i ≠ 0 ∧ k*n + i ≠ 0 := by
  rcases lt_trichotomy n 0 with h|h|h
  · have t : n ≤ -1 := by omega
    have g := mul_le_mul_of_nonneg_left t hk.le
    omega
  · subst n
    simp only [mul_zero]
    omega
  · have t : 1 ≤ n := by omega
    have g := mul_le_mul_of_nonneg_left t hk.le
    omega

theorem highRootRatio {k : ℕ} {N H l a q : K}
    (hn : H ≠ 0) (nz : N ≠ 0) (ln : l ≠ 0)
    (v : N*l^k = H*a) (w : N*l^(k+1) = H*q) :
    a ≠ 0 ∧ q = a*l := by
  constructor
  · intro z
    exact mul_ne_zero nz (pow_ne_zero k ln) (by rw [v,z,mul_zero])
  · apply mul_left_cancel₀ hn
    rw [← w, pow_succ, ← mul_assoc, v, mul_assoc]

theorem orderBudget {e f a : ℤ} (he : 0 ≤ e) (hf : f ≤ e+1) (ha : a ≤ 1) :
    max 0 (max (2*f-2) (2*e-2+a)) ≤ 2*e := by omega

theorem lowVanishing {e f a : ℤ} (he : e = 0) (hf : f ≤ e+1) (ha : a ≤ 1) :
    max 0 (max (2*f-2) (2*e-2+a)) = 0 := by omega

theorem uniqueLow {A : K[X]} (s : Finset K) (ne : A ≠ 0) (lin : A.natDegree ≤ 1)
    (z : ∀ c ∈ s, eval c A = 0) : s.card ≤ 1 := by
  by_contra! h
  exact ne (eq_zero_of_natDegree_lt_card_of_eval_eq_zero' A s z (lin.trans_lt h))

theorem cubicLow {r m n : ℕ} (hr : 1 < r) (hm : 0 < m)
    (budget : m*n = 1) (mass : r*m < 3) : r = 2 ∧ m = 1 ∧ n = 1 := by
  have : m ≤ 1 := by nlinarith
  have em : m = 1 := by omega
  rw [em, mul_one] at mass
  rw [em, one_mul] at budget
  omega

theorem cubicCount {R D : ℤ} (h : R = 3*D+1) (hr : 1 ≤ R)
    (cnt : R ≤ 2*D+2) : (R=1 ∧ D=0) ∨ (R=4 ∧ D=1) := by
  omega

theorem cubicSquare {D : ℕ} {Q P : K[X]} (s : Finset K) (l : K → K)
    (hq : Q.natDegree ≤ D+1) (hp : P.natDegree ≤ 2*D+1)
    (big : 2*D+2 < s.card) (qv : ∀ c ∈ s, eval c Q = c * l c)
    (pv : ∀ c ∈ s, eval c P = c * l c^2) :
    Q^2 = X * P := by
  apply sub_eq_zero.mp
  refine eq_zero_of_natDegree_lt_card_of_eval_eq_zero' _ s ?_ ?_
  · intro z hz
    rw [eval_sub, eval_pow, eval_mul, eval_X, qv z hz, pv z hz]
    ring
  · apply lt_of_le_of_lt _ big
    apply (natDegree_sub_le _ _).trans
    apply max_le
    · rw [natDegree_pow]
      omega
    · apply natDegree_mul_le.trans
      rw [natDegree_X]
      omega

theorem mixedSection {D : ℕ} {Q P : K[X]} (s : Finset K) (l : K → K)
    (hq : Q.natDegree ≤ D+1) (hp : P.natDegree ≤ 2*D+1)
    (big : 2*D+2 < s.card) (nz : ∀ c ∈ s, c ≠ 0)
    (qv : ∀ c ∈ s, eval c Q = c * l c)
    (pv : ∀ c ∈ s, eval c P = c * l c^2) :
    ∃ L : K[X], L.natDegree ≤ D ∧ P = X * L^2 ∧ ∀ c ∈ s, eval c L = l c := by
  have sq := cubicSquare s l hq hp big qv pv
  have hdv : (X : K[X]) ∣ Q := by
    apply (irreducible_of_natDegree_eq_one (show (X : K[X]).natDegree = 1 from
      natDegree_X)).prime.dvd_of_dvd_pow (n:=2)
    rw [sq]
    exact dvd_mul_right _ _
  obtain ⟨L, h⟩ := hdv
  have pl : P = X * L^2 := by
    apply mul_left_cancel₀ (X_ne_zero (R:=K))
    rw [← sq, h]
    ring
  have le : L.natDegree ≤ D := by
    by_cases hl : L = 0
    · rw [hl, natDegree_zero]
      omega
    rw [h, natDegree_mul X_ne_zero hl, natDegree_X] at hq
    omega
  refine ⟨L, le, pl, ?_⟩
  intro c hc
  have eq := qv c hc
  rw [h, eval_mul, eval_X] at eq
  exact mul_left_cancel₀ (nz c hc) eq

#print axioms productShift
#print axioms adjustedShift
#print axioms orderCoefficient
#print axioms highRootRatio
#print axioms orderBudget
#print axioms lowVanishing
#print axioms uniqueLow
#print axioms cubicLow
#print axioms cubicCount
#print axioms cubicSquare
#print axioms mixedSection

end MixedPrimitives
