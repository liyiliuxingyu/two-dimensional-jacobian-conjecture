import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.GroupTheory.Commutator.Basic
import Mathlib.Tactic.Abel
open Finset
namespace LaurentMoments

open Polynomial

section Vanishing

variable {k : Type*} [Field k]

/-- Differentiation costs at most one copy of the chosen linear factor. -/
theorem derivative_factor (a : k) {P : k[X]} {m : ℕ}
    (h : (X - C a) ^ (m + 1) ∣ P) : (X - C a) ^ m ∣ derivative P := by
  obtain ⟨Q, rfl⟩ := h
  rw [derivative_mul, derivative_pow_succ]
  refine ⟨C ((m : k) + 1) * derivative (X - C a) * Q + (X - C a) * derivative Q, ?_⟩
  ring

theorem cancel_unit_at (a : k) {P Q : k[X]} {m : ℕ}
    (hu : Q.eval a ≠ 0) (h : (X - C a) ^ m ∣ Q * P) :
    (X - C a) ^ m ∣ P := by
  by_cases hp : P = 0
  · rw [hp]
    exact dvd_zero _
  have hq : Q ≠ 0 := by
    intro hq
    exact hu (by simp [hq])
  have nz := mul_ne_zero hq hp
  have hc := (le_rootMultiplicity_iff nz).mpr h
  rw [rootMultiplicity_mul nz, rootMultiplicity_eq_zero (p := Q) (x := a) hu,
      zero_add] at hc
  exact (le_rootMultiplicity_iff hp).mp hc

/-- One step of the backward order estimate in G2742. -/
theorem reverse_derivative (a : k) {P Q S : k[X]} {m : ℕ}
    (hu : Q.eval a ≠ 0) (step : derivative S = Q * P)
    (h : (X - C a) ^ (m + 1) ∣ S) : (X - C a) ^ m ∣ P := by
  apply cancel_unit_at a hu
  rw [← step]
  exact derivative_factor a h

/-- The initial estimate improves, at every index simultaneously. -/
theorem improve_order (a : k) (W Q : ℕ → k[X])
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (initial : ∀ i, (X - C a) ^ (2*i) ∣ W i) (m i : ℕ) :
    (X - C a) ^ (2*i+m) ∣ W i := by
  induction m generalizing i with
  | zero => simpa using initial i
  | succ m ih =>
    apply reverse_derivative a (hu i) (step i)
    have h := ih (i+1)
    rwa [show 2 * (i+1) + m = 2*i + m.succ + 1 by omega] at h

/-- G2742, with W indexed from the first post-forcing coefficient. -/
theorem polynomial_tail_zero (a : k) (W Q : ℕ → k[X])
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (initial : ∀ i, (X - C a) ^ (2*i) ∣ W i) (i : ℕ) : W i = 0 := by
  by_contra hn
  have h := natDegree_le_of_dvd
    (improve_order a W Q hu step initial ((W i).natDegree+1) i) hn
  rw [natDegree_pow, natDegree_X_sub_C] at h
  omega

theorem polynomial_tail_from_factors (a : k) (W Q V : ℕ → k[X]) (B F : k[X])
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (double : (X - C a)^2 ∣ F) (form : ∀ i, W i = B * F^(i+1) * V i)
    (i : ℕ) : W i = 0 := by
  apply polynomial_tail_zero a W Q hu step _ i
  intro j
  rw [form, pow_succ, pow_mul]
  exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right
    (dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd double j) _) _) _

end Vanishing


section ConstantDerivative

variable {k : Type*} [Field k]

theorem factors_constant {P Q : k[X]} {c : k} (hc : c ≠ 0)
    (h : P * Q = C c) : P.natDegree = 0 ∧ Q.natDegree = 0 := by
  have hpq : P * Q ≠ 0 := by rw [h]; exact C_ne_zero.mpr hc
  have hp : P ≠ 0 := left_ne_zero_of_mul hpq
  have hq : Q ≠ 0 := right_ne_zero_of_mul hpq
  have hdeg := congrArg natDegree h
  rw [natDegree_mul hp hq, natDegree_C] at hdeg
  omega

/-- The vanishing tail forces the first multiplier to be constant.
    B need only be nonzero in the polynomial ring. -/
theorem force_constant_multiplier (a : k) (W Q V : ℕ → k[X])
    (B F H T : k[X]) {c : k} (hc : c ≠ 0) (hb : B ≠ 0)
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (double : (X - C a)^2 ∣ F) (form : ∀ i, W i = B * F^(i+1) * V i)
    (h : derivative (W 0) = B * (H * T - C c)) :
    H.natDegree = 0 ∧ T.natDegree = 0 := by
  rw [polynomial_tail_from_factors a W Q V B F hu step double form, map_zero] at h
  have hh := (mul_eq_zero.mp h.symm).resolve_left hb
  exact factors_constant hc (sub_eq_zero.mp hh)

theorem weighted_recurrence (F G D E T H R u : k)
    (h₁ : F * D + u * G * T = R) (h₂ : F * E = u * H * G) :
    F * (E * T + H * D) = H * R := by
  linear_combination H * h₁ + T * h₂

theorem reverse_coeff (a τ j c f : k) (hc : a * (τ - j) * c = -f) (u : k) :
    c * (a * (τ - (j-1) - 1) * u) + f * u = 0 := by
  linear_combination u * hc

theorem forcing_from_primitive (A d F G R T γ : k)
    (hf : F ≠ 0) (h : A * F * T + d * G * R = A * F) (ha : A ≠ 0) :
    A * F * ((-γ/A) * (T*F - R*G)/F^2) +
      (A+d)*G*((-γ/A) * R/F) = -γ := by
  field_simp
  linear_combination -γ * h

theorem no_constant_positive_kernel (v : ℕ → ℕ) (h : ∀ i, v (i+1) < v i) :
    False := by
  have dec (i : ℕ) : v i + i ≤ v 0 := by
    induction i with
    | zero => simp
    | succ i ih => have := h i; omega
  have := dec (v 0 + 1)
  omega

end ConstantDerivative

#print axioms derivative_factor
#print axioms cancel_unit_at
#print axioms reverse_derivative
#print axioms improve_order
#print axioms polynomial_tail_zero
#print axioms polynomial_tail_from_factors
#print axioms factors_constant
#print axioms force_constant_multiplier
#print axioms weighted_recurrence
#print axioms reverse_coeff
#print axioms forcing_from_primitive
#print axioms no_constant_positive_kernel

end LaurentMoments
