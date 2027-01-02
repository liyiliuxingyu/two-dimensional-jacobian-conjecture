import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SixthCase

theorem force (z f k : ℤ) (he : 4*z+3≤3) (hz : 0≤z) (hk : k=3) (hf : f+k=1+4*z) :
    z=0 ∧ f= -2 := by omega

theorem weights (i j : ℤ) (hi : 1 ≤ i) (hj : 0≤ j) (h : i+j≤9) :
    i+5≤15 ∧ 2*i-1≠0 ∧ 2*(1+3*i)≠0 := by omega

variable {K : Type*} [CommRing K]

theorem scale (w X c a r : K) (har : a*r^2=1) :
    a*r*(a*w*(r*X)^4-4*(r*X)^2+16*c)*a*r =
       w*X^4-4*X^2+16*(a*c) := by
  linear_combination (w*X^4*((a*r^2)^2+(a*r^2)+1) - 4*X^2*(a*r^2+1)+16*a*c)*har

theorem lagrange (w C d H k : K) (eq : C*H+3*w*d*H-2*w*C*k=1) :
    (C+3*w*d)*(H^2-w*C^3)-w*C*(2*H*k-C^3-3*w*C^2*d)=H := by
  linear_combination H*eq

theorem first (p a i f s : K) (hi : i=4*a)
    (h : p+2*a*(-4)-2*p+3*s*f=0) :
    p= -2*i+3*s*f := by linear_combination -h + 2*hi

theorem second (p y a b f g s : K)
    (h : y+2*a*p-12*b-2*(2*y+a*p)+3*s*(g+4*a*f)=0)
    (hu : (3:K) ≠ 0) [IsDomain K] :
    y= -4*b+s*(g+4*a*f) := by
  apply mul_left_cancel₀ hu
  linear_combination -h

theorem rows (a b s p y f g h : K)
    (hp : p= -8*a+3*s*f) (hy : y= -4*b+s*(g+4*a*f))
    (h1 : f*p-4*g=0) (h2 : f*y+g*p-4*h+4*a^2=0) :
    let A := -8*a*f-4*g
    let B := 3*f^2
    let C := -4*b*f-8*a*g-4*h+4*a^2
    let D := f*(g+4*a*f)+3*f*g
    A*D-B*C=0 := by
  have ht : -8*a*f-4*g+s*(3*f^2)=0 := by linear_combination h1-f*hp
  have hq : -4*b*f-8*a*g-4*h+4*a^2+s*(f*(g+4*a*f)+3*f*g)=0 := by
    linear_combination h2-f*hy-g*hp
  dsimp only
  linear_combination (f*(g+4*a*f)+3*f*g)*ht - 3*f^2*hq

theorem lift (a b s : K) (u : K) [IsDomain K] (hn : u ≠ 0) (hs : s ≠ 0)
    (he : (a-b)*(u^2*s)=0) : a=b := by
  exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_right (mul_ne_zero (pow_ne_zero 2 hn) hs))

#print axioms force
#print axioms weights
#print axioms scale
#print axioms lagrange
#print axioms first
#print axioms second
#print axioms rows
#print axioms lift

end SixthCase
