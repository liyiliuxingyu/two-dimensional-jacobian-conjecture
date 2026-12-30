import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace EvenFibers

theorem mainDegrees (j z s N t M d : ℤ)
    (hs : s=j+z) (hN : N=2*s) (ht : 2*t=4*z+2-j)
    (hM : M=5*j-2) (hd : d=6*j-2+3*t) :
    d=4*s+j+t ∧ d=2*N+j+t ∧ 2*t=4*s-M ∧ N-t+N-t=M := by
  omega

theorem counts (j s t d g J u : ℤ) (h : d=4*s+j+t) :
    4*s-5*g + 3 + 5*(g-1)+j+t=d-2 ∧
    (4*s-2+j-4*J+u)+(4*J+t-u)=d-2 := by omega

theorem conductor (j z s B D E : ℤ) (hs : s=j+z) :
    48*s^2+16*(s-B)*(3*s-(5*j-2))-16*D+(4*B-1)*(3-8*s)-2*E-(8*s-1)
    = 8*s-2+24*s*(4*z+1)+16*s*j-20*(4*z+1)*B-16*D-2*E := by
  subst s
  ring

theorem farScale (s z j L : ℚ) (hs : s=j+z)
    (hL : 1 ≤ L) (hu : L ≤ 5*z+1) :
    -1/4 < z-L/5 ∧ z-L/5 < z ∧
      2-2*s+5*(z-L/5) = 3*s-(5*j-2)-L := by
  constructor
  · linarith
  constructor <;> linarith

variable {K : Type*} [Field K] [CharZero K]

theorem outer (a x : K) :
    x^3+3/2*(a^2-x^2)*x-a^3 = -(x-a)^2*(x+2*a)/2 := by ring

theorem cubeRoot (w y : K) (hw : w ≠ 0)
    (h : w*y-w^2*y^5/5-4/5=0)
    (h1 : w-w^2*y^4=0) :
    w*y=1 ∧ w^3=1 := by
  have h2 : w*y=1 := by linear_combination 5/4*h- y/4*h1
  have h3 : w*y^4=1 := by
    apply mul_left_cancel₀ hw
    linear_combination -h1
  constructor
  · exact h2
  calc
    w^3 = w^3*(w*y^4) := by rw [h3,mul_one]
    _ = (w*y)^4 := by ring
    _ = 1 := by rw [h2,one_pow]

theorem cubeNext (w y : K) (h : w*y=1) (hy : y^3=1) :
    w^2*y^5/5-w*y^3/3-1/5+1/3=(1-w)/3 ∧
    -4*w^2*y^3 = -4*w^2 := by
  have h' : w^2*y^5=1 := by
    rw [show w^2*y^5=(w*y)^2*y^3 by ring,h,hy]
    ring
  rw [h',hy]
  constructor <;> ring

omit [CharZero K] in
theorem boundedJac (A A' h h' X w : K) (he : 3*A'*h-2*A*h'=w) :
    (A'*X^2)*(3*h*X^2)-(2*A*X)*(h'*X^3)=w*X^4 := by
  linear_combination X^4*he

omit [CharZero K] in
theorem criticalDefect (A A' h h' w : K) (he : 3*A'*h-2*A*h'=w) :
    2*h*h'*A-3*h^2*A' = -w*h := by
  linear_combination -h*he

omit [CharZero K] in
theorem finitePoint (A h a r : K) (hh : h ≠ 0)
    (he : h^2=r^2*A^3) :
    A*(r*a*A/h)^2=a^2 ∧ h*(r*a*A/h)^3=r*a^3 := by
  constructor
  · field_simp
    rw [he]
    ring
  · field_simp
    rw [he]
    ring

#print axioms mainDegrees
#print axioms counts
#print axioms conductor
#print axioms farScale
#print axioms outer
#print axioms cubeRoot
#print axioms cubeNext
#print axioms boundedJac
#print axioms criticalDefect
#print axioms finitePoint

end EvenFibers
