import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Polynomial

namespace InverseFourth

variable {K : Type*} [Field K]

theorem inverse_exists (a : K) (ha : a ≠ 0) (f : K[X]) :
    ∃ r : K[X], derivative r + C a * r = f := by
  have hu : C a * C a⁻¹ = (1 : K[X]) := by rw [← map_mul, mul_inv_cancel₀ ha, map_one]
  suffices ∀ n : ℕ, ∀ g : K[X], g.natDegree ≤ n →
      ∃ r : K[X], derivative r + C a * r = g from this f.natDegree f le_rfl
  intro n
  induction n with
  | zero =>
      intro g hn
      refine ⟨C a⁻¹ * g, ?_⟩
      rw [derivative_C_mul,derivative_of_natDegree_zero (Nat.eq_zero_of_le_zero hn),
        ← mul_assoc,hu,mul_zero,zero_add,one_mul]
  | succ n ih =>
      intro g hn
      have hd : (derivative g).natDegree ≤ n :=
        (natDegree_derivative_le g).trans (by omega)
      obtain ⟨r,hr⟩ := ih (derivative g) hd
      refine ⟨C a⁻¹ * (g-r), ?_⟩
      rw [derivative_C_mul,derivative_sub,← hr,← mul_assoc,hu]
      linear_combination r*hu

theorem inverse_unique (a : K) (ha : a ≠ 0) (r s : K[X])
    (h : derivative r + C a * r = derivative s + C a * s) : r=s := by
  by_contra hn
  have hp : r-s ≠ 0 := sub_ne_zero.mpr hn
  have hh : derivative (r-s) = -(C a * (r-s)) := by
    rw [derivative_sub]
    linear_combination h
  have hl := degree_derivative_lt hp
  rw [hh, degree_neg, degree_C_mul ha] at hl
  exact (lt_irrefl _ hl)

theorem orderPower (p : K[X]) (a : K) (n : ℕ) (hp : p≠0) :
    rootMultiplicity a (p^n) = n * rootMultiplicity a p := by
  induction n with
  | zero =>
    rw [pow_zero,zero_mul,rootMultiplicity_eq_zero]
    simp [IsRoot]
  | succ n ih =>
    rw [pow_succ,rootMultiplicity_mul (mul_ne_zero (pow_ne_zero n hp) hp),ih,
      Nat.succ_mul]

theorem orderFactor (a : K) (n : ℕ) (f : K[X]) (hf : f.eval a ≠ 0) :
    rootMultiplicity a ((X-C a)^n * f)=n := by
  classical
  have hn : f≠0 := by
    intro he
    simp [he] at hf
  have ht := X_sub_C_ne_zero a
  rw [rootMultiplicity_mul (mul_ne_zero (pow_ne_zero n ht) hn),
      orderPower _ _ _ ht,rootMultiplicity_X_sub_C,
      rootMultiplicity_eq_zero (show ¬ f.IsRoot a from hf)]
  simp

variable [CharZero K]

theorem orderL (p : K[X]) (hp : p ≠ 0) (a z : K) (hz : p.IsRoot z) :
    rootMultiplicity z (derivative p + C a * p) + 1 = rootMultiplicity z p := by
  obtain ⟨g,hg,hn⟩ := exists_eq_pow_rootMultiplicity_mul_and_not_dvd p hp z
  have hne : g.eval z ≠ 0 := fun h => hn (dvd_iff_isRoot.mpr h)
  obtain ⟨k,hk⟩ := Nat.exists_eq_succ_of_ne_zero
    ((rootMultiplicity_pos hp).mpr hz).ne'
  rw [hk] at hg
  let f : K[X] := C (↑(k+1) : K)*g + (X-C z)*(derivative g + C a*g)
  have hf : f.eval z ≠ 0 := by
    have hcast : (↑(k+1) : K) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _)
    simpa [f,eval_add,eval_mul,eval_sub] using mul_ne_zero hcast hne
  have he : derivative p + C a * p = (X-C z)^k * f := by
    rw [hg,derivative_mul,derivative_pow,derivative_X_sub_C,Nat.succ_eq_add_one,Nat.add_sub_cancel,
        pow_succ]
    unfold f
    ring
  rw [he,orderFactor _ _ _ hf,hk]

theorem orderFourth (p r : K[X]) (a b z : K) (hp : p≠0) (hr : r≠0)
    (hb : b ≠ 0) (h : derivative r + C a*r=C b*p^4) (hz : r.IsRoot z) :
    rootMultiplicity z r = 4*rootMultiplicity z p + 1 := by
  have hu := orderL r hr a z hz
  rw [h,rootMultiplicity_C_mul hb,orderPower _ _ _ hp] at hu
  exact hu.symm

theorem inverseFourth [IsAlgClosed K] (p : K[X]) (hp : p.natDegree≠0)
    (a b : K) (ha : a≠0) (hb : b≠0) :
    ∃ r : K[X], derivative r+C a*r=C b*p^4 ∧
      (∀ s : K[X], derivative s+C a*s=C b*p^4 → s=r) ∧
      ∀ u v : K[X], v≠0 → r*v^2≠u^2 := by
  obtain ⟨r,hr⟩ := inverse_exists a ha (C b*p^4)
  refine ⟨r,hr,fun s hs => inverse_unique a ha s r (hs.trans hr.symm),?_⟩
  have hpn : p≠0 := by rintro rfl; simp at hp
  have hrd : r.natDegree≠0 := by
    intro h
    rw [derivative_of_natDegree_zero h,zero_add] at hr
    have hl := congrArg Polynomial.natDegree hr
    rw [natDegree_C_mul ha,natDegree_C_mul hb,natDegree_pow,h] at hl
    omega
  have hrn : r≠0 := by rintro he; simp [he] at hrd
  have hdeg : r.degree ≠ 0 := by
    rw [degree_eq_natDegree hrn]
    exact_mod_cast hrd
  obtain ⟨z,hz⟩ := IsAlgClosed.exists_root r hdeg
  have ht := orderFourth p r a b z hpn hrn hb hr hz
  intro u v hv he
  have hn := mul_ne_zero hrn (pow_ne_zero 2 hv)
  have hu : u≠0 := by
    intro h
    rw [he,h] at hn
    simp at hn
  have heq := congrArg (rootMultiplicity z) he
  rw [rootMultiplicity_mul hn,orderPower _ _ _ hv,orderPower _ _ _ hu,ht] at heq
  omega

#print axioms inverse_exists
#print axioms inverse_unique
#print axioms orderPower
#print axioms orderFactor
#print axioms orderL
#print axioms orderFourth
#print axioms inverseFourth

end InverseFourth
