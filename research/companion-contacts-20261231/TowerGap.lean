import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TowerGap

theorem mixedEstimate {r t n : ℚ} (hp : 0 < t)
    (h : r*(n*t) ≤ t*t) : n*r ≤ t := by
  apply le_of_mul_le_mul_right _ hp
  linarith

theorem onlyOnePair {d dp n : ℤ} (hd : 1 ≤ d)
    (hn : 2 ≤ n) (hh : n*d ≤ dp) (hp : dp-d=1) :
    d=1 ∧ n=2 ∧ dp=2 := by
  have ha : d ≤ 1 := by nlinarith
  have hd1 : d=1 := by omega
  subst d
  omega

theorem strictGrowth {d dp n : ℤ} (hd : 1 ≤ d)
    (hn : 2 ≤ n) (hh : n*d ≤ dp)
    (he : d=1 → n*d < dp) : n ≤ dp-d := by
  rcases (show d=1 ∨ 2 ≤ d by omega) with h1 | h2
  · have := he h1
    subst d
    omega
  · nlinarith

theorem oddBranch {one two three : ℤ}
    (h1 : 0 ≤ one) (h3 : 0 ≤ three)
    (ht : one+2*two+3*three=3) (hr : one+three=1) :
    (one=1 ∧ two=1 ∧ three=0) ∨ (one=0 ∧ two=0 ∧ three=1) := by
  omega

theorem eulerOne {n chi : ℤ} (hn : 1 ≤ n)
    (h : n*chi = 1) : n=1 := by
  have hc : 1 ≤ chi := by
    by_contra! h0
    have h1 : chi ≤ 0 := by omega
    nlinarith
  nlinarith

theorem residualDet {h hp e : ℤ}
    (hd : e*hp-(e-1)*h=1) : e ∣ h-1 := by
  refine ⟨h-hp, ?_⟩
  linarith

#print axioms mixedEstimate
#print axioms onlyOnePair
#print axioms strictGrowth
#print axioms oddBranch
#print axioms eulerOne
#print axioms residualDet

end TowerGap
