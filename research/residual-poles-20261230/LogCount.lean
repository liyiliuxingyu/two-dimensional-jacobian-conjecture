import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace LogCount
open Polynomial

variable {K : Type*} [Field K]
variable {P D H V L M : K[X]}

theorem logMul {A B : K[X]} (ha : A ∣ H*derivative A)
    (hb : B ∣ H*derivative B) : A*B ∣ H*derivative (A*B) := by
  obtain ⟨a,ha⟩ := ha
  obtain ⟨b,hb⟩ := hb
  refine ⟨a+b,?_⟩
  rw [derivative_mul]
  linear_combination B*ha+A*hb

theorem logSupport (n : ℕ) (hp : P ∣ H^n) : P ∣ H*derivative P := by
  induction n generalizing P with
  | zero => exact dvd_trans (by simpa using hp : P∣1) (one_dvd _)
  | succ n ih =>
    rw [pow_succ] at hp
    obtain ⟨a,b,ha,hb,rfl⟩ := exists_dvd_and_dvd_of_dvd_mul hp
    exact logMul (ih ha) (dvd_mul_of_dvd_left hb _)

theorem logDegree (hp : P ≠ 0) (hh : 0 < H.natDegree)
    (hl : H*derivative P=P*L) : L.natDegree < H.natDegree := by
  by_cases hL : L=0
  · simpa [hL] using hh
  have he : derivative P ≠ 0 := by
    intro h
    have hz := mul_ne_zero hp hL
    rw [← hl,h,mul_zero] at hz
    exact hz rfl
  have hd : P.natDegree ≠ 0 := by
    intro h
    obtain ⟨c,hc⟩ := natDegree_eq_zero.mp h
    rw [← hc,derivative_C] at he
    exact he rfl
  have hh' : H≠0 := by
    intro h
    simp [h] at hh
  have := congrArg natDegree hl
  rw [natDegree_mul hh' he,natDegree_mul hp hL] at this
  have := natDegree_derivative_lt hd
  omega

theorem doubleContact (hl : H*derivative P=P*L)
    (hm : H*derivative D=D*M) (hc : V^2∣P-D)
    (hvd : IsCoprime V D) : V ∣ L-M := by
  obtain ⟨A,ha⟩ := hc
  have hh := congrArg derivative ha
  rw [map_sub,derivative_mul,derivative_pow] at hh
  norm_num at hh
  rw [map_ofNat] at hh
  apply hvd.dvd_of_dvd_mul_left
  refine ⟨H*(2*derivative V*A+V*derivative A)-V*A*L,?_⟩
  linear_combination H*hh-hl+hm-L*ha

theorem logEqual (hp : P ≠ 0) (hd : D ≠ 0)
    (hh : 0 < H.natDegree) (hv : H.natDegree ≤ V.natDegree)
    (hl : H*derivative P=P*L) (hm : H*derivative D=D*M)
    (hc : V^2∣P-D) (hvd : IsCoprime V D) : L=M := by
  by_contra he
  have h1 := logDegree hp hh hl
  have h2 := logDegree hd hh hm
  have h3 := natDegree_le_of_dvd (doubleContact hl hm hc hvd) (sub_ne_zero.mpr he)
  have h4 := natDegree_sub_le L M
  omega

theorem atZero {U : K[X]} (hp : eval 0 P ≠ 0)
    (hl : (X*U)*derivative P=P*L) : eval 0 L=0 := by
  have h := congrArg (eval 0) hl
  simp at h
  exact h.resolve_left hp

theorem positivePole (U : K[X]) (d : ℕ) :
    (X*U)*derivative (X^(d+1)*U^(d+2)) =
      X^(d+1)*U^(d+2)*(C (↑(d+1) : K)*U+C (↑(d+2) : K)*X*derivative U) := by
  rw [derivative_mul,derivative_pow,derivative_pow,derivative_X]
  rw [show d+2-1=d+1 by omega]
  simp only [Nat.add_sub_cancel,pow_succ]
  ring

theorem obstruction [CharZero K] (U : K[X]) (d n : ℕ)
    (hp : eval 0 P ≠ 0) (hu : eval 0 U ≠ 0)
    (hs : P ∣ (X*U)^n) (hv : (X*U).natDegree ≤ V.natDegree)
    (hc : V^2∣P-X^(d+1)*U^(d+2)) (hvd : IsCoprime V (X^(d+1)*U^(d+2))) :
    False := by
  have hp' : P≠0 := by intro h; simp [h] at hp
  have hu' : U≠0 := by intro h; simp [h] at hu
  have hd := mul_ne_zero (pow_ne_zero (d+1) (X_ne_zero : (X : K[X])≠0))
      (pow_ne_zero (d+2) hu')
  have hh : 0 < (X*U).natDegree := by
    rw [natDegree_mul X_ne_zero hu',natDegree_X]
    omega
  obtain ⟨L,hl⟩ := logSupport n hs
  have he := logEqual hp' hd hh hv hl (positivePole U d) hc hvd
  have h := atZero hp hl
  rw [he] at h
  simp [hu] at h
  exact Nat.cast_ne_zero.mpr (Nat.succ_ne_zero d) (by simpa using h : (↑(d+1) : K)=0)

#print axioms logMul
#print axioms logSupport
#print axioms logDegree
#print axioms doubleContact
#print axioms logEqual
#print axioms atZero
#print axioms positivePole
#print axioms obstruction

end LogCount
