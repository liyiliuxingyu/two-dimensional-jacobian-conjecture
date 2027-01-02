import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ShortDrop

variable {K : Type*} [CommRing K]

theorem productSecond (x y z a b c : K) :
    x*a-2*y*b+z*c = x*(a-2*b+c)+2*(x-y)*(b-c)+(x-2*y+z)*c := by
  ring

theorem index (D i j : ℕ) (hi : i=1 ∨ i=D) (hj : j=1 ∨ j=D) :
    i+j=2 ∨ i+j=D+1 ∨ i+j=2*D := by omega

theorem atSecond (A B C H u v b : K)
    (h1 : 2*(1-b)*B=6*A-A^2) (h2 : (1-b)*C=A) :
    2*(1-b)*H^2*(B*u^2+C*H*v)=
    2*A*(3*H^2*u^2+H^3*v)-(A*H*u)^2 := by
  linear_combination H^2*u^2*h1+2*H^3*v*h2

theorem atThird (A B C H u v w : K) :
    (2*B+A^2)*(2*H*u^3+2*H^2*u*v)+
        2*C*(3*H^2*u*v+H^3*w)-2*A*H*u*(B*u^2+C*H*v) =
      2*(2*B+A^2-A*B)*H*u^3+
        (4*B+2*A^2+6*C-2*A*C)*H^2*u*v+2*C*H^3*w := by ring

theorem collision (D k : K) :
    (k-2*D-1)*(k-2*D-2)+6*D*(k-2*D-1)+6*D^2 =
    k*(k-3)+2*D*k-2*D^2+2 := by ring

theorem shortMiddle (t h a b : K) :
    let Q := fun x : K => 2*a^2+2*(x+2)*a*b+(x^2+2*x-2)*b^2
    Q (t+h)*Q (t-h)-Q t^2 =
      h^2*(2*b^2*Q t-(2*a*b+(2*t+2)*b^2)^2)+h^4*b^4 := by
  dsimp only
  ring

theorem constantShort {E : Type*} [Field E] [CharZero E] (t h a b : E)
    (hn : h≠0)
    (h1 : h^2*(2*b^2*t-a^2)+h^4*b^4=0)
    (h2 : (2*h)^2*(2*b^2*t-a^2)+(2*h)^4*b^4=0) :
    b=0 := by
  have hc : 12*h^4*b^4=0 := by linear_combination h2-4*h1
  have ht : (12:E)≠0 := by norm_num
  exact eq_zero_of_pow_eq_zero (Or.resolve_left (mul_eq_zero.mp hc)
    (mul_ne_zero ht (pow_ne_zero 4 hn)))

theorem coeff (x : K) :
    (128-64*x+32*x^2-8*x^3-2*x^4+x^5)^2 =
    512*(32-32*x+24*x^2-12*x^3+3*x^4)+
       x^6*(-192+96*x-12*x^2-4*x^3+x^4) := by ring

theorem curvature : (-8:ℤ)*1-(-2)^2= -12 := by decide

theorem double (D x y : K)
    (h : 1-x-y=0) (h1 : x+D*y=0) :
    (D-1)*x=D := by
  linear_combination -D*h - h1

#print axioms productSecond
#print axioms index
#print axioms atSecond
#print axioms atThird
#print axioms collision
#print axioms shortMiddle
#print axioms constantShort
#print axioms coeff
#print axioms curvature
#print axioms double

end ShortDrop
