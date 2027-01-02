import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace PolarBounds

theorem chainSquare (f g a b h : ℚ) (hf : f ≠ 0) (hb : b ≠ 0)
    (he : g*b = -(f*a)) :
    h*g^2/f = (h*a^2/b)*(f/b) := by
  field_simp
  linear_combination h*(g*b-f*a)*he

theorem squareRemainder (p b u w : ℚ) (hb : b ≠ 0) (hw : b-w ≠ 0) :
    (p+u)^2/(b-w) = p^2/b+(p/b)^2*w+2*(p/b)*u+
      (p/b*w+u)^2/(b-w) := by
  field_simp
  ring

theorem fourLeading (d c : ℚ) :
    d^2*(3/16) + 2*d*c*(-3/4) + 3*c^2 = 3/16*(d-4*c)^2 := by ring

theorem fiveLeading (d c : ℚ) :
    d^2*(12/25) + 2*d*c*(-6/5) + 3*c^2 = 3/25*(2*d-5*c)^2 := by ring

theorem cubicCoefficient (d c : ℚ) :
    d^2*(-24/125)+2*d*c*(12/25)+c^2*(-6/5) = -6/125*(2*d-5*c)^2 := by ring

theorem fourConflict (d z : ℚ) (hd : 1 ≤ d)
    (h1 : (3*z/16 + 3/2)*d^2=1/6)
    (h2 : d^2*(201*z/16+6)-2*d*(57*z/16+3/2)+(z+1/3)=0) : False := by
  have h3 : (3*d-1)^2*(189*d^2+18*d-16) = 0 := by
    linear_combination (1206*d^2 - 684*d + 96)*h1 - 18*d^2*h2
  have h4 : 0 < (3*d-1)^2 := by nlinarith
  have h5 : 0 < 189*d^2+18*d-16 := by nlinarith
  exact (mul_pos h4 h5).ne' h3

theorem fourCases (c d : ℤ) (hc : 1 ≤ c) (hh : 4*c<d)
    (hu : d≤2*c+3) : c=1 ∧ d=5 := by omega

theorem fiveCases (c d : ℤ) (hc : 1 ≤ c) (hh : 5*c<2*d)
    (hu : d≤4+max 0 (3*c-d)) : c=1 ∧ (d=3 ∨ d=4) := by omega

theorem twiceOnly (c d : ℤ) (hd : 4<d) (hr : d=3*c)
    (hp : -4≤2*c-2-d) : c=2 ∧ d=6 := by omega

theorem firstDrop (c d n : ℤ) (hn : 2 ≤ n) (hs : 5*c<2*d) :
    (1+5*n)*c - 4 - 2*n*d < 2*(3*c-d-2) := by
  nlinarith [mul_pos (show 0<n-1 by omega) (show 0<2*d-5*c by omega)]

#print axioms chainSquare
#print axioms squareRemainder
#print axioms fourLeading
#print axioms fiveLeading
#print axioms cubicCoefficient
#print axioms fourConflict
#print axioms fourCases
#print axioms fiveCases
#print axioms twiceOnly
#print axioms firstDrop

end PolarBounds
