import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Nodes

-- G182c: the multiplicity sums force the rank bound.
theorem rank_bound (q n b U : ℤ) (hq : 2 ≤ q) (hu : 0 ≤ U)
    (sum : U + b + 1 = 2*q - n) (genus : q*(q-1) ≤ U*(U+1)) :
    b ≤ q - n := by
  by_contra bad
  have h : U ≤ q - 2 := by linarith
  nlinarith [mul_nonneg (show 0 ≤ q - 2 - U by linarith)
      (show 0 ≤ q + U - 1 by linarith)]

-- G182e: the two genus formulae cannot coexist with this bound.
theorem incompatible (q n t r b : ℤ) (ht : 1 ≤ t) (hr : 1 ≤ r)
    (hb : 1 ≤ b) (ub : b ≤ q - n)
    (eq : (2*r-1)*t = (2*t+1)*(q-1-n+r) - b) : False := by
  nlinarith [mul_nonneg (show 0 ≤ t by linarith)
    (show 0 ≤ q - 1 - n by linarith)]

-- G185c: convert the strict-transform genus to the total-transform expression.
theorem correction (a b n r : ℤ) :
    (r-1)*(a+b-r-1) + a*b*n - r*(a+b-r) = a*b*n - (a+b) + 1 := by
  ring

-- G186: Picard pairing in the basis of total transforms.
theorem projected (l u i j L U I J : ℤ) :
    2*(l*L-u*U-i*I-(l-u-i)*(L-U-I)-j*J-(l-u-j)*(L-U-J)) =
    l*L-(2*u-l)*(2*U-L)-(2*i-l+u)*(2*I-L+U)-(2*j-l+u)*(2*J-L+U) := by
  ring

-- G188b, after extracting the indicated five coefficients.
theorem cubic {K : Type} [Field K] [CharZero K] (a b c d l m n o : K)
    (h11 : 8*a - 4*l - 12 = 0)
    (h12 : 8*a + 16*b - 8*l - 4*m - 18 = 0)
    (h21 : 12*a + 16*c - 6*l - 6*n - 26 = 0)
    (h22 : 36*b + 24*c + 24*d - 9*l - 9*m - 12*n - 6*o - 21 = 0)
    (h32 : -4*a + 16*b + 24*c + 48*d - 2*l - 4*m - 15*n - 12*o - 6 = 0) :
    False := by
  have ne : (-12 : K) = 0 := by
    linear_combination -21*h11 + 14*h12 + 6*h21 - 8*h22 + 4*h32
  norm_num at ne

-- G187c: an independent certificate for the first leading family.
theorem even_obstruction {K : Type} [Field K] [CharZero K]
    (b : K) (f : b^2 + 2*b + 10 = 0) (g : 2549*b + 16930 = 0) : False := by
  have ne : (265289770 : K) = 0 := by
    linear_combination 2549^2*f - (2549*b + 2*2549 - 16930)*g
  norm_num at ne

-- G183e. The simple-root obstruction does not require characteristic two.
theorem simple_root {K : Type} [Field K] (α β ξ c : K) (hx : ξ ≠ 0) (hc : c ≠ 0)
    (f : α^2 + ξ*β^2 = 0) (g : β^2 + ξ^2*c^2*β = ξ^4*c^4)
    (h : α*(ξ^2*c^2+β) = 0) : False := by
  have hne : ξ^4*c^4 ≠ 0 := mul_ne_zero (pow_ne_zero 4 hx) (pow_ne_zero 4 hc)
  apply hne
  rw [← g, pow_two β, ← add_mul, add_comm]
  rcases mul_eq_zero.mp h with ha | ht
  · rw [ha, zero_pow (by decide : 2 ≠ 0), zero_add] at f
    have hb := (mul_eq_zero.mp f).resolve_left hx
    rw [pow_two] at hb
    have hb0 : β = 0 := (mul_eq_zero.mp hb).elim id id
    rw [hb0, mul_zero]
  · rw [ht, zero_mul]

#print axioms simple_root
#print axioms rank_bound
#print axioms incompatible
#print axioms correction
#print axioms projected
#print axioms cubic
#print axioms even_obstruction
end Nodes
