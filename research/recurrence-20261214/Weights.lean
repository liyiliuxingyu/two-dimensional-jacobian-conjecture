import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Field.Basic

namespace Weights

/- A49: if every degree-D monomial vanishes, then a variable whose weight
   represents D with e must vanish whenever e is nonzero. -/
theorem mixed {K : Type} [Field K] {x e : K} (he : e ≠ 0) (k a : ℕ)
    (h : e^k * x^a = 0) : x = 0 := by
  by_contra hx
  exact (mul_ne_zero (pow_ne_zero k he) (pow_ne_zero a hx)) h

theorem missing61 (a b : ℕ) : 6*a + 7*b ≠ 17 := by omega
theorem missing62 (a : ℕ) : 6*a ≠ 17 := by omega
theorem missing63 (a : ℕ) : 5*a ≠ 17 := by omega
theorem missing64 (a b : ℕ) : 7*a + 9*b ≠ 17 := by omega

/- A51, A52: coefficient extraction, with formal derivative data. -/
theorem discriminant (T b x h e c l : ℚ) :
    (T-b)^4-2*h*(T-b)^3-4*e*x*(T-b)^2-8*c*x^2*(T-b)-16*l*x^3 =
      T^4+(-4*b-2*h)*T^3+(6*b^2+6*h*b-4*e*x)*T^2+
      (-4*b^3-6*h*b^2+8*e*x*b-8*c*x^2)*T+
      (b^4+2*h*b^3-4*e*x*b^2+8*c*x^2*b-16*l*x^3) := by ring

theorem initial (e h t u c l : ℚ) (hc : 3*c = -h*(u+2*h*t))
    (hl : 3*l = e*(u+2*h*t)) : c*e = -h*l := by
  linear_combination e / 3 * hc + h / 3 * hl

theorem vanishing {K : Type} [Field K] (th c₁ c₂ c₃ : K) (ht : th ≠ 0)
    (rel : c₃ * (-(th*c₂)) = -(th^2*c₁+th*c₂*c₃)) : c₁ = 0 := by
  have hh : th^2*c₁ = 0 := by linear_combination rel
  by_contra hx
  exact (mul_ne_zero (pow_ne_zero 2 ht) hx) hh

theorem differential {K : Type} [Field K] (x C dC A dA M dM N : K)
    (h : x*dM=N*M) :
    C^3*(4*x*A*dC-(N*A+x*dA)*C) =
    x*A*(4*C^3*dC-dM*A-M*dA)-(N*A+x*dA)*(C^4-M*A) := by
  linear_combination A^2*h

theorem gap (l s a : ℕ) (hs : 2 ≤ s) (ha : a+2*l = 4*s)
    (hw : s ≤ a + max a 1) : 2 ≤ a ∧ 4*l ≤ 7*s := by omega

theorem gapZero (l s a : ℕ) (ha : a+2*l=4*s)
    (hw : s+4 ≤ 2*a) : 4*l+4 ≤ 7*s := by omega

#print axioms mixed
#print axioms missing61
#print axioms missing62
#print axioms missing63
#print axioms missing64
#print axioms discriminant
#print axioms initial
#print axioms vanishing
#print axioms differential
#print axioms gap
#print axioms gapZero
/- A62: after the polynomial degree and order estimates. -/
theorem sharpGap (l s a k : ℕ) (ha : a+2*l = 4*s)
    (h : 2*s+k+1 ≤ 3*a) : 3*l+k/2+1 ≤ 5*s := by omega

/- G66-67: only the numerical contradictions, conditional on topology. -/
theorem adjust (b h d : ℤ) (hbh : b+h=2*d) : -2*d-(-b) = -h := by omega

theorem oddBoundary (m t : ℕ) : 2*m*t^2 ≠ 5 := by
  rw [mul_assoc]
  omega

theorem squareBoundary (t : ℕ) (bad : t^2 = 3 ∨ t^2 = 5 ∨ t^2 = 15) : False := by
  have h : t ≤ 3 := by
    by_contra! h'
    have : 4 ≤ t := by omega
    rcases bad with b | b | b <;> nlinarith
  have : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 := by omega
  rcases this with rfl | rfl | rfl | rfl <;> norm_num at bad

theorem indexTwo (t : ℕ) (h : t^2 = 4) (odd : t%2 = 1) : False := by
  have ht : t = 2 := by
    by_cases a : t ≤ 1
    · nlinarith
    · by_cases b : 3 ≤ t
      · nlinarith
      · omega
  omega

#print axioms sharpGap
#print axioms adjust
#print axioms oddBoundary
#print axioms squareBoundary
#print axioms indexTwo
end Weights
