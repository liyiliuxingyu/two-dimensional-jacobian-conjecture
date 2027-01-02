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

namespace ContactGap

variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem coprimeOne (g : K[X]) (h : g.coeff 0 = 1) : IsCoprime X g := by
  obtain ⟨r,hr⟩ : X ∣ g-1 := X_dvd_iff.mpr (by simp [h])
  exact ⟨-r,1,by linear_combination hr⟩

theorem derivativeOrder (p : K[X]) (m : ℕ) (hp : p.coeff 0 = 0)
    (hd : X^m ∣ derivative p) : X^(m+1) ∣ p := by
  apply X_pow_dvd_iff.mpr
  intro i hi
  cases i with
  | zero => exact hp
  | succ i =>
    have a := X_pow_dvd_iff.mp hd i (by omega)
    rw [coeff_derivative] at a
    have hn : ((i:K)+1) ≠ 0 := by
      rw [← Nat.cast_succ]
      exact Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _)
    exact (mul_eq_zero.mp a).resolve_right hn

theorem transport (p g L : K[X]) (m : ℕ) (hp : p.coeff 0 = 0) (hg : g.coeff 0 = 1)
    (he : X^m ∣ g * derivative p - L * p) : X^(m+1) ∣ p := by
  induction m with
  | zero => simpa using X_dvd_iff.mpr hp
  | succ m ih =>
    have ih' := ih (dvd_trans (pow_dvd_pow X (by omega : m ≤ m+1)) he)
    have ht : X^(m+1) ∣ g * derivative p := by
      convert dvd_add he (dvd_mul_of_dvd_right ih' L) using 1
      ring
    exact derivativeOrder p (m+1) hp ((coprimeOne g hg).pow_left.dvd_of_dvd_mul_left ht)

omit [CharZero K] in
theorem contactIdentity (f g : K[X]) (i j : ℕ) :
    g * derivative (f^(i+1)-g^(j+1)) -
       (C (↑(j+1 : ℕ) : K) * derivative g) * (f^(i+1)-g^(j+1)) =
       -(f^i)*(C (↑(j+1 : ℕ) : K)*f*derivative g-C (↑(i+1 : ℕ) : K)*derivative f*g) := by
  rw [derivative_sub,derivative_pow,derivative_pow,Nat.add_sub_cancel,Nat.add_sub_cancel]
  ring

theorem contact (f g : K[X]) (i j m : ℕ) (hf : f.coeff 0 = 1) (hg : g.coeff 0 = 1)
    (he : X^m ∣ C (↑(j+1 : ℕ) : K)*f*derivative g-C (↑(i+1 : ℕ) : K)*derivative f*g) :
    X^(m+1) ∣ (f^(i+1)-g^(j+1)) := by
  have hc : (f^(i+1)-g^(j+1)).coeff 0 = 0 := by
    rw [coeff_zero_eq_eval_zero] at hf hg ⊢
    simp [hf,hg]
  apply transport _ g (C (↑(j+1 : ℕ) : K) * derivative g) m hc hg
  rw [contactIdentity]
  exact dvd_mul_of_dvd_right he _

theorem orderThirteen (f g : K[X]) (hf : f.coeff 0 = 1) (hg : g.coeff 0 = 1)
    (he : X^12 ∣ 3*f*derivative g-2*derivative f*g) : X^13 ∣ f^2-g^3 := by
  apply contact f g 1 2 12 hf hg
  norm_num
  exact he

theorem sameSquare (f g T : K[X]) (m : ℕ) (hf : f.coeff 0 = 1) (hg : g.coeff 0 = 1)
    (a : X^m ∣ f^2-T) (b : X^m ∣ g^2-T) : X^m ∣ f-g := by
  have ht : X^m ∣ (f + g)*(f - g) := by
    convert dvd_sub a b using 1
    ring
  have hc : IsCoprime X (f+g) := by
    obtain ⟨r,hr⟩ : X ∣ f+g-2 := X_dvd_iff.mpr (by simp [hf,hg]; ring)
    have hq : C ((2:K)⁻¹) * 2 = (1 : K[X]) := by
      have h := congrArg (C : K →+* K[X]) (inv_mul_cancel₀ (show (2 : K) ≠ 0 by norm_num))
      rw [map_mul,map_ofNat,map_one] at h
      exact h
    exact ⟨-C ((2:K)⁻¹)*r,C ((2:K)⁻¹),by linear_combination C ((2:K)⁻¹)*hr + hq⟩
  exact hc.pow_left.dvd_of_dvd_mul_left ht

omit [CharZero K] in
theorem fourGaps (f g : K[X]) (hf : f.natDegree ≤ 8) (h : X^13 ∣ f-g)
    {j : ℕ} (hl : 9 ≤ j) (hu : j ≤ 12) : g.coeff j = 0 := by
  have eq := X_pow_dvd_iff.mp h j (by omega)
  rw [coeff_sub,coeff_eq_zero_of_natDegree_lt (by omega : f.natDegree < j)] at eq
  simpa using eq

omit [CharZero K] in
theorem cancelE (e c t : K) (he : e ≠ 0) (hc : c ≠ 0) (h : c*e^3*t=0) : t=0 :=
  (mul_eq_zero.mp h).resolve_left (mul_ne_zero hc (pow_ne_zero _ he))

theorem nonzeroFirst (a b e : K) (he : e ≠ 0)
    (h : 478872*a^3*b-60236288*e-177957*a^5=0) : a ≠ 0 := by
  intro ha
  subst a
  have hn : (60236288:K) ≠ 0 := by norm_num
  exact mul_ne_zero hn he (by simpa using h)

#print axioms coprimeOne
#print axioms derivativeOrder
#print axioms transport
#print axioms contactIdentity
#print axioms contact
#print axioms orderThirteen
#print axioms sameSquare
#print axioms fourGaps
#print axioms cancelE
#print axioms nonzeroFirst

end ContactGap
