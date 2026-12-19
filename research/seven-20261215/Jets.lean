import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace Seven

/- G135c. The two affine systems and the nonlinear common-point step. -/
theorem firstPair {K : Type} [Field K] [CharZero K] (x y : K)
    (a : 2*x + 4*y - 9 = 0) (b : x + 6*y - 9 = 0) :
    4*x = 9 ∧ 8*y = 9 := by
  constructor
  · linear_combination 3*a - 2*b
  · linear_combination 2*b - a

theorem thirdPair {K : Type} [Field K] [CharZero K] (x y : K)
    (a : 16*x^2 + 24*x - 64*y - 27 = 0)
    (b : 64*x^2 + 48*x - 256*y - 27 = 0) :
    16*x = 27 ∧ 1024*y = 945 := by
  have hx : 16*x = 27 := by linear_combination (4*a - b) / 3
  refine ⟨hx, ?_⟩
  linear_combination (16*x+51)*hx - 16*a

/- G136c. Eliminate a variable without assuming either pivot is nonzero
   at the specialized parameter. -/
theorem jointPivot {K : Type} [Field K] (a b h k c d x : K)
    (unit : h*a + k*b = 1) (p : a*x+c = 0) (q : b*x+d = 0) :
    x = -(h*c+k*d) ∧ b*c-a*d = 0 := by
  constructor
  · linear_combination h*p + k*q - x*unit
  · linear_combination b*p - a*q

/- G137a. Signed comparison in one exceptional direction. -/
theorem corrected (s b a : ℤ) (hs : 0 ≤ s) (hb : 0 ≤ b) (cmp : a ≤ b) :
    0 ≤ (1+s)*b - s*a := by
  have t := mul_nonneg hs (sub_nonneg.mpr cmp)
  linarith

/- G137b. Multiply the intersection identity by a common denominator n.
   d is the integral self-intersection. q is n times Q_I dot D_i. -/
theorem integralStep (s n d q : ℤ)
    (hs : 0 ≤ s) (hn : 0 < n) (effective : s*n*d ≤ q)
    (adjunction : -n ≤ n*d + q) : 0 ≤ q := by
  by_contra h
  have hd : d < 0 := by
    by_contra h'
    have : 0 ≤ s*n*d := mul_nonneg (mul_nonneg hs hn.le) (by omega)
    omega
  have hmul := mul_le_mul_of_nonneg_left (show d ≤ -1 by omega) hn.le
  linarith

/- G138b,c. Valuation arithmetic and the genus-zero gluing constraint. -/
theorem valuation (a b c d e : ℕ)
    (enough : b+c ≤ d) (mon : b+e = min (a+b) (d-c)) :
    e = min a (d-(b+c)) := by omega

theorem noLoss (k s u v g : ℤ) (hk : 2 ≤ k) (hs : 1 ≤ s)
    (hg : 0 ≤ g) (bound : k*s ≤ u) (count : v = s*g+u-k-s+1)
    (h : v = 0) : s = 1 ∧ u = k ∧ g = 0 := by
  have h₀ := mul_nonneg (show 0 ≤ k-2 by omega) (show 0 ≤ s-1 by omega)
  have h₁ := mul_nonneg (show 0 ≤ s by omega) hg
  have h₂ : s = 1 := by linarith
  subst s
  simp only [one_mul] at count
  simp only [mul_one] at bound
  omega

/- G140a. The two possible indices in the transverse local chart. -/
theorem transverse (r d : ℤ) (idx : r = 1 ∨ r = 2)
    (ordinary : r = 1 → 2*d = 0)
    (singular : r = 2 → 2*d = -1) : r = 1 ∧ d = 0 := by omega

/- G143. Denominators cleared in the two weight inequalities.
   a/b is lambda, c/b the pole order L, and r the fiber multiplicity. -/
theorem growth (a b c r j l : ℤ)
    (ha : 0 < a) (hb : 0 < b) (hr : 0 < r) (hl : 1 ≤ l)
    (order : a ≤ c) (ineq : r*a*(j-l) ≥ (r*c+b)*l) :
    2*l+1 ≤ j := by
  have p := mul_pos hr ha
  have q := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left order hr.le)
    (show 0 ≤ l by omega)
  have k := mul_pos hb (show 0 < l by omega)
  by_contra h
  have bound := mul_le_mul_of_nonneg_left (show j-l ≤ l by omega) p.le
  linarith only [q,k,bound,ineq]

/- G145c. The required top equality for j = 3, L = 2. -/
theorem noThree (r : ℤ) (eq : r*3*2 = r*(2+2)+1) :
    False := by omega

/- G145c. Cleared equality of two neighboring scales in the e = 3 case.
   x, y, z represent r*lambda, r*L, r*alphaStar after scaling by b. -/
theorem middle (x y z b : ℤ) (split : y+z = 2*b)
    (eq : 4*x = 3*b + 3*(x-z)) : x = 3*y-3*b := by omega

#print axioms noThree
#print axioms middle
#print axioms transverse
#print axioms growth
#print axioms firstPair
#print axioms thirdPair
#print axioms jointPivot
#print axioms corrected
#print axioms integralStep
#print axioms valuation
#print axioms noLoss

end Seven
