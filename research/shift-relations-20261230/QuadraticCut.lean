import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace QuadraticCut

theorem centerDerivative {K : Type*} [CommRing K]
    (w A a h d p q f B : K)
    (hh : 3*a*h-2*A*d=w)
    (hp : a*p-2*A*q+3*h*f=6*w*B^2-4) :
    2*((q*A+p*a)*h-p*A*d)-3*f*h^2 = (4-6*w*B^2)*h + w*p := by
  linear_combination p*hh - h*hp

theorem reducedPole {K : Type*} [Field K] [CharZero K]
    (A h k r D B : K) (hd : A*B=D) :
    (k + 2*r*B + 3*h*B^2)*A^2 = k*A^2+2*r*A*D+3*h*D^2 := by
  rw [← hd]
  ring

theorem localMatrix {K : Type*} [CommRing K]
    (A D u k r : K) :
    (-D)*(-D-2*r*u*A) - A*(-k*u*A) =
      D^2+2*r*u*A*D+k*u*A^2 := by ring

theorem stepIdentity {K : Type*} [Field K] [CharZero K]
    (x t : K) (h0 : x≠0) (h1 : x+t≠0) (h2 : x+2*t≠0)
    (h3 : x+3*t≠0) :
    -4/x + 12/(x+t) - 12/(x+2*t) + 4/(x+3*t) =
      (-24*t^3)/(x*(x+t)*(x+2*t)*(x+3*t)) := by
  have u2 : x+t*2 ≠ 0 := by rw [mul_comm t]; exact h2
  have u3 : x+t*3 ≠ 0 := by rw [mul_comm t]; exact h3
  field_simp [h0,h1,h2,h3,u2,u3]
  ring

theorem stepNonzero {K : Type*} [Field K] [CharZero K]
    (x t : K) (ht : t≠0) (h0 : x≠0) (h1 : x+t≠0) (h2 : x+2*t≠0)
    (h3 : x+3*t≠0) :
    -4/x + 12/(x+t) - 12/(x+2*t) + 4/(x+3*t) ≠ 0 := by
  rw [stepIdentity x t h0 h1 h2 h3]
  exact div_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ ht))
    (mul_ne_zero (mul_ne_zero (mul_ne_zero h0 h1) h2) h3)

theorem fourSteps (j z : ℤ) :
    (2+z-4*j)+(z+j) = 2+2*z-3*j ∧
    (2+z-4*j)+2*(z+j) = 2+3*z-2*j ∧
    (2+z-4*j)+3*(z+j) = 2+4*z-j := by
  constructor
  · ring
  constructor <;> ring

theorem strictExceptional (j z k f : ℤ) (hz : 0 ≤ z) (hj : 4*z+3 ≤ j)
    (hk : k=j) (hf : f=1+4*z-j) :
    4*z+2<j ∧ z+2-4*j+2*j+z<j ∧ f≤-2 ∧
        2+2*z-3*j<0 ∧ 2+3*z-2*j<0 ∧ 2+z-4*j<0 ∧ k>0 := by omega

theorem killExceptional (j z k r : ℤ) (hz : 0 ≤ z) (hj : 4*z+3 ≤ j)
    (hk : k=j) (hr : r≤z) (h : k+4*j-2-2*r ≤ 4*j) : False := by omega

theorem mainDegrees (j z k f : ℤ) (hz : 0 ≤ z) (hj : 2 ≤ j)
    (hk : 2*k=j+2+4*z) (hf : 2*f=4*z-j) :
    k-j=f+1 ∧ k<3*j+2*z ∧ 2+2*z-3*j<k-j ∧
    f+1+(z-2*j+2)+z<4*z+2 ∧ f+1+k=4*z+2 ∧ z+j>0 := by omega

theorem bound (j z k f : ℤ) (hz : 0 ≤ z) (hj : 2 ≤ j)
    (hk : 2*k=j+2+4*z) (hf : 2*f=4*z-j) (hf1 : f≠-1)
    (h : k+4*j-2 ≤ 16*z+8) :
    9*j≤28*z+18 ∧ j≤4*z ∧ 0≤f ∧ 1≤z ∧ Even j := by
  refine ⟨by omega,by omega,by omega,by omega,?_⟩
  exact ⟨k-1-2*z,by omega⟩

#print axioms centerDerivative
#print axioms reducedPole
#print axioms localMatrix
#print axioms stepIdentity
#print axioms stepNonzero
#print axioms fourSteps
#print axioms strictExceptional
#print axioms killExceptional
#print axioms mainDegrees
#print axioms bound

end QuadraticCut
