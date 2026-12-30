import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace WeightedResidue

theorem quotientSign (m d r u a : ℚ) (hr : 0 < r)
    (ha : 0 ≤ r*(a-m*d)+u*d) : m*d-u*d/r ≤ a := by
  rw [sub_le_comm,le_div_iff₀ hr]
  linarith

theorem weightedCancellation (o m d r ei ej a b c : ℚ)
    (ht : o = ei*a-b) (hu : r*b = d*(-ej-ei*c))
    (ha : 0 ≤ r*(a-m*d)+c*d) (hi : 0 ≤ ei) :
    (m*ei*r + ej)*d ≤ r*o := by
  rw [ht]
  have k := mul_nonneg hi ha
  nlinarith only [k,hu]

theorem holeIndex (d r m ei ej o : ℚ) (hr : 0 < r)
    (hd : 0 ≤ d) (he : m*r ≤ ej) (h : (m*ei*r+ej)*d ≤ r*o) :
    m*(ei+1)*d ≤ o := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith only [mul_le_mul_of_nonneg_right he hd,h]

theorem holeRange (e m w d : ℚ) (hd : 0 < d)
    (hw : m*(e+1)*d ≤ d*(w-e)-e) :
    e+e/d+m*(e+1) ≤ w := by
  have h : e/d ≤ w-e-m*(e+1) := by
    rw [div_le_iff₀ hd]
    linarith
  linarith

theorem starRange (e m w d n : ℚ) (hd : 0 < d)
    (hw : d*(w-e)-e ≤ -2*e-m*(e+1)*(n-d)) :
    w ≤ e-(e+m*(e+1)*(n-d))/d := by
  rw [le_sub_comm,div_le_iff₀ hd]
  linarith

theorem first (e c g w : ℚ) (he : 0 < e) (hc : -1 < c)
    (hg : 0 < g) (hw : w ≤ -g-e*c) : w < e := by nlinarith

theorem second (e c t g w : ℚ) (he : 0 < e) (hc : -1 < c)
    (hg : 0 < g) (hw : w ≤ -g+e*(t-c)-e*t) : w < e := by nlinarith

theorem firstRow (a b e f n k : ℤ) (he : 0 < e) (hf : 0 < f)
    (hn : 0 < n) (hk : 0 < k) (h : e*b=(a-1)*f)
    (hneg : a*n+b*k < 0) : a ≤ 0 ∧ b ≤ 0 := by
  have ha : a ≤ 0 := by
    by_contra h0
    have h1 : 0 ≤ a-1 := by omega
    have hb : 0 ≤ b := by
      by_contra h2
      nlinarith only [mul_neg_of_pos_of_neg he (lt_of_not_ge h2),h,mul_nonneg h1 hf.le]
    have h3 := mul_nonneg hb hk.le
    have h4 := mul_nonneg (show 0 ≤ a by omega) hn.le
    omega
  refine ⟨ha,?_⟩
  by_contra h1
  nlinarith only [h,mul_pos he (lt_of_not_ge h1),
    mul_neg_of_neg_of_pos (show a-1 < 0 by omega) hf]

theorem unweighted (w k m n d : ℚ)
    (h : d*(w-1)-1 ≤ -2-m*(n-d)-k) : 1+m*(n-d)+k ≤ d*(1-w) := by
  linarith

theorem cubic (m k : ℤ) (hm : 1 ≤ m) (hk : 0 ≤ k) :
    ¬ (1+m*(3-2)+k ≤ 2-1) := by omega

theorem commonOrbit (e w c r m : ℚ) (he : 0 < e) (hr : 0 < r)
    (hm : 0 < m) (hc : w ≤ c) (hu : c < e)
    (hw : e+e/r+m*(e+1) ≤ w) : False := by
  have hl : 0 < e/r := div_pos he hr
  nlinarith

#print axioms quotientSign
#print axioms weightedCancellation
#print axioms holeIndex
#print axioms holeRange
#print axioms starRange
#print axioms first
#print axioms second
#print axioms firstRow
#print axioms unweighted
#print axioms cubic
#print axioms commonOrbit

end WeightedResidue
