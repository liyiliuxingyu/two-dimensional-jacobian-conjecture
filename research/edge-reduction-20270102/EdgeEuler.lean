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

namespace EdgeEuler

variable {K : Type*} [Field K]

noncomputable def E (p : K[X]) : K[X] := X * derivative p

theorem eulerCoeff (p : K[X]) (n : ℕ) :
    (E p).coeff n = p.coeff n * (n:K) := by
  cases n with
  | zero => simp [E]
  | succ n => simp [E, coeff_X_mul, coeff_derivative]

theorem eulerDegree (p : K[X]) : (E p).natDegree ≤ p.natDegree := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro n hn
  rw [eulerCoeff, coeff_eq_zero_of_natDegree_lt hn, zero_mul]

theorem top (A U : K[X]) (c : K) :
    (A * E U - C c * (E A * U)).coeff (A.natDegree + U.natDegree) =
    A.leadingCoeff * U.leadingCoeff * ((U.natDegree:K)-c*A.natDegree) := by
  rw [coeff_sub, coeff_C_mul,
    coeff_mul_add_eq_of_natDegree_le (le_refl A.natDegree) (eulerDegree U),
    coeff_mul_add_eq_of_natDegree_le (eulerDegree A) (le_refl U.natDegree),
    eulerCoeff, eulerCoeff, coeff_natDegree, coeff_natDegree]
  ring

theorem noKernel (A U : K[X]) (c : K) (a : A ≠ 0) (u : U ≠ 0)
    (n : (U.natDegree:K) ≠ c*A.natDegree) :
    A * derivative U - C c * derivative A * U ≠ 0 := by
  intro h
  have he : A * E U - C c * (E A * U) = 0 := by
    unfold E
    linear_combination X*h
  have ht := top A U c
  rw [he, coeff_zero] at ht
  exact mul_ne_zero (mul_ne_zero (leadingCoeff_ne_zero.mpr a) (leadingCoeff_ne_zero.mpr u))
    (sub_ne_zero.mpr n) ht.symm

theorem nextDiff (A D : K[X]) (i j : ℕ) :
    A * derivative (D^(i+1)-A^(j+1)) -
    C ((j+1:ℕ):K) * derivative A * (D^(i+1)-A^(j+1)) =
    D^i * (C ((i+1:ℕ):K) * A * derivative D - C ((j+1:ℕ):K) * derivative A * D) := by
  rw [derivative_sub, derivative_pow, derivative_pow, Nat.add_sub_cancel, Nat.add_sub_cancel]
  ring

theorem nextWeight (i j k l m e b : ℤ)
    (h : i=e*k) (g : m=k*l)
    (r : i+j-1=b+e*l*(k-1)) : j=e*(m-k-l)+b+1 := by
  subst i
  subst m
  linear_combination r

theorem etaDegree (u v e b : ℤ) :
    e*(u*v-u-v)+b+1=e*((u-1)*(v-1)-1)+b+1 := by ring

theorem rawEdge (u v n x f g df dg : K) (h : u-v=n) :
    u*f*(g+n*x*dg)-v*(f+n*x*df)*g =
      n*(f*g+x*(u*f*dg-v*df*g)) := by
  linear_combination f*g*h

theorem divisibleRight (a c d n : K) (h : c=n*a*d) (hc : c ≠ 0) :
    a ≠ 0 ∧ d ≠ 0 := by
  constructor
  · intro ha
    simp [ha] at h
    exact hc h
  · intro hd
    simp [hd] at h
    exact hc h

theorem sumOrders (e h b eta t : ℤ)
    (ord : e*(eta-1)+h+b ≤ t) (bound : t ≤ e*(eta-1)+b+1) : h ≤ 1 := by
  omega

theorem firstLayer (s m b a j eta : ℤ)
    (e : a-1+j = b+a*eta) (r : s=m-eta+1) :
    j=a*(m-s)+1+b := by
  rw [r]
  linear_combination e

theorem specialStep (m h : ℤ) (hm : m ≤ 17) (hh : 2 ≤ h)
    (b : 3*5+h+1 ≤ m) : False := by omega

#print axioms eulerCoeff
#print axioms eulerDegree
#print axioms top
#print axioms noKernel
#print axioms nextDiff
#print axioms nextWeight
#print axioms etaDegree
#print axioms rawEdge
#print axioms divisibleRight
#print axioms sumOrders
#print axioms firstLayer
#print axioms specialStep

end EdgeEuler
