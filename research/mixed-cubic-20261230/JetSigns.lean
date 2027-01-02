import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Algebra.CharZero.Defs

namespace JetSigns

variable {K : Type*} [Field K]

theorem second (h g r₀ r₃ r₆ : K) (e : r₃= -h*g*r₀)
    (f : 2*r₆=h*(h-1)*g^2*r₀) :
    2*h*r₀*r₆=(h-1)*r₃^2 := by
  rw [e]
  linear_combination h*r₀*f

theorem transfer (j x y r : K) (f : j*(3*(-x)+2*(-y))=r) :
    j*(3*x+2*y)+r=0 := by
  linear_combination -f

theorem readDet (a b c d e f g h i : K) :
    a*((e+d)*(i+g)-(f+d)*(h+g))
    -(b+a)*(d*(i+g)-(f+d)*g)+(c+a)*(d*(h+g)-(e+d)*g)
    =a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g) := by ring

theorem dependent (a b c d e f g h i x y : K)
    (ha : a+b*x+c*y=0) (hd : d+e*x+f*y=0) (hg : g+h*x+i*y=0) :
    a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)=0 := by
  linear_combination (e*i-f*h)*ha-(b*i-c*h)*hd+(b*f-c*e)*hg

theorem evenTop (h w s b T R Y J : K)
    (hj : b*(h+s)*Y-(w-s+1)*T=h*b*R)
    (hs : s*b*R=(w-s+1)*T) (hn : b*(h+s)≠0) (he : Y=J) :
    J=R := by
  rw [←he]
  apply mul_left_cancel₀ hn
  linear_combination hj-hs

theorem next (n w b y z d e : K) (hy : -3*(n-3)*y=d)
    (hz : -3*(n-4)*z=e) (hd : b*e=(w-2)*d) :
    3*(b*(n-4)*z-(w-2)*(n-3)*y)=0 := by
  linear_combination (w-2)*hy-b*hz-hd

theorem signChange (s p h : K) (h₁ : p*(h-1)=s)
    (h₂ : p≠0) (h₃ : h≠1) : s≠0 := by
  rw [←h₁]
  exact mul_ne_zero h₂ (sub_ne_zero.mpr h₃)

#print axioms second
#print axioms transfer
#print axioms readDet
#print axioms dependent
#print axioms evenTop
#print axioms next
#print axioms signChange

end JetSigns
