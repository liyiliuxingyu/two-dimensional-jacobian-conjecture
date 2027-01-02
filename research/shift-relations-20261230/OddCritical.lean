import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace OddCritical

open Polynomial

theorem twoTerms {K : Type*} [Field K] [CharZero K] (c s t : K) :
    -(c/5) * (2+s^2*t)^5 + 16*c*(2+s^2*t) - (4/3)*s^2*(2+s^2*t)^3 =
    128*c/5 - (32/3)*s^2 + s^4 *
        (-(c/5)*(80*t^2+40*s^2*t^3+10*s^4*t^4+s^6*t^5)
          -(4/3)*(12*t+6*s^2*t^2+s^4*t^3)) := by
  ring

theorem expansion {K : Type*} [Field K] [CharZero K] (c t : K) :
    ∃ P : K[X], -(C (c/5)) * (2+X^2*C t)^5 +
        C (16*c)*(2+X^2*C t) - C (4/3)*X^2*(2+X^2*C t)^3 =
      C (128*c/5) - C (32/3)*X^2 + X^4*P := by
  refine ⟨-(C (c/5))*(80*(C t)^2+40*X^2*(C t)^3+10*X^4*(C t)^4+X^6*(C t)^5)
          -C (4/3)*(12*C t+6*X^2*(C t)^2+X^4*(C t)^3),?_⟩
  have he : C (128*c/5) = 128*C (c/5) := by
    rw [mul_div_assoc, map_mul, map_ofNat]
  have hf : C (16*c) = 80*C (c/5) := by
    calc
      _ = C (80*(c/5)) := by congr 1;ring
      _ = _ := by rw [map_mul,map_ofNat]
  have hg : C (32/3:K) = 8*C (4/3) := by
    calc
      _ = C (8*(4/3:K)) := by congr 1;ring
      _ = _ := by rw [map_mul,map_ofNat]
  rw [he,hf,hg]
  ring

theorem oddPair {K : Type*} [Field K] (z : K) (n : ℕ)
    (h : z^(2*n+1)=1) (g : z^(2*n+3)=1) : z=1 := by
  have h1 : z^2=1 := by
    rw [show 2*n+3=2*n+1+2 by omega,pow_add,h,one_mul] at g
    exact g
  rwa [pow_succ,pow_mul,h1,one_pow,one_mul] at h

theorem stabilizer {K : Type*} [Field K] [CharZero K] (z c : K) (hc : c≠0) (n : ℕ)
    (h : (128*c/5)*z^(4*n+1)=128*c/5)
    (g : (-32/3)*z^(4*n+3)=(-32/3)) : z=1 := by
  apply oddPair z (2*n)
  · rw [show 2*(2*n)+1=4*n+1 by omega]
    have hn : 128*c/5 ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) hc) (by norm_num)
    exact mul_left_cancel₀ hn (by rw [mul_one];exact h)
  · rw [show 2*(2*n)+3=4*n+3 by omega]
    exact mul_left_cancel₀ (by norm_num : (-32/3:K)≠0) (by rw [mul_one];exact g)

theorem scalarExcluded (q r : ℝ) (hq : 1≤q)
    (hr : (4*q+1)*r^2+6*r-3=0) : -3 < r := by
  by_contra! hn
  have hs : 9 ≤ r^2 := by nlinarith
  have ht := mul_nonneg (show 0 ≤ q-1 by linarith) (sq_nonneg r)
  nlinarith [sq_nonneg (r+3)]

theorem scalarLead {K : Type*} [Field K] [CharZero K] (N : ℕ) (r : K)
    (he : (2*N-1)*r^2+6*r-3=0) : (N:K)*r+1 ≠ 0 := by
  intro hh
  have heq : (3:K)*N^2+4*N+1=0 := by
    linear_combination -((N:K)^2)*he + ((2*(N:K)-1)*((N:K)*r-1)+6*N)*hh
  have h : (3:ℕ)*N^2+4*N+1=0 := by exact_mod_cast heq
  omega

theorem chartJac {K : Type*} [CommRing K] (b c x w : K)
    (hw : w=b^3*x+b^2-c*b^4) :
    16*w-16*b^2+16*c*b^4=16*b^3*x := by
  rw [hw]
  ring

theorem cuspCount (j z N k d : ℤ)
    (hN : N = 2*(j+z)) (hk : 2*k=j+2+4*z)
    (hd : 2*d=9*j+12*z+2) :
    (4*N-1)-(8*j+4*z-(k+4*j-2))=d-3 := by omega

#print axioms twoTerms
#print axioms expansion
#print axioms oddPair
#print axioms stabilizer
#print axioms scalarExcluded
#print axioms scalarLead
#print axioms chartJac
#print axioms cuspCount

end OddCritical
