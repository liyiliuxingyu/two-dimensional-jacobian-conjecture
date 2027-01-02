import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp

namespace ShortComplement

theorem positivePairs (a b c d y : ℝ) (ha : 2*b < a)
    (hb : 0 < b) (hc : d < c) (hd : 0 < d)
    (hy : 0 < y) (hu : y ≤ 1) :
    0 < 4*a*y - 6*b*y^2 + 4*c*y^3 - d*y^4 := by
  have h1 : 0 < 4*a - 6*b*y := by nlinarith
  have h2 : 0 < 4*c - d*y := by nlinarith
  have h3 := add_pos (mul_pos h1 hy) (mul_pos h2 (pow_pos hy 3))
  linarith

theorem ratios (n s : ℝ) (hn : 0 < n) (hs : n < s) :
    2*(n/(2*s-n)) < n/(s-n) ∧ 0 < n/(2*s-n) ∧
    n/(4*s-n) < n/(3*s-n) ∧ 0 < n/(4*s-n) := by
  have h1 : 0 < s-n := by linarith
  have h2 : 0 < 2*s-n := by linarith
  have h3 : 0 < 3*s-n := by linarith
  have h4 : 0 < 4*s-n := by linarith
  refine ⟨?_, div_pos hn h2, ?_, div_pos hn h4⟩
  · rw [← mul_div_assoc, div_lt_div_iff₀ h2 h1]
    nlinarith
  · rw [div_lt_div_iff₀ h4 h3]
    nlinarith

theorem fewFibres (n s g z : ℕ) (h : n+s = 5*z+2)
    (hn : g ∣ n) (hs : g ∣ s)
    (h1 : s < n) (h2 : n < 2*s) (h3 : n ≤ 3*g) : False := by
  obtain ⟨a,rfl⟩ := hn
  obtain ⟨b,rfl⟩ := hs
  have hg : 0 < g := Nat.pos_of_mul_pos_right (by omega : 0 < g*a)
  have hab : b < a := lt_of_mul_lt_mul_left' h1
  have hba : a < 2*b := by
    apply lt_of_mul_lt_mul_left' (a := g)
    nlinarith
  have ha : a ≤ 3 := le_of_mul_le_mul_left (by nlinarith : g*a ≤ g*3) hg
  have aa : a = 3 := by omega
  have bb : b = 2 := by omega
  subst a
  subst b
  omega

theorem reducedPowers {K : Type*} [Field K] (x y : K) (a b r t : ℕ)
    (he : a*r = b*t+1) (hx : x ≠ 0)
    (ha : x^a = y^a) (hb : x^b = y^b) : x = y := by
  have h := congrArg (fun z : K => z^r) ha
  change (x^a)^r = (y^a)^r at h
  rw [← pow_mul, ← pow_mul, he, pow_succ, pow_succ, pow_mul, pow_mul,
      ← hb] at h
  exact mul_left_cancel₀ (pow_ne_zero _ (pow_ne_zero _ hx)) h

theorem factorShape {K : Type*} [Field K] (x u v c : K) (s n : ℕ)
    (h : s < n) (h2 : n < 2*s) :
    (1+v*x^s)*(1+u*x^s-c*x^n) =
      1+(u+v)*x^s-c*x^n+x^(n+1)*
        (u*v*x^(2*s-(n+1))-v*c*x^(s+n-(n+1))) := by
  have h3 : n+1 + (2*s-(n+1)) = 2*s := by omega
  have h4 : n+1 + (s+n-(n+1)) = s+n := by omega
  have h5 : x^(n+1)*x^(2*s-(n+1)) = x^s*x^s := by
    rw [← pow_add, h3, two_mul, pow_add]
  have h6 : x^(n+1)*x^(s+n-(n+1)) = x^s*x^n := by
    rw [← pow_add, h4, pow_add]
  linear_combination -u*v*h5 + v*c*h6

#print axioms positivePairs
#print axioms ratios
#print axioms fewFibres
#print axioms reducedPowers
#print axioms factorShape

end ShortComplement
