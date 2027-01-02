import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

namespace FiniteDirections

theorem degreeFour (h u v w : ℝ) (e1 : -3*u=0) (e2 : v-10*h*u=1)
    (e3 : -17*u+5*w-6*h*v=0) (e4 : -13*v-9*w-2*h*w=0) : False := by
  have hu : u=0 := by linarith
  subst u
  have hv : v=1 := by simpa using e2
  subst v
  have hp : 12*h^2+54*h+65=0 := by
    linear_combination -(9+2*h)*e3 - 5*e4
  nlinarith [sq_nonneg (4*h+9)]

theorem exceptional (t : ℝ) :
    4*t^2*(1-6*t^5)-7*(2*t)*(t-t^6) = -10*(t^2+t^7) := by ring

theorem degreeFive (a b u v : ℝ) (e1 : -a*u=0) (e2 : 4*a*v-7*b*u=1)
    (e3 : -13*b*u-2*b*v=0) (e4 : -19*a*u-14*a*v-8*b*v=0) : False := by
  have hz : a*u=0 := by linarith
  rcases mul_eq_zero.mp hz with ha|hu
  · subst a
    linarith
  · subst u
    linarith

theorem degreeSixOne (a b u v : ℝ) (ha : a≤4)
    (e1 : u=0) (e2 : 7*v-4*a*u=1) (e3 : -13*v+2*a*v-9*b*u=0) : False := by
  subst u
  have hv : v=1/7 := by linarith
  subst v
  linarith

theorem degreeSixTwo (h u v : ℝ) (hh : h=2 ∨ h^2+h-1=0)
    (e2 : -4*u=1) (e3 : 2*v-9*h*u=0)
    (e4 : -14*u-8*v-3*h*v=0) : False := by
  have hu : u= -1/4 := by linarith
  subst u
  have hp : 27*h^2+72*h+28=0 := by
    linear_combination 4*(8+3*h)*e3 + 8*e4
  rcases hh with h2|hr
  · subst h
    linarith
  · have he : h= -11/9 := by linarith
    rw [he] at hr
    norm_num at hr

theorem degreeSeven (a b c u : ℝ) (e1 : 3*a*u=0) (e2 : -b*u=1)
    (e3 : -17*a*u-5*c*u=0) (e4 : -13*b*u-9*c*u=0) : False := by linarith

theorem exponents (i j : ℕ) (hj : 1≤j)
    (hu : i+j≤3) : i≤2*j := by omega

theorem leadingPair (a b : ℕ) (ha : 4≤a) (hb : 4≤b)
    (h : a+b=11) : 4≤a ∧ a≤7 := by omega

theorem negativePower (b w m : ℝ) :
    b^2*((1+m*b)*w+m^2) - m*(b^2*w+m*b-1)*b - ((b^2*w+m*b-1)+1)=0 := by ring

theorem recover (b m f g : ℝ) (h : g*b^2-m*f*b-(f+1)=0) :
    (1+m*b)*(f+1-m*b)=b^2*(g-m^2) := by linear_combination -h

theorem coprime (b m : ℝ) : (1-m*b)*(1+m*b)+m^2*b^2=1 := by ring

theorem ray (s t : ℝ) : t^7*s^2*s^5=s^7*t^2*t^5 := by ring

#print axioms degreeFour
#print axioms exceptional
#print axioms degreeFive
#print axioms degreeSixOne
#print axioms degreeSixTwo
#print axioms degreeSeven
#print axioms exponents
#print axioms leadingPair
#print axioms negativePower
#print axioms recover
#print axioms coprime
#print axioms ray

end FiniteDirections
