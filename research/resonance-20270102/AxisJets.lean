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

namespace AxisJets

variable {K : Type*} [Field K]

theorem shiftedEuler (A : K[X]) (m i : ℕ) :
    (X*derivative A+C (m:K)*A).coeff i=A.coeff i*((i:K)+m) := by
  cases i with
  | zero => simp [mul_comm]
  | succ j =>
    rw [coeff_add,coeff_X_mul,coeff_derivative,coeff_C_mul]
    push_cast
    ring

theorem shiftedExists [CharZero K] (A : K[X]) (m : ℕ)
    (a : A ≠ 0) (h : 0<m) : X*derivative A+C (m:K)*A ≠ 0 := by
  intro e
  have z := shiftedEuler A m A.natDegree
  rw [e,coeff_zero,coeff_natDegree,←Nat.cast_add] at z
  have t : ((A.natDegree+m:ℕ):K) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  exact mul_ne_zero (leadingCoeff_ne_zero.mpr a) t z.symm

theorem poleProduct [CharZero K] (A B : K[X]) (m : ℕ)
    (h : 0<m) (a : A ≠ 0) (b : derivative B ≠ 0) :
    -C (m:K)*A*derivative B ≠ 0 :=
  mul_ne_zero (mul_ne_zero (neg_ne_zero.mpr (C_ne_zero.mpr
    (Nat.cast_ne_zero.mpr (by omega)))) a) b

theorem constantPole [CharZero K] (A : K[X]) (m : ℕ) (c : K)
    (h : 0<m) (a : A ≠ 0) (b : c ≠ 0) :
    C c*X*derivative A+C (m:K)*C c*A ≠ 0 := by
  rw [show C c*X*derivative A+C (m:K)*C c*A =
      C c*(X*derivative A+C (m:K)*A) by ring]
  exact mul_ne_zero (C_ne_zero.mpr b) (shiftedExists A m a h)

theorem termGap (N r u h j : ℤ) (a : N*r<u) (b : 0<N)
    (c : 1<h) (e : u*(h-1)≤N*j) : r*h-j<r := by
  have h₁ := mul_lt_mul_of_pos_right a (show 0<h-1 by omega)
  have h₂ := lt_of_lt_of_le h₁ e
  have h₃ : N*(r*(h-1))<N*j := by simpa [mul_assoc] using h₂
  have h₄ := lt_of_mul_lt_mul_left h₃ (le_of_lt b)
  linarith

theorem constantRow (a d b c i u v : K) (h : v-i ≠ 0) (ha : a ≠ 0)
    (g : (u-i)*d*c-(v-i)*a*b=0) :
    b=(u-i)*d*c/((v-i)*a) := by
  apply (eq_div_iff (mul_ne_zero h ha)).mpr
  linear_combination -g

theorem firstCritical (u v : K) (A D U V : K[X]) :
    C u*A*derivative V-C (v-(u+v))*derivative A*V+
          C (u-(u+v))*U*derivative D-C v*derivative U*D =
      derivative (C u*A*V-C v*D*U) := by
  simp only [map_sub,map_add,derivative_mul,derivative_C]
  ring

theorem onlyConstantKernel (n : ℤ) (hn : 4≤n)
    (k : ℤ) (hk : 0≤k ∧ k≤1) (he : (k+1)%n=0) : False := by
  have h := Int.emod_eq_of_lt (a:=k+1) (b:=n) (by omega) (by omega)
  omega

theorem beforeAfter (n N i S q d : ℤ) (h : n>0) (hd : 0≤d ∧ d<n)
    (hs : 3*S=2+n*N) (hi : 3*i=n*q+d) :
    (i<S ↔ q<N) := by
  constructor
  · intro lt
    by_contra! ge
    have := mul_le_mul_of_nonneg_left ge (le_of_lt h)
    omega
  · intro lt
    have hx := mul_le_mul_of_nonneg_left (show q+1 ≤ N by omega) (le_of_lt h)
    rw [mul_add,mul_one] at hx
    omega

theorem tailNonzero (L : ℤ) (h : L ≠ 0) : 3*L-2 ≠ 0 ∧ L ≠ 0 := by omega

#print axioms shiftedEuler
#print axioms shiftedExists
#print axioms poleProduct
#print axioms constantPole
#print axioms termGap
#print axioms constantRow
#print axioms firstCritical
#print axioms onlyConstantKernel
#print axioms beforeAfter
#print axioms tailNonzero

end AxisJets
