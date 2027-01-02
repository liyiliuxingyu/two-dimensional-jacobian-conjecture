import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.RingDivision
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith


namespace CriticalRecurrence
open Polynomial

variable {K : Type*} [Field K]

def Area (f g : K[X]) (A B D : K) (a : ℕ) : Prop :=
  derivative f * C A + derivative f * C D * X^a -
    g * C ((a : K)*B) * X^(a-1) = 1

theorem initial (f g : K[X]) (A B D : K) (a : ℕ)
    (ha : 2 ≤ a) (h : Area f g A B D a) :
    f.coeff 1 * A = 1 := by
  unfold Area at h
  have hc := congrArg (fun p : K[X] => p.coeff 0) h
  have h0 : ¬ a ≤ 0 := by omega
  have h1 : ¬ a-1 ≤ 0 := by omega
  simpa only [coeff_sub, coeff_add, coeff_mul_X_pow', h0, h1, ite_false,
    coeff_mul_C, coeff_derivative, Nat.cast_zero, zero_add, mul_one,
    add_zero,sub_zero,coeff_one, ite_true] using hc

theorem recurrence (f g : K[X]) (A B D : K) (a k : ℕ)
    (ha : 2 ≤ a) (h : Area f g A B D a) :
    f.coeff (k+a+1) * ((↑(k+a) : K)+1) * A +
    f.coeff (k+1) * ((k:K)+1) * D -
    g.coeff (k+1) * ((a:K)*B) = 0 := by
  unfold Area at h
  have hc := congrArg (fun p : K[X] => p.coeff (k+a)) h
  rw [coeff_sub, coeff_add, coeff_mul_X_pow, coeff_mul_X_pow',
    ite_eq_left (by omega), show k+a-(a-1)=k+1 by omega,
    coeff_mul_C,coeff_mul_C,coeff_mul_C,coeff_derivative,coeff_derivative,
    coeff_one, ite_eq_right (by omega)] at hc
  exact hc

theorem top (f g : K[X]) (A B D : K) (a : ℕ)
    (ha : 2 ≤ a) (h : Area f g A B D a) :
    ∃ j : ℕ, f.coeff (j*a+1) ≠ 0 ∧
      f.coeff (j*a+1) * ((↑(j*a) : K)+1) * D =
        g.coeff (j*a+1) * ((a:K)*B) := by
  classical
  let P := fun j : ℕ => f.coeff (j*a+1) ≠ 0
  have h0 : P 0 := by
    change f.coeff (0*a+1) ≠ 0
    rw [zero_mul, zero_add]
    exact left_ne_zero_of_mul_eq_one (initial f g A B D a ha h)
  let j := Nat.findGreatest P f.natDegree
  have hj : P j := Nat.findGreatest_spec (Nat.zero_le _) h0
  have hz : f.coeff ((j+1)*a+1)=0 := by
    by_cases hja : j+1 ≤ f.natDegree
    · have hn : ¬ P (j+1) :=
        Nat.findGreatest_is_greatest (Nat.lt_succ_self j) hja
      exact not_not.mp hn
    · have hm := Nat.mul_le_mul_left (j+1) (show 1 ≤ a by omega)
      rw [Nat.mul_one] at hm
      exact coeff_eq_zero_of_natDegree_lt (by omega)
  rw [Nat.add_mul, Nat.one_mul] at hz
  have hrec := recurrence f g A B D a (j*a) ha h
  rw [hz, zero_mul,zero_mul,zero_add] at hrec
  exact ⟨j,hj,sub_eq_zero.mp hrec⟩

theorem rootIdentity (f b c : K) (a j : ℕ) (hb : b ≠ 0)
    (hh : f^a=c*b^(j*a+1)) : (f/b^j)^a=c*b := by
  rw [div_pow,hh,pow_add,pow_one,← pow_mul,← mul_assoc]
  exact (div_eq_iff (pow_ne_zero _ hb)).mpr (by ring)

#print axioms initial
#print axioms recurrence
#print axioms top
#print axioms rootIdentity

end CriticalRecurrence
