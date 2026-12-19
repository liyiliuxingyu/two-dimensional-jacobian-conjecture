import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

/- Arithmetic consequences only. The surface, contact and monodromy
   hypotheses are inputs, not axioms or conclusions of this file. -/
namespace Bounds

theorem normalJet (e k : ℕ) (he : 2 ≤ e) (hk : 2*e ≤ k) :
    e+1 ≤ k+1-e ∧ 2 ≤ (e+1)-(e-1) := by omega

theorem lastGap (e r : ℤ) (he : 2 ≤ e) (hr : 2 ≤ r)
    (sep : e ≠ r) : 6 ≤ e*r := by
  rcases lt_or_gt_of_ne sep with h | h
  · have h3 : 3 ≤ r := by omega
    nlinarith
  · have h3 : 3 ≤ e := by omega
    nlinarith

theorem terminal (s d i : ℝ) (hs : 2 ≤ s) (hi : 2 ≤ i)
    (contact : s*i ≤ 2*d) (exc : ¬(s=2 ∧ i=2 ∧ d=2)) :
    s < 2*d-i := by
  by_contra! h
  have h0 : 0 ≤ (s-2)*(i-2) := mul_nonneg (by linarith) (by linarith)
  have hi2 : i = 2 := by nlinarith
  have hs2 : s = 2 := by nlinarith
  exact exc ⟨hs2, hi2, by nlinarith⟩

theorem matched (s d b : ℝ) (hs : 2 ≤ s) (hb : 6 ≤ b)
    (diag : 0 ≤ 4*d-(s+1)*b)
    (det : ((s-1)*b)^2 ≤ (4*d-(s+1)*b)^2) :
    3*s ≤ d ∧ 3*(2*s+1)+3 < 4*d := by
  have hx : (s-1)*b ≤ 4*d-(s+1)*b := by
    by_contra! h
    nlinarith [mul_pos (by linarith : 0 < (s-1)*b-(4*d-(s+1)*b))
      (by linarith : 0 < (s-1)*b+(4*d-(s+1)*b))]
  have hd : 3*s ≤ d := by nlinarith
  exact ⟨hd, by linarith⟩

theorem self (s d b i u : ℝ) (hs : 2 ≤ s) (hi : 2 ≤ i)
    (hb : 6 ≤ b) (hdiag : 0 ≤ u)
    (hdet : ((s-1)*i)^2 ≤ (4*d-(s+1)*b)*u) :
    3*(2*s+1)+3 < 4*d := by
  have pos : 0 < (s-1)*i := mul_pos (by linarith) (by linarith)
  have p : 0 < 4*d-(s+1)*b := by
    by_contra! h
    linarith [mul_nonpos_of_nonpos_of_nonneg h hdiag, mul_pos pos pos]
  nlinarith

#print axioms normalJet
#print axioms lastGap
#print axioms terminal
#print axioms matched
#print axioms self
theorem largeIntersection (s X I : ℝ) (hs : 2 ≤ s) (hi : 4 ≤ I)
    (hd : 6*(s+1) ≤ X)
    (det : ((s-1)*I)^2 ≤ (X-6*(s+1))*X) : 8*s < X := by
  by_contra! hx
  have h₁ : (X-6*(s+1))*X ≤ (2*s-6)*(8*s) :=
    mul_le_mul (by linarith) hx (by linarith) (by linarith)
  have h₂ : 4*(s-1) ≤ (s-1)*I := by nlinarith
  have h₃ : (4*(s-1))^2 ≤ ((s-1)*I)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h₂) (show 0 ≤ (s-1)*I+4*(s-1) by linarith)]
  nlinarith

theorem oneTied (s X n I : ℝ) (hs : 2 ≤ s) (hi : 2 ≤ I)
    (hn : 2 ≤ n) (hni : 6 ≤ n*I)
    (hp : 0 ≤ X-(s+1)*I-2*(n-1)*(I-1))
    (hd : 0 ≤ X-(s+1)*(n*I))
    (det : n*I^2*(s-1)^2 ≤ (X-(s+1)*(n*I))*(X-(s+1)*I-2*(n-1)*(I-1))) :
    8*s < X := by
  by_contra! hx
  have h₁ : X-(s+1)*(n*I) ≤ 2*s-6 := by
    nlinarith [mul_nonneg (show 0 ≤ s+1 by linarith) (sub_nonneg.mpr hni)]
  have h₂ : X-(s+1)*I-2*(n-1)*(I-1) ≤ 6*s-4 := by nlinarith
  have h₃ := mul_le_mul h₁ h₂ hp (show 0 ≤ 2*s-6 by linarith)
  have h₄ : 12 ≤ n*I^2 := by nlinarith [mul_le_mul hni hi (by norm_num) (by linarith)]
  have h₅ := mul_le_mul_of_nonneg_right h₄ (sq_nonneg (s-1))
  nlinarith

#print axioms largeIntersection
#print axioms oneTied
end Bounds
