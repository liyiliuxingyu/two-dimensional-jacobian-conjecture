import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace TerminalShifts

theorem base_loop {G : Type*} [Group G] (Z P B : G) (p q a b : ℤ)
    (det : q*a-p*b=1) (inside : Z^q=B^b) (outside : P^p=B^(-a)) :
    Z^(-(p*q)) * P^(-(p*q)) = B := by
  calc
    _ = (Z^q)^(-p) * (P^p)^(-q) := by
      rw [← zpow_mul, ← zpow_mul, show q*(-p)=-(p*q) by ring, show p*(-q)=-(p*q) by ring]
    _ = B^(q*a-p*b) := by
      rw [inside,outside,← zpow_mul,← zpow_mul,← zpow_add]
      congr 1
      ring
    _ = B := by rw [det,zpow_one]

theorem vanish {C : Type*} [AddCommGroup C] (v h : C) (p q a b : ℤ)
    (det : q*a-p*b=1) (inside : q • v=b • h) (outside : p • v=a • h) : h=0 := by
  calc
    h = (q*a-p*b) • h := by rw [det,one_zsmul]
    _ = q • (a • h) - p • (b • h) := by rw [sub_zsmul,mul_smul,mul_smul,sub_eq_add_neg]
    _ = 0 := by rw [← inside,← outside,← mul_smul,← mul_smul,Int.mul_comm q p,sub_self]

theorem full_difference {C : Type*} [AddCommGroup C] (unit : C) (r s h m : ℤ)
    (cop : r*h+s*m=1) (vh : h • unit = 0) (vm : m • unit = 0) :
    unit=0 := by
  calc
    unit = (r*h+s*m) • unit := by rw [cop,one_zsmul]
    _ = 0 := by rw [add_zsmul,mul_smul,mul_smul,vh,vm,smul_zero,smul_zero,add_zero]

theorem same_parameters (p q h m k l n u : ℤ)
    (hn : h*n=p*q*m) (hu : h*u=(p+q)*m-1)
    (kn : k*n=p*q*l) (ku : k*u=(p+q)*l-1)
    (pp : 0<p) (qp : 0<q) : h=k ∧ m=l := by
  have h1 : h*((p+q)*n-p*q*u)=p*q := by
    linear_combination (p+q)*hn - (p*q)*hu
  have k1 : k*((p+q)*n-p*q*u)=p*q := by
    linear_combination (p+q)*kn - (p*q)*ku
  have ne : (p+q)*n-p*q*u≠0 := by
    intro zero
    rw [zero,mul_zero] at h1
    exact (mul_ne_zero (ne_of_gt pp) (ne_of_gt qp)) h1.symm
  have hk := mul_right_cancel₀ ne (h1.trans k1.symm)
  subst k
  exact ⟨rfl, mul_left_cancel₀ (mul_ne_zero (ne_of_gt pp) (ne_of_gt qp)) (hn.symm.trans kn)⟩

#print axioms base_loop
#print axioms vanish
#print axioms full_difference
#print axioms same_parameters

end TerminalShifts
