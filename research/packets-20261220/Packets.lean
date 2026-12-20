import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Finset
namespace Packets

section Outer

-- The cap on the first slope and the exact cost of later slope changes.
theorem defect_increment (y μ m t a b : ℚ) :
    y + μ*(a-t) + m*(b-a) = y + μ*(b-t) - (μ-m)*(b-a) := by ring

theorem defect_nonneg {ι : Type*} (t : Finset ι) (drop left : ι → ℚ)
    (hd : ∀ i ∈ t, 0 ≤ drop i) (hl : ∀ i ∈ t, 0 ≤ left i) :
    0 ≤ ∑ i ∈ t, drop i * left i :=
  Finset.sum_nonneg fun i hi => mul_nonneg (hd i hi) (hl i hi)

theorem cap_cost {B C μ Z W θ L : ℚ} (hz : 0 < Z) (hl : 0 ≤ L)
    (hm : μ ≤ B-C) (hw : W = θ + μ*Z - L) :
    0 ≤ (B-C-μ)*Z + L ∧ W = θ + (B-C)*Z - ((B-C-μ)*Z + L) := by
  constructor
  · exact add_nonneg (mul_nonneg (by linarith) hz.le) hl
  · linarith

theorem cap_equal {B C μ Z L : ℚ} (hz : 0 < Z) (hl : 0 ≤ L)
    (hm : μ ≤ B-C) (he : (B-C-μ)*Z + L = 0) :
    μ = B-C ∧ L = 0 := by
  have eq : (B-C-μ)*Z = 0 := by
    linarith [mul_nonneg (show 0 ≤ B-C-μ by linarith) hz.le]
  have : B-C-μ = 0 := (mul_eq_zero.mp eq).resolve_right hz.ne'
  constructor <;> linarith

theorem width_pair {S B C A Z θ k W D : ℚ}
    (h : W = θ+(B-C)*Z-D)
    (h₁ : C*(k+S*θ+Z) ≤ W) (h₂ : B*(k+S*θ+Z)-A*k ≤ W) :
    C*k+(S*C-1)*θ+D ≤ (B-2*C)*Z ∧
    (S*B-1)*θ+C*Z+D ≤ (A-B)*k := by
  constructor <;> linarith

theorem combined_loss {S B C Δ Z θ k D : ℚ}
    (hc : 0 ≤ C) (hb : 2*C ≤ B)
    (h₁ : C*k+(S*C-1)*θ+D ≤ (B-2*C)*Z)
    (h₂ : (S*B-1)*θ+C*Z+D ≤ Δ*k) :
    (B-C)*((S*(B-C)-1)*θ+D) ≤ (Δ*(B-2*C)-C^2)*k := by
  have v := mul_le_mul_of_nonneg_left h₁ hc
  have u := mul_le_mul_of_nonneg_left h₂ (show 0 ≤ B-2*C by linarith)
  linarith

theorem endpoint_pair {p q N r k β r₁ d m : ℚ} (hp : 0 < p)
    (hr : 0 < r) (h : k = d*r) (b : β = q*r₁*r) :
    (N*p*m)*(k/r)/p = d*N*m ∧ (N*p*m)*(β/r) = p*q*m*(N*r₁) := by
  rw [h,b]
  constructor <;> field_simp

theorem state_drop (m a g D T : ℚ) :
    m*D-T-g*(a*D-T) = (m-g*a)*D+(g-1)*T := by ring

theorem strict_step {m a g D T : ℚ} (hd : 0 < D) (ht : 0 < T)
    (ha : a < m) (hg : 1 ≤ g) (hm : g*a ≤ m) :
    g*(a*D-T) < m*D-T := by
  rcases hg.eq_or_lt with h | h
  · rw [← h, one_mul]
    linarith [mul_lt_mul_of_pos_right ha hd]
  · linarith [mul_le_mul_of_nonneg_right hm hd.le, mul_lt_mul_of_pos_right h ht]

end Outer

#print axioms defect_increment
#print axioms defect_nonneg
#print axioms cap_cost
#print axioms cap_equal
#print axioms width_pair
#print axioms combined_loss
#print axioms endpoint_pair
#print axioms state_drop
#print axioms strict_step

end Packets
