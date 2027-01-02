import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace WeightedContact

theorem belowWeight (m v s t : ℤ) (h : v*m+1=s*t) :
    2*v*m-s+2=s*(2*t-1) := by linear_combination 2*h

theorem weightIdentity (s v i j : ℤ) :
    s*(i*v+j)-v*(s*i+2*j)=j*(s-2*v) := by ring

theorem belowOrder (s v i j t : ℤ) (hs : 2*v<s) (hv : 0<v) (hj : 0≤j)
    (hw : s*(2*t-1)<s*i+2*j) : v*(2*t-1)<i*v+j := by
  by_contra h
  have u := mul_nonneg hj (sub_nonneg.mpr (le_of_lt hs))
  have b := mul_lt_mul_of_pos_left hw hv
  have a := mul_le_mul_of_nonneg_left (le_of_not_gt h) (show 0≤s by omega)
  nlinarith [weightIdentity s v i j]

theorem oddRemainder (v t : ℤ) (hv : 0<v) : ¬ 2*v ∣ v*(2*t-1) := by
  rintro ⟨q,hq⟩
  have a : v*(2*t-1)=v*(2*q) := by rw [hq]; ring
  have := mul_left_cancel₀ (ne_of_gt hv) a
  omega

theorem belowPole (m v s : ℤ) (h : v*m+1=s) : s-1-m*v=0 := by
  linear_combination -h

theorem abovePole (s l : ℤ) (hs : 3≤s) (hl : 0≤l) :
    s*l+1<s ↔ l=0 := by
  constructor
  · intro h
    by_contra hn
    have : 1≤l := by omega
    nlinarith
  · rintro rfl
    omega

theorem balanceLimits (m v : ℤ) (hv : 2≤v) (hm : 2≤m) :
    (m-1)*v+1 < 2*v ↔ m=2 := by
  constructor
  · intro h
    by_contra hn
    have : 3≤m := by omega
    nlinarith
  · rintro rfl
    omega

theorem balancedResidue (v m : ℤ) (hv : 2≤v) : ¬ v ∣ (m-1)*v+1 := by
  rintro ⟨k,hk⟩
  have he : 1=v*(k-m+1) := by linear_combination hk
  by_cases h : k-m+1≤0
  · nlinarith
  · have : 1≤k-m+1 := by omega
    nlinarith

theorem balanceDefect (v : ℤ) : 2*v-1-2*(2*v-(v+1))=1 := by ring

variable {K : Type*} [Field K]

theorem shiftReduction (s l w v : K)
    (h : 2*w-s*(2*l-1)*(v-w)=0) :
    (2+s*(2*l-1))*w=s*(2*l-1)*v := by linear_combination h

theorem leadingCoefficient (m v : K) :
    2*((m-1)*v+1)-2*v*(m-1)=2 := by ring

#print axioms belowWeight
#print axioms weightIdentity
#print axioms belowOrder
#print axioms oddRemainder
#print axioms belowPole
#print axioms abovePole
#print axioms balanceLimits
#print axioms balancedResidue
#print axioms balanceDefect
#print axioms shiftReduction
#print axioms leadingCoefficient

end WeightedContact
