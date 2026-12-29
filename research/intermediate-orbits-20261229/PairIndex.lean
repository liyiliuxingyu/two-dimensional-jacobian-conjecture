import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

namespace PairIndex

-- Ordered sums (4,-8,4) normalized by the three row counts.
theorem signed_neighbors (n c0 c1 c2 : ℝ) (hn : 4 ≤ n)
    (var : c2=4) (adj : 2*(n-2)*c1= -8)
    (dis : (n-2)*(n-3)*c0=8) :
    (n-2)*c1= -c2 ∧ (n-2)*(n-3)*c0=2*c2 ∧ 0 < (n-2)*(n-3) := by
  exact ⟨by linarith, by linarith, mul_pos (by linarith) (by linarith)⟩

theorem disjoint_nonneg (r : ℤ) (hr : 1 ≤ r) :
    0 ≤ r*(r-1)+2*(r-1)-4*(r-1) := by
  by_cases h : r=1
  · subst r
    decide
  · have h2 : 2 ≤ r := by omega
    nlinarith

-- Geometric hypotheses: local counts, nonnegative disjoint intersections,
-- and the Hodge inequality with denominators cleared.
theorem upper (n b d e p0 p1 p2 : ℝ) (hn : 4 ≤ n)
    (count : p2=b-2*d-2*e) (adj : p1=4*e)
    (nn : 0 ≤ p0)
    (idx : (n-2)*(n-3)*p2 - (n-3)*p1 + 2*p0 ≤ 0) :
    (n-2)*(b-2*d) ≤ 2*n*e := by
  rw [count, adj] at idx
  by_contra! h
  have pos : 0 < (n-3)*((n-2)*(b-2*d)-2*n*e) :=
    mul_pos (by linarith) (by linarith)
  linarith

theorem gap (n b d e : ℝ) (hn : 4 ≤ n)
    (adjunction : 2*n-2 ≤ b-2*d) (budget : e ≤ n-3)
    (bound : (n-2)*(b-2*d) ≤ 2*n*e) : False := by
  have low := mul_le_mul_of_nonneg_left adjunction (show 0 ≤ n-2 by linarith)
  have high := mul_le_mul_of_nonneg_left budget (show 0 ≤ 2*n by linarith)
  linarith

theorem no_pair (n b d e p0 p1 p2 : ℝ) (hn : 4 ≤ n)
    (count : p2=b-2*d-2*e) (adj : p1=4*e) (nn : 0 ≤ p0)
    (idx : (n-2)*(n-3)*p2 - (n-3)*p1 + 2*p0 ≤ 0)
    (adjunction : 2*n-2 ≤ b-2*d) (budget : e ≤ n-3) :
    False :=
  gap n b d e hn adjunction budget (upper n b d e p0 p1 p2 hn count adj nn idx)

#print axioms signed_neighbors
#print axioms disjoint_nonneg
#print axioms upper
#print axioms gap
#print axioms no_pair

end PairIndex
