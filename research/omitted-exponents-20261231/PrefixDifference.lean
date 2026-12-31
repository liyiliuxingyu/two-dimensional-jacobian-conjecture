import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Set.Basic

namespace PrefixDifference

theorem unchanged {X : Type} {upperLarge upperSmall full : Set X}
    (hl : upperLarge = full) (hs : full ⊆ upperSmall)
    (hi : upperSmall ⊆ upperLarge) : upperSmall = upperLarge := by
  apply Set.Subset.antisymm hi
  rw [hl]
  exact hs

theorem jump (pass p j : ℤ) (h : j > p) : pass + j > pass + p := by
  linarith

theorem difference (pass positive early ordinary debt empty : ℤ)
    (h : positive - early - ordinary - empty = debt) :
    pass + positive - early = pass + ordinary + debt + empty := by
  linarith

theorem noLoss {pass early ordinary debt empty total : ℤ}
    (hp : 0 ≤ pass) (ho : 0 ≤ ordinary) (hd : 0 ≤ debt) (he : 0 ≤ empty)
    (h : total - early = pass + ordinary + debt + empty)
    (hz : total = early) :
    pass = 0 ∧ ordinary = 0 ∧ debt = 0 ∧ empty = 0 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem allZero {ι : Type} (s : Finset ι) (x : ι → ℤ)
    (hx : ∀ i ∈ s, 0 ≤ x i) (h : ∑ i ∈ s, x i = 0) :
    ∀ i ∈ s, x i = 0 := by
  exact (Finset.sum_eq_zero_iff_of_nonneg hx).mp h

theorem saturated {s v w : ℤ} (hw : 0 < w) (h : (s - v)*w = 0) :
    s = v := by
  rcases mul_eq_zero.mp h with h | h
  · exact sub_eq_zero.mp h
  · exact (ne_of_gt hw h).elim

theorem rootDifference {high low A B count ell : ℤ}
    (h : high - low = A - count*B) (ha : A = ell*B) :
    high - low = (ell-count)*B := by
  rw [h, ha]
  ring

theorem oneSignEach {positive negative : ℤ}
    (hp : 0 < positive) (h : positive - negative = 0) :
    0 < negative := by
  linarith

#print axioms unchanged
#print axioms jump
#print axioms difference
#print axioms noLoss
#print axioms allZero
#print axioms saturated
#print axioms rootDifference
#print axioms oneSignEach

end PrefixDifference
