import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Complex.Basic

namespace BackCheck

theorem residueMult {K : Type} [Field K] (x : K) :
    (x^4*(x-1))^5 = (x-1)*(x^5*(x-1))^4 := by ring

theorem unitBound (a i : ℤ) (ha : a < 0) (hi : i < 5) :
    5*a+i < 0 := by omega

theorem dropBound (q k j : ℕ) (hq : 0 < q) (hk : 2 ≤ k) (hj : q ≤ j) :
    q < k*j := by
  have h := Nat.mul_le_mul_right j hk
  omega

theorem cubicOne (z c : ℂ) :
    (z+c)^3-3*(z+c)-z*(z+3*c/2)^2 =
      c^3-3*c+3*(c^2-4)*z/4 := by ring

theorem cubicThree (z : ℂ) :
    (8*z/3-64*z^3/81)^3 - 3*(8*z/3-64*z^3/81)
      + z*(3-32*z^2/9+512*z^4/729)^2 = z := by ring

theorem quintic (z : ℂ) :
    z^5-5*z^3+5*z-z*(z^2-5/2)^2 = -5*z/4 := by ring

#print axioms residueMult
#print axioms unitBound
#print axioms dropBound
#print axioms cubicOne
#print axioms cubicThree
#print axioms quintic

end BackCheck
