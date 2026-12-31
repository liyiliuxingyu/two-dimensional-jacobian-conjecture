import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CornerWeights

theorem highRow (h b d j : ℤ) (hb : 0 < b) (hd : 1 < d) (hh : b < h)
    (hj : j ≤ 1) : 0 < d*h-b*j := by
  have hp : 0<h := lt_trans hb hh
  have h₁ := mul_lt_mul_of_pos_right hd hp
  have h₂ := mul_le_mul_of_nonneg_left hj (le_of_lt hb)
  linarith

theorem recover (h b r j : ℤ) :
    (h*r+j)-(b*r+j)=(h-b)*r ∧ h*(b*r+j)-b*(h*r+j)=(h-b)*j := by
  constructor <;> ring

theorem cornerInj (h b r j s i : ℤ) (hh : b < h)
    (h₁ : h*r+j=h*s+i) (h₂ : b*r+j=b*s+i) : r=s ∧ j=i := by
  have hr : (h-b)*(r-s)=0 := by linear_combination h₁ - h₂
  have hn : h-b ≠ 0 := ne_of_gt (sub_pos.mpr hh)
  have he := sub_eq_zero.mp ((mul_eq_zero.mp hr).resolve_left hn)
  subst s
  exact ⟨rfl, add_left_cancel h₁⟩

theorem cornerDet (h b r j s i : ℤ) :
    (h*r+j)*(b*s+i)-(h*s+i)*(b*r+j)=(h-b)*(r*i-s*j) := by
  ring

theorem differenceBounds (h b r j s i m : ℤ)
    (hh : b < h) (hb : 0 < b) (hj : 0 ≤ j) (hi : i ≤ m)
    (hx : h*s+i ≤ h*r+j) (hy : b*r+j ≤ b*s+i) :
    0 ≤ h*(b*s+i)-b*(h*r+j) ∧ h*(b*s+i)-b*(h*r+j) ≤ (h-b)*m := by
  have h₁ := mul_le_mul_of_nonneg_left hx (le_of_lt hb)
  have h₂ := mul_le_mul_of_nonneg_left hy (le_of_lt (lt_trans hb hh))
  have h₃ := mul_nonneg (le_of_lt (sub_pos.mpr hh)) hj
  have h₄ := mul_le_mul_of_nonneg_left hi (le_of_lt (sub_pos.mpr hh))
  constructor <;> linarith

theorem extremeSlope (h b r j s i : ℤ)
    (hh : b < h) (hx : h*s+i ≤ h*r+j) (hy : b*r+j ≤ b*s+i) :
    s ≤ r ∧ (0 < b → j ≤ i) := by
  have hs : s ≤ r := by
    by_contra! hn
    have := mul_pos (sub_pos.mpr hh) (sub_pos.mpr hn)
    linarith
  refine ⟨hs, ?_⟩
  intro hb
  have := mul_le_mul_of_nonneg_left hs (le_of_lt hb)
  linarith

theorem dropPositive (h k r j : ℤ) (hh : 1 < h) (hj : 0 < j)
    (hr : r+j ≤ k) : h*r+j < h*k := by
  have hp : 0<h := by omega
  have := mul_le_mul_of_nonneg_left hr (le_of_lt hp)
  have h₁ := mul_lt_mul_of_pos_right hh hj
  linarith

theorem topLast (h k r j : ℤ) (hh : 1 < h) (hr : r ≤ k)
    (hd : r+j ≤ k+1) (he : h*r+j=h*k+1) : r=k ∧ j=1 := by
  have hk : r=k := by
    by_contra hn
    have hlt : r<k := by omega
    have := mul_pos (sub_pos.mpr hh) (sub_pos.mpr hlt)
    linarith
  subst r
  exact ⟨rfl, add_left_cancel he⟩

#print axioms highRow
#print axioms recover
#print axioms cornerInj
#print axioms cornerDet
#print axioms differenceBounds
#print axioms extremeSlope
#print axioms dropPositive
#print axioms topLast

end CornerWeights
