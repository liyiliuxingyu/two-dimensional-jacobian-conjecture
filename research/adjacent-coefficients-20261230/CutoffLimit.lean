import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace CutoffLimit

variable {K : Type*} [CommRing K]

theorem branches (L h b : K) (e : L*h^2=6*h+3) (hb : b*h=3) :
    (b^2+6*b-3*L)*3=0 := by
  linear_combination -b^2 * e + (L*(b*h+3)-6*b)*hb

theorem chart (N l b t F Z Q : K) :
    Q + 2*(2*N-1-(N+l))*t*F-2*b*t*Z+t*F+b*t*Z =
      Q+t*((2*N-1-2*l)*F-b*Z) := by ring

theorem cut (N l b t F Z C S Q : K)
    (u : Q+t*((2*N-1-2*l)*F-b*Z)=0)
    (v : Q+2*(2*N-1-(N+l))*C-2*b*S=0) :
    2*(N-1-l)*(C-t*F)-2*b*(S-t*Z)=t*(F+b*Z) := by
  linear_combination v-u

theorem first (N b t c : K)
    (h : 2*(N-1)*(c-t)-2*b*(c-t)=t*(1+b)) :
    (2*N-1-b)*t=2*(N-1-b)*c := by
  linear_combination -h

theorem quadratic (b a t z : K)
    (h : a^2=(1-2*b)*t+2*b*z) :
    (a^2-t)=2*b*(z-t) := by linear_combination h

theorem quartic (x : K) :
    (128*x^3-96*x^2+48*x-12)+4*(32*x^4-32*x^3+24*x^2-12*x+3)
       =128*x^4 := by ring

theorem parity (m n : ℤ) : 2*n≠1-2*m := by omega

theorem absorb (a b c : ℝ) (ha : 0 ≤ a)
    (hs : c ≤ 1/2) (h : a ≤ c*(a+b)) : a ≤ 2*c*b := by
  nlinarith [mul_le_mul_of_nonneg_right hs ha]

#print axioms branches
#print axioms chart
#print axioms cut
#print axioms first
#print axioms quadratic
#print axioms quartic
#print axioms parity
#print axioms absorb

end CutoffLimit
