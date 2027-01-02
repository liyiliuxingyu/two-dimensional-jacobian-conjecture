import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwoCharts

theorem chartChange (r h v u : ℚ) (he : r*(v-u)=h) :
    r*v=h+r*u ∧ v*(r*v-h)=u*(r*v) := by
  constructor
  · linear_combination he
  · linear_combination v*he

theorem relation (r h v : ℚ) :
    r*(v*(r*v-h))=(r*v)*(r*v-h) := by ring

theorem bracket (r dr h dh v : ℚ) :
    r*(dr*v^2-dh*v)-dr*v*(2*r*v-h) =
    -dr*(v*(r*v-h))-dh*(r*v) := by ring

theorem preservesRelation (r dr h dh W D : ℚ) :
    (-dr*D-dh*W)*r+(dr*D+dh*W)*r=0 ∧
    -(2*W-h)*r+r*(2*W-h)=0 ∧
    (2*W-h)*(dr*D+dh*W)+(2*W-h)*(-dr*D-dh*W)=0 := by
  constructor
  · ring
  constructor <;> ring

theorem oppositeCenters (r h v u : ℚ) (he : r*(v-u)=h) :
    (2*(r*v)-h)^2=h^2+4*r*(v*(r*v-h)) ∧
    2*(r*v)-h=2*r*u+h := by
  constructor
  · ring
  · linear_combination 2*he

theorem evenLarge (k : ℤ) (h : 0 < k) :
    2*(2*k)+1+k=5*k+1 ∧ 2*(5*k+1)=5*(2*k)+2 ∧ 1 < 5*k+1 := by omega

theorem oddLarge (k : ℤ) :
    2*(2*(2*k+1)+1)+(2*k+1)=5*(2*k+1)+2 ∧
    (5*(2*k+1)+2)%2=1 := by omega

theorem swapped (k : ℤ) (h : 0 < k) :
    2 ≤ 2*k ∧ 2*k < 3*k ∧ 2*k ∣ 2*(3*k) := by
  refine ⟨by omega, by omega, 3, ?_⟩
  ring

#print axioms chartChange
#print axioms relation
#print axioms bracket
#print axioms preservesRelation
#print axioms oppositeCenters
#print axioms evenLarge
#print axioms oddLarge
#print axioms swapped

end TwoCharts
