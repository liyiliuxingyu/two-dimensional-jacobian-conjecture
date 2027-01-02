import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CubicLift

theorem repeatedTangent (t v : ℚ) :
    v^3-(3*t^2*v-2*t^3)=(v-t)^2*(v+2*t) := by ring

theorem liftedPoint (b t : ℚ) :
    (b^3-3*t*b)^2=(b^2-2*t)^3-(3*t^2*(b^2-2*t)-2*t^3) := by ring

theorem determinant (t b : ℚ) :
    (-2)*(3*b^2-3*t)-(2*b)*(-3*b)=6*t := by ring

theorem projectionCount {r s z p : ℤ}
    (hz : 1 ≤ z) (hp : 1 ≤ p)
    (hs : 1 ≤ s) (hs2 : s ≤ 2)
    (h : (r-z)+(r-p)+(s-1)=2*r-2) :
    z=1 ∨ p=1 := by omega

theorem divisorGap {n d : ℤ} (hn : 0 < n)
    (hd : n < d) (h2 : d < 2*n) : ¬ n ∣ d := by
  rintro ⟨a,rfl⟩
  have h1 : 1 < a := by
    by_contra! h
    nlinarith
  have h3 : 2 ≤ a := by omega
  nlinarith

theorem bothSides {h a : ℤ} (hh : 0 < h)
    (hp : a < 2*h → 2*h ∣ 3*h)
    (hl : 2*h < a → a ∣ a+h) : 2*h=a := by
  by_contra! he
  rcases lt_or_gt_of_ne he with h1 | h2
  · exact divisorGap (n:=a) (d:=a+h) (by omega) (by omega) (by omega) (hl h1)
  · exact divisorGap (n:=2*h) (d:=3*h) (by omega) (by omega) (by omega) (hp h2)

theorem exactShort {a E : ℤ} (ha : 0 < a)
    (he : E=a ∨ E=2*a) (h : 2*a ≤ E) : E=2*a := by omega

#print axioms repeatedTangent
#print axioms liftedPoint
#print axioms determinant
#print axioms projectionCount
#print axioms divisorGap
#print axioms bothSides
#print axioms exactShort

end CubicLift
