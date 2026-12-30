import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace LayerRecurrence

theorem sixBound (h m i l : ℤ) (hh : 2 ≤ h)
    (hl : m*h-i+i/3 < l) (p : ℤ) (hp : 2*p=3*(m*h)-h) :
    0 < 3*l-2*(p-i) := by
  omega

variable {K : Type*} [Field K]

theorem leading (n t b x y : K) (h₁ : y+2*b*x=0)
    (h₂ : n+y+b*x=0) (hn : n=t*b) (hb : b≠0) : x=t := by
  apply mul_left_cancel₀ hb
  linear_combination h₁-h₂+hn

theorem lowerOne (b x y s r : K) (hs : x+2*b*y=s) (hr : 2*x+y=r) :
    (4*b-1)*x=2*b*r-s := by
  linear_combination 2*b*hr-hs

theorem lowerTwo (b x y s r : K) (hs : x+2*b*y=s) (hr : 2*x+y=r) :
    (4*b-1)*y=2*s-r := by
  linear_combination 2*hs-hr

theorem nextMoment (b j n t x y z : K)
    (hz : (j-n)*x+(j-n+t)*y+b*(j-n+2*t)*z=0)
    (hb : b≠0) (ht : j-n+2*t≠0) :
    z = -((j-n)*x+(j-n+t)*y)/(b*(j-n+2*t)) := by
  apply (eq_div_iff (mul_ne_zero hb ht)).2
  linear_combination hz

theorem firstFromPair (a b c d x y r s : K) (hr : a*x+b*y=r)
    (hs : c*x+d*y=s) : (a*d-b*c)*x=d*r-b*s := by
  linear_combination d*hr-b*hs

theorem secondFromPair (a b c d x y r s : K) (hr : a*x+b*y=r)
    (hs : c*x+d*y=s) : (a*d-b*c)*y=a*s-c*r := by
  linear_combination a*hs-c*hr

theorem rowPair (r s u v z : K) (hr : r*z+s=0) (hu : u*z+v=0) :
    r*v-u*s=0 := by
  linear_combination r*hu-u*hr

theorem readPair (r s u v : K) : (r+s)*v-s*(u+v)=r*v-u*s := by ring

#print axioms sixBound
#print axioms leading
#print axioms lowerOne
#print axioms lowerTwo
#print axioms nextMoment
#print axioms firstFromPair
#print axioms secondFromPair
#print axioms rowPair
#print axioms readPair

end LayerRecurrence
