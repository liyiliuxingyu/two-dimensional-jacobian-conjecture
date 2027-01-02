import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace WideDegrees

variable {K : Type*} [Field K]

theorem constantTail (p r d : K) (hp : p^2+d=0) (hd : d ≠ 0)
    (hr : r ≠ 0) (h : r*(2*p^3+3*p*d)=0) : False := by
  have hn : p ≠ 0 := by
    intro he
    subst p
    simp [hd] at hp
  have h0 := (mul_eq_zero.mp h).resolve_left hr
  apply mul_ne_zero hn hd
  linear_combination h0 - 2*p*hp

theorem twoOrders (j z : ℤ) (h : 2 ≤ j) (hz : j ≤ z) :
    2*j-16*z-5 < 1-6*j-8*z ∧
    3-16*(j+z) < 1-6*j-8*z ∧
    5*j-2 < 4*(j+z) := by
  omega

theorem interval (j z : ℤ) (hj : 2 ≤ j) (hz : j ≤ z) :
    3*(j+z) < 2*(3*z+1) ∧ 5*j-2 < 3*z+1+(j+z) ∧
    5*z+2 < 2*(3*z+1) ∧ j+z < 3*z+1 := by
  omega

theorem high (s n m l : ℤ) (ht : m+n=4*s) (hm : l ≤ m)
    (h2 : m < 2*s) (hl : 3*s < 2*l) :
    n < m+s ∧ m+s < 3*s ∧ m < n := by
  omega

theorem edge (j : ℤ) (hj : 4 ≤ j) :
    3*j-2+1 < 2*(2*j-1) ∧ 2*(2*j-1)<5*j-2 ∧
    5*j-2 < 2*(3*j-2) ∧ 5*j-2=3*j-2+(2*j-1)+1 := by
  omega

theorem middleCell (a b u v m₆ m₇ m₈ : K)
    (hv : v ≠ 0) (h8 : m₈ = -u*v) (h11 : v*m₇ = -b*m₈)
    (h7 : m₇+b*u+a*v=0) (h10 : v*m₆ = -b*m₇) :
    2*m₆ = a*b := by
  have hm : m₇ = b*u := by
    apply mul_left_cancel₀ hv
    linear_combination h11 - b*h8
  apply mul_left_cancel₀ hv
  linear_combination 2*h10 - b*h7 - b*hm

theorem lastCell [CharZero K] (a b m : K) (h : 2*m = a*b)
    (h6 : m+a*b = -12) (h9 : 5*(b*m)=16)
    (h3 : a+b = -16) : False := by
  have hm : m = -4 := by
    linear_combination (h+h6)/3
  have hb : 5*b = -4 := by
    linear_combination (5*b*hm-h9)/4
  have ha : a = 10 := by
    linear_combination (5*h-10*hm+a*hb)/4
  have he : (126 : K)=0 := by
    linear_combination 5*h3 - 5*ha - hb
  exact (by norm_num : (126 : K) ≠ 0) he

#print axioms constantTail
#print axioms twoOrders
#print axioms interval
#print axioms high
#print axioms edge
#print axioms middleCell
#print axioms lastCell

end WideDegrees
