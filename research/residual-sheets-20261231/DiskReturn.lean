import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.ModEq

namespace DiskReturn

theorem impossibleBlock (M x l : ℚ) (hx : 2 ≤ x)
    (hl : 1 < l) (hM : 2*(l-1)<M-1)
    (hp : (M-1)*(x-1)<x*(l-1)) : False := by
  have h₁ := mul_lt_mul_of_pos_right hM (show 0<x-1 by linarith)
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hl.le)]

theorem rotationDifference (B w m u c : ℤ)
    (h₁ : w*m ≡ c*m-1 [ZMOD B]) (h₂ : w*u ≡ c*u-1 [ZMOD B]) :
    m ≡ u [ZMOD B] := by
  have h := (h₁.mul_right u).sub (h₂.mul_right m)
  convert h.symm.add_right u using 1 <;> ring

theorem minimumLift (B m u : ℤ) (hu : 0≤u)
    (h : u ≡ m [ZMOD B]) (h₁ : 0≤m) (h₂ : m<B) : m≤u := by
  have hmod : u%B=m%B := h
  rw [Int.emod_eq_of_lt h₁ h₂] at hmod
  by_contra! hrev
  rw [Int.emod_eq_of_lt hu (lt_trans hrev h₂)] at hmod
  omega

theorem rotationClash (B w m u c : ℤ)
    (h₁ : w*m ≡ c*m-1 [ZMOD B]) (h₂ : w*u ≡ c*u-1 [ZMOD B])
    (hu : 0≤u) (hm : u<m) (hb : m<B) : False := by
  have h := (rotationDifference B w m u c h₁ h₂).symm
  exact (not_le.mpr hm) (minimumLift B m u hu h (by omega) hb)

theorem exponentReturn (P m d b : ℤ) :
    (P*d-b)*m-d=d*(P*m-1)-b*m := by ring

theorem strictAxis (m F B a t g : ℚ) (hF : 0<F)
    (hB : 0<B) (hg : 0<g) (ha : a=g*t)
    (h : F*B*a^2 < (m*F)*(g*B)) : a*t<m := by
  apply lt_of_mul_lt_mul_left _ (show 0≤F*B*g from
    (mul_pos (mul_pos hF hB) hg).le)
  subst a
  nlinarith

#print axioms impossibleBlock
#print axioms rotationDifference
#print axioms minimumLift
#print axioms rotationClash
#print axioms exponentReturn
#print axioms strictAxis

end DiskReturn
