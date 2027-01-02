import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace QuadraticFlow

variable {K : Type*} [Field K]

theorem monomial (f r n l p j : K) :
    (3-f-r)*(n-l)-r*(p-j-n+l)=(3-f)*(n-l)-r*(p-j) := by ring

theorem affine (a b c x y t : K) :
    (c^2-4*b*a)*(x+y*t)=
      (2*b*x-c*y)*(t*(c+2*b*t)-2*(a+c*t+b*t^2))+(c*x-2*a*y)*(c+2*b*t) := by ring

theorem linear (a b c x y : K) :
    2*b*(c*x-2*a*y)=(c^2-4*b*a)*y+(2*b*x-c*y)*c := by ring

theorem logarithmic (a b c x y t z : K) :
    z*(c^2-4*b*a)*(x+y*t)=
      (2*b*x-c*y)*(t*(z*(c+2*b*t))-2*z*(a+c*t+b*t^2))+
        (c*x-2*a*y)*(z*(c+2*b*t)) := by ring

theorem lowering (b t : K) : (1+2*b*t)^2-4*b*(1+t+b*t^2)=1-4*b := by ring

theorem top (a b c r z u v w : K)
    (he : a*(r+1)*u+c*r*v+b*(r-1)*w=z*(c*v+2*b*w)) :
    a*(r+1)*u=(z-r)*c*v+b*(2*z-r+1)*w := by linear_combination he

theorem shift (p q r t : K) : p*(r+q*t)-q*(p*t)=p*r := by ring

theorem cone (p q r t x y : K) :
    ((p*x+q*y)*(r*x+t*y)) =
    p*r*x^2+(p*t+q*r)*x*y+q*t*y^2 := by ring

theorem discriminant (p q r t : K) :
    (p*t+q*r)^2-4*(p*r)*(q*t)=(p*t-q*r)^2 := by ring

theorem nonzero (p q r t : K) (h : p*t-q*r ≠ 0) :
    (p*t+q*r)^2-4*(p*r)*(q*t) ≠ 0 := by
  rw [discriminant]
  exact pow_ne_zero _ h

theorem degreeBounds :
    (7*5+6*8=83) ∧ (8*5+6*10=100) ∧ (9*5+6*11=111) ∧
      (10*5+6*13=128) ∧ (84+101+112+129=426) := by decide

#print axioms monomial
#print axioms affine
#print axioms linear
#print axioms logarithmic
#print axioms lowering
#print axioms top
#print axioms shift
#print axioms cone
#print axioms discriminant
#print axioms nonzero
#print axioms degreeBounds

end QuadraticFlow
