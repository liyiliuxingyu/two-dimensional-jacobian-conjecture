import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace ThirdChart

variable {K : Type*} [Field K]

theorem triangular (z c q A B : K) :
    (1-c*z)*q^3+A*q^2+B*q = q*(q*((1-c*z)*q+A)+B) := by ring

theorem cubicSurface (r q b : K) :
    r*(q*(q*r+b)) = (q*r+b)*((q*r+b)-b) := by ring

theorem recover (z c q t A B : K) (h : q*t = 1) :
    1+A*t+B*t^2-((1-c*z)*q^3+A*q^2+B*q)*t^3 = c*z := by
  linear_combination ((c*z-1)*((q*t)^2+q*t+1)-A*t*(q*t+1)-B*t^2)*h

theorem eliminateSecond (C e f : K) :
    e*C^2 + (-C*e)*C + f = f := by ring

theorem leadJac (c q t : K) (ht : q*t = 1) :
    (-c*q^3)*(-t^2) = c*q := by
  linear_combination (c*q*(q*t+1))*ht

theorem jacWeight (z Z q t : K) (ht : q*t = 1) :
    t*(z*q+Z) = z+t*Z := by linear_combination z*ht

theorem imageZero (q t p : K) (hq : q*t = 1) (hp : q*p = 0) :
    p = 0 := by
  linear_combination t*hp - p*hq

theorem parameter (k a : ℤ) :
    k*(1+3*a)-a = k + a*(3*k-1) := by ring

theorem strictLower (k a u n : ℤ) (ha : 0 ≤ a)
    (hu : u = k+a*(3*k-1)) (hn : n = 1+3*a) :
    (k-1)*n < u := by rw [hu,hn]; linarith

theorem lineOrder (u n i j m b : ℤ) (hm : m*n = 3*u-1)
    (h : u*i-n*j ≤ b) : n*(m*i-3*j) ≤ 3*b-i := by
  have h' := congrArg (fun x : ℤ => x*i) hm
  linarith

theorem strictD (n p m i : ℤ) (hn : 0 < n) (hi : 1 < i)
    (h : n*p ≤ n*m+1-i) : p < m := by
  apply lt_of_mul_lt_mul_left _ hn.le
  linarith

theorem weightShift (a n u k : ℤ)
    (h : k*n-u=a) (h' : n=1+3*a) : 3*(k*n-u)-n = -1 := by omega

theorem ratioWeight (u v a k m : ℤ)
    (hu : u = k+a*m) (hv : v = k-1+a*(m-3)) :
    u+v-1-a = (2*k-2)+a*(2*m-4) := by rw [hu,hv]; ring

theorem reverseWronskian (u v m f g F G t : K)
    (h : u*(m-3)-v*m = -1) :
    u*f*((m-3)*g-t*G) - v*(m*f-t*F)*g =
      -(f*g+u*t*f*G-v*t*F*g) := by
  linear_combination (f*g)*h

theorem sumOrder (k l m : ℤ) (hm : m = 3*k-1) :
    3*(k-l)-1 = m-3*l := by omega

#print axioms triangular
#print axioms cubicSurface
#print axioms recover
#print axioms eliminateSecond
#print axioms leadJac
#print axioms jacWeight
#print axioms imageZero
#print axioms parameter
#print axioms strictLower
#print axioms lineOrder
#print axioms strictD
#print axioms weightShift
#print axioms ratioWeight
#print axioms reverseWronskian
#print axioms sumOrder

end ThirdChart
