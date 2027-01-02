import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace MomentRows

variable {K : Type*} [Field K]

theorem removeSecond (A B k x y b v : K)
    (h : A+2*k*x*b+3*v=0) (g : B+2*k*y*b+x*v=0) :
    (3*B-x*A)+2*k*(3*y-x^2)*b=0 := by
  linear_combination 3*g-x*h

theorem removeFifth (B D k j w b : K)
    (h : B+2*k*j*b=0) (f : D-4*k*w*b=0) : 2*w*B+j*D=0 := by
  linear_combination 2*w*h+j*f

theorem pairSingular (C D B E u : K)
    (h : C+u*B=0) (g : D+u*E=0) : C*E-B*D=0 := by
  linear_combination E*h-B*g

theorem twoDet (x y z a b c d e f g h w : K) :
    (3*b-x*a)*g*(4*w*z) - 2*w*(3*y-x^2)*(c*h-g*d) -
      (3*f-x*e)*c*(4*w*z) =
    -2*w*(c*(2*z*(3*f-x*e)+(3*y-x^2)*h)
      -g*(2*z*(3*b-x*a)+(3*y-x^2)*d)) := by ring

theorem cramerIdentity (b c d u a e : K) (hc : c+u*d=0) (h : a+u*e=b) :
    a*d-c*e=b*d := by
  linear_combination d*h-e*hc

theorem combineSquare (k x z d b a v : K)
    (h : a+2*k*x*d*b+3*d*b^2=0) (g : v=4*k*z*d*b) :
    16*k^2*z^2*d*a+8*k^2*z*x*d*v+3*v^2=0 := by
  rw [g]
  linear_combination 16*k^2*z^2*d*h

theorem nonzeroBranch (a x t u : K) (ha : a ≠ 0) (hx : x ≠ 0)
    (h : a*x+u*t=0) : t ≠ 0 ∧ u ≠ 0 := by
  have hm : u*t ≠ 0 := by
    intro hn
    rw [hn,add_zero] at h
    exact mul_ne_zero ha hx h
  exact ⟨right_ne_zero_of_mul hm,left_ne_zero_of_mul hm⟩

theorem zeroBranch (a c t u x y : K) (hc : c ≠ 0) (ht : t ≠ 0)
    (h : u*t=0) (f : c*y+a*x=0) (hx : x=0) : u=0 ∧ y=0 := by
  rw [hx,mul_zero,add_zero] at f
  exact ⟨(mul_eq_zero.mp h).resolve_right ht, (mul_eq_zero.mp f).resolve_left hc⟩

theorem shiftCubic (x y z t : K) :
    27*(t^3+x*t^2+y*t+z) =
      (3*t+x)^3+3*(3*y-x^2)*(3*t+x)+27*z-9*x*y+2*x^3 := by ring

theorem normalizeB (x y d b c P : K)
    (hd : d=3*b+c*x) (hp : 3*P=3*y-x^2) :
    3*(b*x-c*(2*y-x^2))=d*x-6*c*P := by
  rw [hd]
  linear_combination 2*c*hp

theorem cubicCompatibility (a b c P Q d : K)
    (h : d^2=a*P) (g : b*P*d+c*Q=0) :
    c^2*Q^2=a*b^2*P^3 := by
  linear_combination (c*Q-b*P*d)*g+b^2*P^2*h

theorem nonzeroP (a d P : K) (h : d^2=a*P) (hd : d ≠ 0) : P ≠ 0 := by
  intro hP
  rw [hP,mul_zero] at h
  exact pow_ne_zero 2 hd h

theorem residueA (g r a d u : K) (ha : a ≠ 0)
    (h : -(r*a*d)=g*u) : -r*d^4=g*u*(d^3/a) := by
  rw [← h]
  field_simp

theorem residueD (g k a d u : K) (hd : d ≠ 0)
    (h : k*a*d=g*u) : k*a^2=g*u*(a/d) := by
  rw [← h]
  field_simp

theorem jetGap (k r L N : ℤ) (h : r=k-1) (s : L=2*r-1) (g : N=3*(k+r)-2)
    (m : k≥3) : 3*L-N = -4 ∧ 3-N ≤ -10 := by omega

theorem centerSecond (r x y b : K) :
    r*(12*r^2*x^2-18*r^2*y-16*r*x^2+33*r*y+2*x^2-6*y)
      + 3*(6*r-5)*(3*r-1)^2*3*b^2
      + 6*(6*r-5)*(3*r-1)*r*x*b =
    (6*r-5)*(3*(3*r-1)*b+r*x)^2
      - r*(6*r^2-11*r+2)*(3*y-x^2) := by ring

theorem centerThird (r x y z : K) :
    -r*(12*r^2*x^3-36*r^2*x*y-16*r*x^3+57*r*x*y-81*r*z+2*x^3-9*x*y+27*z)
      -2*r^2*(6*r-5)*x*(3*y-x^2) =
    r*(3*r-1)*(27*z-9*x*y+2*x^3) := by ring

#print axioms removeSecond
#print axioms removeFifth
#print axioms pairSingular
#print axioms twoDet
#print axioms cramerIdentity
#print axioms combineSquare
#print axioms nonzeroBranch
#print axioms zeroBranch
#print axioms shiftCubic
#print axioms normalizeB
#print axioms cubicCompatibility
#print axioms nonzeroP
#print axioms residueA
#print axioms residueD
#print axioms jetGap
#print axioms centerSecond
#print axioms centerThird

end MomentRows
