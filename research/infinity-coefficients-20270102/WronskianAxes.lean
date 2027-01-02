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

namespace WronskianAxes

variable {K : Type*} [Field K]

theorem coprime {a b : K[X]} {c : K}
    (hc : c ≠ 0) (h : a * derivative b - b * derivative a = C c) :
    IsCoprime a b := by
  refine ⟨C c⁻¹ * derivative b, -(C c⁻¹ * derivative a), ?_⟩
  calc
    _ = C c⁻¹ * (a * derivative b - b * derivative a) := by ring
    _ = 1 := by rw [h, ← map_mul, inv_mul_cancel₀ hc, map_one]

theorem differentiate {a b : K[X]} {c : K}
    (h : a * derivative b - b * derivative a = C c) :
    a * derivative (derivative b) = b * derivative (derivative a) := by
  have t := congrArg (derivative (R := K)) h
  rw [derivative_sub, derivative_mul, derivative_mul, derivative_C] at t
  linear_combination t

section
variable [CharZero K]

theorem kills_second {a : K[X]}
    (h : a ∣ derivative (derivative a)) :
    derivative (derivative a) = 0 := by
  by_contra nz
  have lo := natDegree_le_of_dvd h nz
  rw [natDegree_derivative, natDegree_derivative] at lo
  have ha : a.natDegree = 0 := by omega
  simp [derivative_eq_zero.mpr ha] at nz

theorem affine {a : K[X]} (h : derivative (derivative a) = 0) :
    a.natDegree ≤ 1 := by
  have t := derivative_eq_zero.mp h
  rw [natDegree_derivative] at t
  omega

theorem degree_pair {a b : K[X]} {c : K}
    (hc : c ≠ 0) (h : a * derivative b - b * derivative a = C c) :
    a.natDegree ≤ 1 ∧ b.natDegree ≤ 1 := by
  have hcop := coprime hc h
  have e := differentiate h
  exact ⟨affine (kills_second (hcop.dvd_of_dvd_mul_left ⟨_, e.symm⟩)),
    affine (kills_second (hcop.symm.dvd_of_dvd_mul_left ⟨_, e⟩))⟩

end

theorem not_affine_power {a : K[X]} (ha : a.natDegree ≤ 1)
    {N m : ℕ} (hm : 2 * m = N + 3) {c : K} (hc : c ≠ 0)
    {R : K[X]} (hR : 2 ≤ R.natDegree) {B : K[X]} (hB : B ≠ 0)
    (he : a ^ N = C c * (B * R ^ m)) : False := by
  have hdeg := congrArg natDegree he
  have hn : R ≠ 0 := by
    intro hh
    simp [hh] at hR
  rw [natDegree_pow, natDegree_C_mul hc, natDegree_mul hB (pow_ne_zero m hn),
      natDegree_pow] at hdeg
  have hi := Nat.mul_le_mul_left N ha
  have hj := Nat.mul_le_mul_left m hR
  omega

theorem jac_constant {a b f g : K} (h : a * g - f * b = 0)
    (ha : a ≠ 0) (hf : f = 0) : g = 0 := by
  apply (mul_eq_zero.mp (show a * g = 0 by simpa [hf] using h)).resolve_left ha

theorem wronskian_row (a b c d f g z A B : K)
    (hf : f = 0) (hg : g = 0)
    (h : a*d + 2*A*g - b*c - 2*B*f = z) :
    a*d - b*c = z := by simpa [hf,hg] using h

theorem separation (a b c d h k r : K) :
    (a*h) * (b*k+d*r) - (a*k+c*r)*(b*h) = h*r*(a*d-b*c) := by ring

theorem upper_fall (i t r e w h : ℤ)
    (hh : h ≤ 57) (hr : 0 ≤ r) (he : 0 ≤ e) (hw : 0 ≤ w)
    (ht : 7*t = 3*(19-i)-h+r+e+2*w) :
    -(3*i/7) ≤ t := by omega

theorem quotient_lengths (m b n : ℤ)
    (hn : 4 ≤ n) :
    0 < n-1 ∧ n-1+n*(m-1) ≤ 1+n*m ∧
      1+n*m < n-1+n*m ∧ n-1+n*(b-1) ≤ 1+n*b ∧ 1+n*b < n-1+n*b := by
  constructor
  · omega
  constructor
  · ring_nf
    omega
  constructor
  · omega
  constructor
  · ring_nf
    omega
  · omega

#print axioms coprime
#print axioms differentiate
#print axioms kills_second
#print axioms affine
#print axioms degree_pair
#print axioms not_affine_power
#print axioms jac_constant
#print axioms wronskian_row
#print axioms separation
#print axioms upper_fall
#print axioms quotient_lengths

end WronskianAxes
