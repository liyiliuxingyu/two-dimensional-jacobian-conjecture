import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace TriangleTest

variable {K : Type*} [Field K]

theorem evenCase (a : K) :
    8*(1+3*a^2-4*a^3-6*(a^2*(1-a)^2))-7 =
    -(2*a-1)^3*(6*a+1) := by ring

theorem eliminant (p t w v h : K) :
    -4*(-v^6+2*p^2*v^4+w*v^2-8*h*v+4*p*h)
    -(2*v-3*p)*(2*v^5+3*p*v^4+t*v^2+6*h)
    = p^2*v^4-2*t*v^3+(3*p*t-4*w)*v^2+20*h*v+2*p*h := by ring

theorem constantTerm (c s r h : K) (hc : c ≠ 0)
    (he : c*r=2*h) (hf : c*s=6*h) : s=3*r := by
  apply mul_left_cancel₀ hc
  linear_combination hf - 3*he

theorem linearTerm (b c j r h : K) (hc : c ≠ 0)
    (he : c*r=2*h) (hm : b*r+c=20*h) (hf : b*(3*r)+c*j=0) :
    j=3-30*r := by
  apply mul_left_cancel₀ hc
  linear_combination hf - 3*hm + 30*he

theorem leadingTerm [CharZero K] (a j r : K)
    (hj : j+2*a=3) (hu : j=3-30*r) : a=15*r := by
  linear_combination (hj-hu)/2

theorem secondTerm [CharZero K] (b r : K)
    (hb : 3*r+15*r*(3-30*r)+2*b=0) : b=225*r^2-24*r := by
  linear_combination hb/2

def disc (a b c : K) := a^2*b^2-4*b^3-4*a^3*c-27*c^2+18*a*b*c

theorem identity (r c : K) :
    (10*r-1)*disc (15*r) (225*r^2-24*r) c =
      27*r^2*(25*r-4)*(75*r-8)*
        (3*r*(15*r)+(3-30*r)*(225*r^2-24*r)+2*c+8*r)
      +27*(-c+1375*r^3-200*r^2)*((10*r-1)*c-(225*r^2-24*r)*r) := by
  unfold disc
  ring

theorem repeated [CharZero K] (r c : K) (hr : r ≠ 0)
    (hl : (10*r-1)*c=(225*r^2-24*r)*r)
    (hf : 3*r*(15*r)+(3-30*r)*(225*r^2-24*r)+2*c+8*r=0) :
    disc (15*r) (225*r^2-24*r) c = 0 := by
  have hn : 10*r-1 ≠ 0 := by
    intro he
    have hh : (225*r^2-24*r)*r = 0 := by rw [← hl, he, zero_mul]
    have hs := (mul_eq_zero.mp hh).resolve_right hr
    have hc : (20:K) = 0 := by
      linear_combination 20*(150*r-1)*he - (400:K)/3*hs
    exact (by norm_num : (20:K) ≠ 0) hc
  apply mul_left_cancel₀ hn
  rw [identity, hf, hl]
  ring

theorem roots (x y z : K) :
    disc (-(x+y+z)) (x*y+y*z+z*x) (-(x*y*z)) =
    (x-y)^2*(x-z)^2*(y-z)^2 := by
  unfold disc
  ring

#print axioms evenCase
#print axioms eliminant
#print axioms constantTerm
#print axioms linearTerm
#print axioms leadingTerm
#print axioms secondTerm
#print axioms identity
#print axioms repeated
#print axioms roots

end TriangleTest
