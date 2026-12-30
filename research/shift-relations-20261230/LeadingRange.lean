import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace LeadingRange

open Finset

def inside (x y : ℝ) : Prop := 0 ≤ y ∧ y/128 ≤ x ∧ x ≤ 4/3*y

theorem nonneg (x y : ℝ) (h : inside x y) : 0 ≤ x := by
  linarith [h.1,h.2.1]

theorem output (L C J Q : ℝ) (hl : 0 ≤ L)
    (hc : 0 ≤ C) (hc1 : C ≤ 63/128*L)
    (hj : 0 ≤ J) (hj1 : J ≤ 1/2*L)
    (hq : 0 ≤ Q) (hq1 : Q ≤ 8/27*L) :
    inside (L-C-J+Q) L := by
  exact ⟨hl,by linarith,by linarith⟩

variable {ι κ : Type*}

theorem linearTerm (s : Finset ι) (w R L : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hi : ∀ i ∈ s, inside (R i) (L i)) (t : ℝ)
    (ht : ∑ i ∈ s, w i * L i ≤ 3/8*t) :
    0 ≤ ∑ i ∈ s, w i * R i ∧ ∑ i ∈ s, w i * R i ≤ 1/2*t := by
  constructor
  · exact sum_nonneg fun i h => mul_nonneg (hw i h) (nonneg _ _ (hi i h))
  have h : ∑ i ∈ s, w i * R i ≤ 4/3 * ∑ i ∈ s, w i * L i := by
    rw [mul_sum]
    exact sum_le_sum fun i h => by
      linarith [mul_le_mul_of_nonneg_left (hi i h).2.2 (hw i h)]
  linarith

theorem quadTerm (s : Finset ι) (w R L T M : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hi : ∀ i ∈ s, inside (R i) (L i))
    (hj : ∀ i ∈ s, inside (T i) (M i)) (t : ℝ)
    (ht : ∑ i ∈ s, w i * L i * M i ≤ 1/6*t) :
    0 ≤ ∑ i ∈ s, w i * R i * T i ∧ ∑ i ∈ s, w i * R i * T i ≤ 8/27*t := by
  constructor
  · exact sum_nonneg fun i h => mul_nonneg (mul_nonneg (hw i h)
      (nonneg _ _ (hi i h))) (nonneg _ _ (hj i h))
  have h : ∑ i ∈ s, w i * R i * T i ≤ 16/9 * ∑ i ∈ s, w i * L i * M i := by
    rw [mul_sum]
    refine sum_le_sum fun i h => ?_
    have h1 := mul_le_mul (hi i h).2.2 (hj i h).2.2 (nonneg _ _ (hj i h))
      (by linarith [(hi i h).1])
    linarith [mul_le_mul_of_nonneg_left h1 (hw i h)]
  linarith

theorem inductionBound (d : ι → ℕ) (R L C : ι → ℝ)
    (s : ι → Finset ι) (t : ι → Finset (ι × ι))
    (w : ι → ι → ℝ) (q : ι → ι × ι → ℝ)
    (hs : ∀ i, ∀ j ∈ s i, d j < d i ∧ 0 ≤ w i j)
    (ht : ∀ i, ∀ p ∈ t i, d p.1 < d i ∧ d p.2 < d i ∧ 0 ≤ q i p)
    (hl : ∀ i, 0 ≤ L i)
    (hc : ∀ i, 0 ≤ C i ∧ C i ≤ 63/128*L i)
    (hw : ∀ i, ∑ j ∈ s i, w i j * L j ≤ 3/8*L i)
    (hq : ∀ i, ∑ p ∈ t i, q i p * L p.1 * L p.2 ≤ 1/6*L i)
    (rec : ∀ i, R i = L i - C i - (∑ j ∈ s i, w i j * R j) +
      ∑ p ∈ t i, q i p * R p.1 * R p.2) : ∀ i, inside (R i) (L i) := by
  suffices ∀ n : ℕ, ∀ i, d i < n → inside (R i) (L i) from
    fun i => this _ i (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero =>
    intro i hi
    omega
  | succ n ih =>
    intro i hi
    have hh := Nat.le_of_lt_succ hi
    obtain ⟨j0,j1⟩ := linearTerm (s i) (w i) R L (fun j hj => (hs i j hj).2)
      (fun j hj => ih _ ((hs i j hj).1.trans_le hh)) _ (hw i)
    obtain ⟨q0,q1⟩ := quadTerm (t i) (q i) (fun p => R p.1) (fun p => L p.1)
      (fun p => R p.2) (fun p => L p.2) (fun p hp => (ht i p hp).2.2)
      (fun p hp => ih _ ((ht i p hp).1.trans_le hh))
      (fun p hp => ih _ ((ht i p hp).2.1.trans_le hh)) _ (hq i)
    rw [rec i]
    exact output _ _ _ _ (hl i) (hc i).1 (hc i).2 j0 j1 q0 q1

#print axioms nonneg
#print axioms output
#print axioms linearTerm
#print axioms quadTerm
#print axioms inductionBound

end LeadingRange
