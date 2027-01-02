import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic

namespace RotatedSquares

theorem cutoff (n k : ℕ) (h : k + 2 ≤ n) : k < n-1 := by
  omega

theorem sameCoefficient {K : Type*} [Field K] (n a b c : K)
    (hn : n ≠ 1) (hc : c^2 ≠ 4) (hab : a ≠ b)
    (ha : (n-1)*(a-4)*(c^2-4)=16*n)
    (hb : (n-1)*(b-4)*(c^2-4)=16*n) : False := by
  have he : (n-1)*(a-b)*(c^2-4) = 0 := by linear_combination ha - hb
  exact (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr hn)
       (sub_ne_zero.mpr hab)) (sub_ne_zero.mpr hc)) he

theorem fourth (n x y : ℝ) (hn : 1 ≤ n) (hx : 0 ≤ x)
    (hy : x < y) (ha : (n-1)*x^2+8*x=16)
    (hb : (n-1)*y^2+8*y=16) : False := by
  have hsq : x^2 ≤ y^2 := by nlinarith
  have h := mul_le_mul_of_nonneg_left hsq (sub_nonneg.mpr hn)
  linarith

theorem cubicPair {K : Type*} [Field K] (n z : K)
    (ha : 15*z*(n-1)+4*n-36=0)
    (hb : 11*z*(n-1)+20*n+44=0) :
    256*n+1056=0 := by
  linear_combination 15*hb - 11*ha

theorem positiveInteger (n : ℕ) : 256*n+1056 ≠ 0 := by
  omega

theorem cubicResult (n : ℕ) (h : 4*n = 36) : n = 9 := by
  omega

theorem width (n p q : ℕ) (hn : 3 ≤ n)
    (hp : 2*n ≤ p) (hq : p+q = 4) : False := by
  omega

theorem thirdDegree (n m d : ℕ) (h : n = m*d)
    (hm : m = 3) (hn : n = 9) : d = 3 := by
  subst m
  omega

#print axioms cutoff
#print axioms sameCoefficient
#print axioms fourth
#print axioms cubicPair
#print axioms positiveInteger
#print axioms cubicResult
#print axioms width
#print axioms thirdDegree

end RotatedSquares
