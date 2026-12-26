import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Fibers

/- A70–71. Here identity is the evaluated certificate, for a finite index set
   of rows. Computing that certificate is a separate finite-field test. -/
theorem witness {K : Type} [Field K] {ι : Type} (I : Finset ι)
    (a f : ι → K) (x : K) (d : ℕ)
    (identity : ∑ i ∈ I, a i * f i = x ^ d)
    (zero : ∀ i ∈ I, f i = 0) : x = 0 := by
  have h : x ^ d = 0 := by
    rw [← identity]
    exact Finset.sum_eq_zero fun i hi => by rw [zero i hi, mul_zero]
  by_contra hx
  exact pow_ne_zero d hx h

/- G118. The order filtration and Riemann-Roch supply the premises. -/
theorem clifford (r s g h d : ℤ)
    (dimH : h ≤ r) (rr : s = d + 1 - g + r)
    (products : r + s - 1 ≤ g) : d ≤ 2 * (g - h) := by omega

theorem budget (a b g h m p q t : ℤ)
    (hi : p*t = m+a+2*g-2) (lo : q*t = m+b+2*h-2)
    (nonneg : a+b-2 ≤ t) (order : q+1 ≤ p)
    (ht : 0 ≤ t) : h+b ≤ g+1 := by
  have more := mul_le_mul_of_nonneg_right order ht
  linarith

/- G124a. The geometric input is the existence of a lift y of the radical. -/
theorem norm4 (xx yy zz : ℤ) (h : xx + yy = 4 * zz) (even : 4 ∣ yy) :
    4 ∣ xx := by
  obtain ⟨u, hu⟩ := even
  exact ⟨zz-u, by omega⟩

/- G126. Clear denominators in the contribution of one curve. -/
theorem contribution (s j w : ℤ) (hs : 1 ≤ s) (hj : 1 ≤ j) (hw : 2 ≤ w) :
    (w-2)*s*j*(s+1) ≤ 2*s^2*(w*j-2) := by
  have ha : 0 ≤ s*(s-1)*j*(w-2) :=
    mul_nonneg (mul_nonneg (mul_nonneg (by omega) (by omega)) (by omega)) (by omega)
  have hb : 0 ≤ s^2*(j-1) := mul_nonneg (sq_nonneg _) (by omega)
  linarith only [ha, hb]

theorem concentration (n J : ℤ) (large : 9*J < 3*J^2) (pos : 1 ≤ J)
    (other : n = 7-J) : n ≤ 3 := by
  have : 4 ≤ J := by
    by_contra h
    have : 0 ≤ J*(3-J) := mul_nonneg (by omega) (by omega)
    linarith
  omega

#print axioms witness
#print axioms clifford
#print axioms budget
#print axioms norm4
#print axioms contribution
#print axioms concentration

end Fibers
