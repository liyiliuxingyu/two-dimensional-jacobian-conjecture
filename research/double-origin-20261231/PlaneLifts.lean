import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PlaneLifts

theorem openEmbedding (D u T : ℚ) (h : T^2=D*(1-D*u)) :
    (1-2*D*u)^2=1-T^2*(4*u) := by
  linear_combination 4*u*h

theorem inverseCharts (u T z : ℚ) (h : z^2=1-T^2*u) :
    2*(1-z)*(1+z)=2*T^2*u := by
  linear_combination -2*h

theorem conjugateLaw (x z u : ℚ) (h : z^2=1-x^2*u) :
    1-2*x^2*u=2*z^2-1 := by
  linear_combination -2*h

theorem chebyshevStep (x t s : ℚ) (h : t^2-(x^2-1)*s^2=1) :
    (x*t+(x^2-1)*s)^2-(x^2-1)*(t+x*s)^2=1 := by
  linear_combination h

theorem evenProduct (x t s : ℚ) (h : t^2-(x^2-1)*s^2=1) :
    (2*t^2-1)^2-(x^2-1)*(2*s*t)^2=1 := by
  linear_combination (4*t^2)*h

theorem polynomialChart (x y l : ℚ) :
    2-(1+x^2*y)^2*(2+l*x^2)=
      -x^2*(l+4*y+2*x^2*l*y+2*x^2*y^2+x^4*l*y^2) := by ring

theorem regularAtCenter (x y : ℚ) :
    4-(-2+x^2*y)^2=x^2*(4*y-x^2*y^2) := by ring

theorem specialCubic (b : ℚ) :
    b*(b^2-3)-2=(b+1)^2*(b-2) ∧
    b*(b^2-3)+2=(b-1)^2*(b+2) := by constructor <;> ring

theorem onlyMissingNode (z d t l : ℚ) (hz : z ≠ 0)
    (hp : z-t=z*d*l) (hm : z+t=z*d*l) :
    t=0 ∧ d*l=1 := by
  have ht : t=0 := by linear_combination (hm-hp)/2
  refine ⟨ht, mul_left_cancel₀ hz ?_⟩
  linear_combination -hp-ht

theorem twoOrders (n m : ℤ) (h : 0<m) (hn : m<n) :
    2*n-m<5*n-4*m ∧ 5*n-4*m<3*(2*n-m) := by omega

#print axioms openEmbedding
#print axioms inverseCharts
#print axioms conjugateLaw
#print axioms chebyshevStep
#print axioms evenProduct
#print axioms polynomialChart
#print axioms regularAtCenter
#print axioms specialCubic
#print axioms onlyMissingNode
#print axioms twoOrders

end PlaneLifts
