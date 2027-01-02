import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace QuadraticGap

variable {K : Type*} [Field K]

theorem fixedDerivative (a b : K) (h : a = -a) (h' : b = -b)
    (hn : (2:K) ≠ 0) : a=0 ∧ b=0 := by
  constructor
  · apply mul_left_cancel₀ hn
    linear_combination h
  · apply mul_left_cancel₀ hn
    linear_combination h'

theorem vertexJacobian (r Hr Ht C : K) (h : C*Ht= -1) :
    C * (Hr*0-Ht*(2*r)) = 2*r := by
  linear_combination -2*r*h

theorem integralJacobian (p q r zt : K) :
    (p-2*r*q)*zt+2*r*(q*zt)=p*zt := by ring

theorem returnOdd (n d t j : ℕ)
    (h : ((2*n+1)*d) ∣ 2*(j*t)) : 2*n+1 ∣ j*t := by
  have ht : (2*n+1) ∣ 2*(j*t) := dvd_trans (dvd_mul_right _ _) h
  have hn := dvd_mul_of_dvd_right ht n
  have hh : 2*n+1 ∣ (2*n+1)*(j*t) := dvd_mul_right _ _
  have e : (2*n+1)*(j*t)-n*(2*(j*t))=j*t := by
    rw [show (2*n+1)*(j*t)=j*t+n*(2*(j*t)) by ring, Nat.add_sub_cancel]
  rw [← e]
  exact Nat.dvd_sub hh hn

theorem evenDegree (n d t : ℕ) (h : (2*n+1)*d=2*t) : 2 ∣ d := by
  have hi : 2*(n*d)+d=2*t := by nlinarith only [h]
  omega

theorem evenMultiplicity (s t : ℕ) (h : 2*t=s) : s ≠ 1 := by
  omega

theorem tripleGap (a x y b : ℕ)
    (hl : y < x) (ha : 3 ≤ a) (h : y+a*(x-y) ≤ b) :
    3*x ≤ b+2*y ∧ y+3 ≤ b := by
  have hi := Nat.mul_le_mul_right (x-y) ha
  omega

theorem noIntermediate (a x y b m : ℕ) (hm : m ≤ y)
    (hl : y < x) (ha : 3 ≤ a) (h : y+a*(x-y) ≤ b)
    (hb : b < m+3) : False := by
  have h1 := (tripleGap a x y b hl ha h).2
  omega

#print axioms fixedDerivative
#print axioms vertexJacobian
#print axioms integralJacobian
#print axioms returnOdd
#print axioms evenDegree
#print axioms evenMultiplicity
#print axioms tripleGap
#print axioms noIntermediate

end QuadraticGap
