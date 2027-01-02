import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.RingDivision
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace ScalingLaw
open Polynomial

theorem noResonance (n m k j : ℕ) (hm : 0<m) (h : m<n) :
    n*j ≠ n*k+m := by
  intro he
  by_cases hj : j ≤ k
  · have hle := Nat.mul_le_mul_left n hj
    omega
  · have hle := Nat.mul_le_mul_left n (show k+1 ≤ j by omega)
    rw [Nat.mul_add,mul_one] at hle
    omega

variable {K : Type*} [Field K] [CharZero K]

theorem eulerCoeff (f : K[X]) (j : ℕ) :
    (X*derivative f).coeff j = f.coeff j * (j:K) := by
  cases j with
  | zero => simp
  | succ i => rw [coeff_X_mul, coeff_derivative]; push_cast; rfl

theorem homogeneous (n m k : ℕ) (hm : 0<m) (h : m<n)
    (f : K[X]) (hf : C (n:K)*(X*derivative f)=C ((n:K)*k+m)*f) :
    f=0 := by
  ext j
  have hc := congrArg (fun p : K[X] => p.coeff j) hf
  change (C (n:K)*(X*derivative f)).coeff j = (C ((n:K)*k+m)*f).coeff j at hc
  rw [coeff_C_mul,coeff_C_mul,eulerCoeff] at hc
  have hn : (n:K)*j - ((n:K)*k+m) ≠ 0 := by
    apply sub_ne_zero.mpr
    exact_mod_cast noResonance n m k j hm h
  rw [coeff_zero]
  apply (mul_eq_zero.mp (show ((n:K)*j - ((n:K)*k+m))*f.coeff j=0 by
    linear_combination hc)).resolve_left hn

theorem unique (n m k : ℕ) (hm : 0<m) (h : m<n)
    (f g p : K[X])
    (hf : C (n:K)*(X*derivative f) = C ((n:K)*k+m)*f+p)
    (hg : C (n:K)*(X*derivative g) = C ((n:K)*k+m)*g+p) :
    f=g := by
  apply sub_eq_zero.mp
  apply homogeneous n m k hm h
  rw [derivative_sub]
  linear_combination hf-hg

theorem threshold (a b c s : ℕ) (h : b<a) (hs : 2 ≤ s)
    (hc : b+s*(a-b) ≤ c) : a+(a-b) ≤ c := by
  have hle := Nat.mul_le_mul_right (a-b) hs
  omega

theorem upperThreshold (a b c l : ℕ) (hl : 0<l) (hc : c=a+l*b) :
    a+b ≤ c := by
  have hle := Nat.mul_le_mul_right b (show 1≤l by omega)
  omega

#print axioms noResonance
#print axioms eulerCoeff
#print axioms homogeneous
#print axioms unique
#print axioms threshold
#print axioms upperThreshold

end ScalingLaw
