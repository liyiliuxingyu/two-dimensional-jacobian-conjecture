import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace FirstCharacters

variable {K : Type*} [Field K]

theorem descent (v t : K) (ht : t^5=v^4) (hv : v ≠ 0) :
    (v/t)^5 = v := by
  rw [div_pow, ht]
  apply (div_eq_iff (pow_ne_zero _ hv)).mpr
  ring

theorem firstQuotient (x : K) :
    1-x^5 = (1-x)^5 + 5*x*(1-x+x^2)*(1-x) := by
  ring

theorem traceForm (x : K) (h : x ≠ 0) (h1 : x ≠ 1) :
    x*(1-x+x^2)/(1-x)^4 = (x+x⁻¹-1)/(x+x⁻¹-2)^2 := by
  have h2 : x+x⁻¹-2 = (1-x)^2/x := by
    field_simp
    ring
  rw [h2]
  have hx := sub_ne_zero.mpr (Ne.symm h1)
  field_simp
  ring

theorem exactLift (y : K) : (1+5*y)^5 =
    1+25*(y+10*y^2+50*y^3+125*y^4+125*y^5) := by
  ring

theorem response (k z d : ℤ) (hd : d ≤ z) :
    4*(k-d)-20*(z-d)-5 = 4*(k-z-(4*(z-d)+1))-1 ∧
    -20*(z-d)-5 ≤ -5 := by
  omega

theorem firstRows (k z r h : ℤ) (hk : k ≤ z) (hz : 1 ≤ z)
    (hr : r ≤ k) :
    (k-h < r → 4*(k-z-h)-1 < 4*(r-z)-1 ∧ 4*(r-z)-1 < 0) ∧
    (r ≤ k-h → 4*(r-3*z)-3 < 4*(k-z-h)-3) := by
  omega

theorem extraRows (k z r h : ℤ) (hk : k ≤ z+h) (hr : r ≤ k)
    (hh : h < 2*z) :
    4*(r-3*z)-3 < 4*(k-z-h)-3 ∧ 4*(k-z-h)-3 < 0 := by
  omega

theorem sizes (g z e : ℕ) (hg : 3*g ≤ 5*z+2) :
    (7*e ≤ g → 4*e ≤ z) ∧ (2*e ≤ g → e ≤ z) := by
  omega

theorem thirdRows (z d e : ℕ) (hz : z < 2*e)
    (hd : 0 < d) (hdz : d ≤ z) (hed : e ∣ d)
    (hu : 9*e ≤ 5*z+2) (hs : 3*e ∣ 5*z+2) :
    d=e ∧ 5*z+2=9*e ∧ 4*(z-d)+1 < 2*z ∧
      2*e ≤ z+(4*(z-d)+1) ∧ 2*e ≤ 2*z := by
  have hlo := Nat.le_of_dvd hd hed
  have hde : d=e := by
    rcases hed with ⟨b,hb⟩
    have hb2 : b < 2 := by
      by_contra! h
      have hmul := Nat.mul_le_mul_left e h
      omega
    have hcases : b = 0 ∨ b = 1 := by omega
    rcases hcases with hb0|hb1
    · subst b
      simp at hb
      omega
    · subst b
      simp at hb
      omega
  obtain ⟨c,hc⟩ := hs
  have h3 : c = 3 := by
    have hl : 3 ≤ c := by
      by_contra! h
      have hm := Nat.mul_le_mul_left (3*e) (show c ≤ 2 by omega)
      omega
    have hr : c < 4 := by
      by_contra! h
      have hm := Nat.mul_le_mul_left (3*e) h
      omega
    omega
  subst c
  omega

#print axioms descent
#print axioms firstQuotient
#print axioms traceForm
#print axioms exactLift
#print axioms response
#print axioms firstRows
#print axioms extraRows
#print axioms sizes
#print axioms thirdRows

end FirstCharacters
