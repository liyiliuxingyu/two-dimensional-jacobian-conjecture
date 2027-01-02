import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ScaleGap

theorem positiveDifference (b n m u s a D x y : ℚ)
    (hm : 0<m) (hu : 0<u) (hs : 0<s) (ha : 0<a) (hD : 0<D)
    (hx : x=(n*m-b)/(s/D)) (hy : y=(n*u-1)/(a/D))
    (h : b*n-b^2/m>s/a*(n-1/u)) : m*y<b*u*x := by
  rw [hx,hy]
  field_simp at h ⊢
  nlinarith

theorem multipleBound (M N D : ℤ) (h : M<N)
    (hc : M ≡ N [ZMOD D]) : D≤N-M := by
  have hd : D ∣ N-M := Int.modEq_iff_dvd.mp hc
  have hp : 0<N-M := by omega
  exact Int.le_of_dvd hp hd

theorem strictOverlap (m b n u : ℚ) (hb : 0<b) (hm : 0<m)
    (hu : 0<u) (h : b*n-b^2/m>b*(n-1/u)) : b*u<m := by
  field_simp at h
  apply lt_of_mul_lt_mul_left _ hb.le
  nlinarith

theorem smallerCongruent (m t s : ℤ) (ht : 0<t) (h : t<m)
    (hm : m<s) (hc : t ≡ m [ZMOD s]) : False := by
  have hx := multipleBound t m s h hc
  omega

theorem properFactor (b d : ℤ) (hd : 0<d) (hb : d<b)
    (h : d ∣ b) : 2*d≤b := by
  obtain ⟨k, hk⟩ := h
  have h₀ : 1<k := by
    by_contra! hh
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_left (show 2≤k by omega) hd.le]

#print axioms positiveDifference
#print axioms multipleBound
#print axioms strictOverlap
#print axioms smallerCongruent
#print axioms properFactor

end ScaleGap
