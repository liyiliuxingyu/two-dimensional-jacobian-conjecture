import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace BoundaryStar

def arm : ℕ → ℤ
  | 0 => 1
  | 1 => 2
  | n+2 => 2*arm (n+1)-arm n

theorem armDet (n : ℕ) : arm n=(n:ℤ)+1 := by
  induction n using Nat.twoStepInduction with
  | zero => rfl
  | one => rfl
  | more n ih jh =>
    rw [arm, jh, ih]
    push_cast
    ring

theorem starDet (m : ℤ) :
    2*m^2*(2*m-1)-2*(m-1)*m*(2*m-1)-2*m^2=2*m*(m-1) := by ring

theorem starEquations (m : ℤ) :
    2*m-2*(m-1)-2=0 ∧ m*2-m-m=0 ∧ 2*m-2=2*(m-1) ∧
    2*(m-1)=2*m-2 := by refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem interior (m j : ℤ) :
    2*(m-j)-(m-(j-1))-(m-(j+1))=0 := by ring

theorem canonical (m : ℤ) :
    m*2-m-2=m-2 ∧ 2*2-2=(2:ℤ) ∧ 2*1=(2:ℤ) := by
  refine ⟨?_,?_,?_⟩ <;> ring

theorem degree (m : ℤ) :
    - (2*m-2)+(m-1)+m=1 ∧ 4*m-(2*m+2)=2*m-2 ∧
    2*(2*m*(m-1))=(2*m-2)*(2*m) := by refine ⟨?_,?_,?_⟩ <;> ring

theorem liftFactor (z x u s : ℚ) (m : ℕ)
    (h : 1-z^m=x^m*u*s) :
    1-(1-2*z^m)^2=(x*z)^m*(4*u*s) := by
  rw [mul_pow]
  linear_combination 4*z^m*h

theorem parity (m : ℕ) (h : (-1:ℤ)^m=1) : m%2=0 := by
  by_contra hm
  have h1 : m=2*(m/2)+1 := by omega
  rw [h1, pow_succ, pow_mul] at h
  have hs : (-1:ℤ)^2=1 := by decide
  rw [hs, one_pow] at h
  omega

#print axioms armDet
#print axioms starDet
#print axioms starEquations
#print axioms interior
#print axioms canonical
#print axioms degree
#print axioms liftFactor
#print axioms parity

end BoundaryStar
