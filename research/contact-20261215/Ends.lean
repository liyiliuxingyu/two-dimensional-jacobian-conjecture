import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace ContactAudit

variable {K : Type} [Field K] [CharZero K]

-- G162d fourth case. Repeated roots would annihilate both polynomials.
theorem simple (z : K) (h : 12*z^2-36*z+28=0) : 24*z-36 ≠ 0 := by
  intro dh
  have ht : (1:K) = 0 := by
    linear_combination h - (z/2-3/4) * dh
  exact one_ne_zero ht

-- G163g. Certificates work directly over any extension of characteristic zero.
def H (x : K) := x^4 + 14*x^2 + 1

theorem pivot_one (x : K) (h : H x = 0) : x^2+7 ≠ 0 := by
  intro p
  unfold H at h
  have bad : (48:K) = 0 := by linear_combination (x^2+7)*p - h
  norm_num at bad

theorem pivot_two_four (x : K) (h : H x = 0) : x^2-1 ≠ 0 := by
  intro p
  unfold H at h
  have bad : (16:K) = 0 := by linear_combination (-x^2-15)*p + h
  norm_num at bad

theorem pivot_three (x : K) (h : H x = 0) : x^3+x^2+13*x+1 ≠ 0 := by
  intro p
  unfold H at h
  have bad : (96:K) = 0 := by
    linear_combination (-7*x^3+x^2-97*x+7)*p + (7*x^2+6*x+89)*h
  norm_num at bad

theorem pivot_five (x : K) (h : H x = 0) : x^3+x^2-x-1 ≠ 0 := by
  intro p
  unfold H at h
  have bad : (16:K) = 0 := by
    linear_combination (x^3-x^2+14*x-14)*p + (2-x^2)*h
  norm_num at bad

theorem sixth_order (x : K) (h : H x = 0) : 3*x^3+11*x^2+x+1 ≠ 0 := by
  intro p
  unfold H at h
  have bad : (64:K) = 0 := by
    linear_combination (-41*x^3+11*x^2-571*x+153)*p + (123*x^2+418*x-89)*h
  norm_num at bad

-- G163i. Compare the linear coefficient of the putative triple root.
theorem no_triple (r : K) (h : r^2 = -1) : 8*(1+r)^2 ≠ -4*(1-r)^2 := by
  intro p
  have hz : 8*r = 0 := by linear_combination p - 12*h
  have bad : (8:K) = 0 := by linear_combination 8*h - r*hz
  norm_num at bad

-- G166c. Numerators after square completion.
theorem contact_bound (a : K) (h : 3*a^2-1600 = 0) :
    a*(a^2-320) ≠ 0 := by
  intro p
  have k : 640*a = 0 := by linear_combination 3*p - a*h
  have bad : (1024000:K) = 0 := by linear_combination 3*a*k - 640*h
  norm_num at bad

#print axioms simple
#print axioms pivot_one
#print axioms pivot_two_four
#print axioms pivot_three
#print axioms pivot_five
#print axioms sixth_order
#print axioms no_triple
#print axioms contact_bound

end ContactAudit
