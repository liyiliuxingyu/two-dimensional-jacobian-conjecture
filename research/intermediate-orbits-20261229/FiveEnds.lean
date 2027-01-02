import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace FiveEnds

theorem disk_budget (n a q L g j : ℤ)
    (qpos : 2 ≤ q) (count : n+a = 2*q+2)
    (hurwitz : 2*g=2-n-a+q*L) (nonrat : 1 ≤ g) (even : L=2*j) :
    4 ≤ L ∧ g=q*(j-1) := by
  subst L
  have eq : g=q*(j-1) := by linarith
  refine ⟨?_,eq⟩
  by_contra! bad
  have : j ≤ 1 := by omega
  nlinarith

theorem bound_five (H b E p0 p1 p2 : ℤ)
    (a0 : p0=b+H-2*E) (a1 : p1=4*E)
    (a2 : p2= -H-2*E) (idx : 3*p2-p1+p0 ≤ 0) :
    b ≤ 2*H+12*E := by
  linarith

theorem one_color (H k b E : ℤ) (lk : 4 ≤ k)
    (B : 3*k^2+(1-H)*k ≤ b) (bound : b ≤ 2*H+12*E) (budget : E ≤ 2) :
    2 < H := by
  by_contra! bad
  nlinarith [mul_le_mul_of_nonneg_right bad (show 0 ≤ k by omega)]

theorem two_colors (H k b : ℤ) (lk : 2 ≤ k)
    (B : 3*k^2+(1-H)*k ≤ b) (bound : b ≤ 2*H) :
    k+1 < H := by
  by_contra! bad
  nlinarith [mul_le_mul_of_nonneg_right bad (show 0 ≤ k by omega)]

theorem center (H k d : ℤ) (high : k+1 < H) (pos : 1 ≤ d) (le : d ≤ k) :
    2*d < H+d-1 ∧ ¬ H+d-1 ∣ 2*d := by
  refine ⟨by omega, ?_⟩
  rintro ⟨s, hs⟩
  by_cases h : s ≤ 0
  · nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ H+d-1 by omega) h]
  · nlinarith [mul_le_mul_of_nonneg_left (show 1 ≤ s by omega)
      (show 0 ≤ H+d-1 by omega)]

-- Riemann-Hurwitz after clearing m*d, with N*m=O.
theorem last_orbit (d m N O : ℤ) (dd : 2 ≤ d) (few : O ≤ 3)
    (size : N*m=O)
    (rh : (2*N-2)*d*m=(N-1)*d*m+(N*d-N)*m+(2-m)*d) :
    False := by
  have : O=2*d := by linarith
  omega

#print axioms disk_budget
#print axioms bound_five
#print axioms one_color
#print axioms two_colors
#print axioms center
#print axioms last_orbit

end FiveEnds
