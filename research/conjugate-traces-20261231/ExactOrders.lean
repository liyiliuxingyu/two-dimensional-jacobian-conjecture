import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith

namespace ExactOrders

theorem orderRegular {a s : ℤ} (h : s < a) :
    0 ≤ a-s-1 := by omega

theorem orderPole {a s : ℤ} (h : a < s) :
    a-s-1 < -1 ∧ -(a-s-1)-1 = s-a := by omega

theorem ordinaryPoint {a s : ℤ} (ha : 1 ≤ a) (hs : s=1)
    (hn : a-s-1 ≠ -1) : 2 ≤ a := by omega

theorem longPole {h b : ℤ} (hh : 0 < h) (hb : 2*h ≤ b) :
    0 ≤ b-h-1 := by omega

theorem highPoint {s a : ℤ} (ha : 1 ≤ a)
    (h : a-s-1 < -1) : 2 ≤ s ∧ 1 ≤ s-a := by omega

theorem countHigh {N D T C : ℤ}
    (hN : D+T ≤ N) (hA : D+C ≤ N) :
    D+max T C ≤ N := by
  rcases le_total T C with h | h
  · rwa [max_eq_right h]
  · rwa [max_eq_left h]

theorem rankBound {r u P I : ℤ}
    (h0 : r-1 ≤ u) (h1 : 2*u ≤ 2*I) (h2 : I=P) : r ≤ P+1 := by omega

#print axioms orderRegular
#print axioms orderPole
#print axioms ordinaryPoint
#print axioms longPole
#print axioms highPoint
#print axioms countHigh
#print axioms rankBound

end ExactOrders
