import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace FifthDistances

variable {K : Type*} [Field K]

theorem twoResidues (a : K) (ha : a ≠ 0) (hu : a ≠ 1) :
    (a^4*(a-1))^5 / (a^5*(a-1))^4 = a-1 := by
  apply (div_eq_iff (pow_ne_zero _ (mul_ne_zero
    (pow_ne_zero _ ha) (sub_ne_zero.mpr hu)))).mpr
  ring

theorem distinctLabel (a b : K) (ha : a ≠ 0) (hb : b ≠ 0)
    (hu : a ≠ 1) (hv : b ≠ 1)
    (h : (a^4*(a-1))^5 / (a^5*(a-1))^4 =
         (b^4*(b-1))^5 / (b^5*(b-1))^4) : a=b := by
  rw [twoResidues a ha hu, twoResidues b hb hv] at h
  exact sub_left_inj.mp h

theorem changeUnit (a b e : K) (h : 1+b = (1+a)*(1+e)) :
    b-a = (1+a)*e := by
  linear_combination h

theorem onePair {A : Type*} [AddCommGroup A] [IsAddTorsionFree A]
    (σ : AddEquiv A A) (x : A) (hx : x ≠ 0)
    (h : σ (σ (σ (σ (σ x)))) = x) : σ x + x ≠ 0 := by
  intro e
  have he : σ x = -x := add_eq_zero_iff_eq_neg.mp e
  simp only [he, map_neg, neg_neg] at h
  exact hx (neg_eq_self.mp h)

theorem complementaryPair (a b c d e : K) (ht : a+b+c+d+e=0)
    (hp : a+b ≠ 0) : c+d+e ≠ 0 := by
  intro hz
  apply hp
  linear_combination ht - hz

theorem twoColumns (a b x y : K) (hne : a ≠ b)
    (h : x+y=0) (h1 : a*x+b*y=0) : x=0 ∧ y=0 := by
  have h2 : (a-b)*x = 0 := by linear_combination h1 - b*h
  have hx := (mul_eq_zero.mp h2).resolve_left (sub_ne_zero.mpr hne)
  exact ⟨hx, by simpa [hx] using h⟩

theorem threeColumns (a b c x y z : K) (hab : a ≠ b)
    (hac : a ≠ c) (hbc : b ≠ c) (h : x+y+z=0)
    (h1 : a*x+b*y+c*z=0) (h2 : a^2*x+b^2*y+c^2*z=0) :
    x=0 ∧ y=0 ∧ z=0 := by
  have h3 : (a-b)*(a-c)*x=0 := by
    linear_combination h2 - (b+c)*h1 + b*c*h
  have hx := (mul_eq_zero.mp h3).resolve_left
    (mul_ne_zero (sub_ne_zero.mpr hab) (sub_ne_zero.mpr hac))
  exact ⟨hx, twoColumns b c y z hbc (by simpa [hx] using h)
    (by simpa [hx] using h1)⟩

theorem smallCase (s n g j z : ℕ) (he : s=j+z) (hj : 2 ∣ j)
    (hn : s+n = 5*z+2) (hg : g ∣ s) (hg2 : g ∣ n)
    (hp : 0 < n) (hs : s ≠ n) (hz : 1 ≤ z) (hz2 : z ≤ 2) :
    ¬3 ∣ g := by
  intro h3
  have h1 := dvd_trans h3 hg
  have h2 := dvd_trans h3 hg2
  omega

#print axioms twoResidues
#print axioms distinctLabel
#print axioms changeUnit
#print axioms onePair
#print axioms complementaryPair
#print axioms twoColumns
#print axioms threeColumns
#print axioms smallCase

end FifthDistances
