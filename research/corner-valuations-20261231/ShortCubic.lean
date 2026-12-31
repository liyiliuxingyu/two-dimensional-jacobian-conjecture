import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace ShortCubic

variable {T : Type*} [CommRing T] {F : Type*} [Field F] [CharZero F]

omit [CharZero F] in
theorem derivative (x y X Y a r R : F)
    (hr : r=y^2-x^3-a*x) (hd : R=2*y*Y-3*x^2*X-a*X) :
    (2*x*Y-3*X*y)*y = -2*a*x*X+x*R-3*X*r := by
  linear_combination 3*X*hr - x*hd

theorem remainder (p s b a c : F) (hc : 4*c=8*p*b-3*s^2-4*a) :
    8*((p^3+3*p*s/2+b)^2-(p^2+s)^3-a*(p^2+s)) =
    8*p^2*c+s^3+4*a*s+12*s*c+8*b^2 := by
  linear_combination -(2*p^2+3*s)*hc

theorem eliminate (p s b a c r : T) (hc : 8*p*b=3*s^2+4*(a+c))
    (hr : 8*r=8*p^2*c+s^3+4*a*s+12*s*c+8*b^2) :
    c*(3*s^2+4*(a+c))^2+8*b^2*(s^3+4*a*s+12*s*c+8*b^2-8*r)=0 := by
  linear_combination -c*(8*p*b+(3*s^2+4*(a+c)))*hc-8*b^2*hr

theorem third (s b a c d r : T) (hd : d=9*c*s+8*b^2)
    (he : c*(3*s^2+4*(a+c))^2+8*b^2*(s^3+4*a*s+12*s*c+8*b^2-8*r)=0) :
    d*(d+s^3+4*a*s-6*c*s-8*r)+16*c*(a+c)^2-12*a*c*s^2-3*c^2*s^2+72*c*r*s=0 := by
  subst d
  linear_combination he

theorem thirdModel (u : F) :
    let x:=u^6-6*u^2
    let y:=u^9-9*u^5+27*u/2
    y^2-x^3+27*x=81*u^2/4 := by
  dsimp
  ring

theorem fourth (a b c d p s : T) (hd : d=9*c*s+8*b^2)
    (hc : 8*p*b=3*s^2+4*(a+c)) :
    (32*d*b+64*b^3+144*b*c*s+216*c^2*p)*b=
      d^2+108*c^2*(a+c)+32*d*b^2 := by
  subst d
  linear_combination 27*c^2*hc

theorem fourthAlt (a b c d s : T) (hd : d=9*c*s+8*b^2) :
    d^2+108*c^2*(a+c)+32*d*b^2=5*d^2+108*a*c^2-36*c*(d*s-3*c^2) := by
  subst d
  ring

theorem fifth (b c d j p s : T) (hd : d=9*c*s+8*b^2)
    (hj : j=32*d*b+64*b^3+144*b*c*s+216*c^2*p) :
    40*d*b-j=c*(-72*b*s-216*c*p) := by
  subst j d
  ring

#print axioms derivative
#print axioms remainder
#print axioms eliminate
#print axioms third
#print axioms thirdModel
#print axioms fourth
#print axioms fourthAlt
#print axioms fifth

end ShortCubic
