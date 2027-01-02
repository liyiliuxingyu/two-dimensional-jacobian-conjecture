import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SheetBounds

theorem diagonalCorrection (B E H : ℚ)
    (hB : 1<B) (hE : 1<E) (hH : 0<H) :
    1/(E-1)-1/B-(1/((E-1)*H)-(1/H-1/B)/(B-1)) =
      (1-1/H)*(1/(E-1)-1/(B-1)) := by
  have h₁ : 0<B-1 := by linarith
  have h₂ : 0<E-1 := by linarith
  have h₃ : 0<B := by linarith
  field_simp
  ring

theorem reciprocalStep (H P B t d e : ℚ)
    (hH : 0<H) (hP : 0<P) (hB : 0<B)
    (h₁ : B=H*(1+t*d)) (h₂ : B=P*(1+t*e)) :
    t*(d-e)/B=1/H-1/P := by
  field_simp
  nlinarith [congrArg (fun x : ℚ => x*P) h₁, congrArg (fun x : ℚ => x*H) h₂]

theorem dividedWeights (B E δ : ℚ) :
    (E-1)*(B-δ)-(δ-1)*(B-δ)-(E-δ)^2=(E-δ)*(B-E) := by
  ring

theorem oneNode (H D t : ℚ) :
    (H*(D+1)-1)*(H*(1+t*D)-H) +
      t*D*(H*(D+1)-H)*(H*(1+t*D)-H*(D+1)) =
      (H*(D+1)-1+H*D^2*(t-1))*(H*(1+t*D)-H) := by
  ring

theorem highIndex (a m : ℚ) (ha : 1 ≤ a) (hm : 4 ≤ m)
    (hb : 2*a^2 < (m-1)*(m-2)) : a+2<m := by
  by_contra! h
  have h₁ := mul_le_mul (show m-1≤a+1 by linarith)
    (show m-2≤a by linarith) (by linarith) (by linarith)
  nlinarith

theorem doubleIndex (a m t : ℚ) (hm : 4 ≤ m)
    (ht : 1≤t) (hu : t≤a)
    (hb : (t+1)*a^2 ≤ (m-1)*((m-2)*t-2)) : a+2<m := by
  by_contra! h
  have h₁ : 0≤(m-2)*t-2 := by nlinarith
  have h₂ := mul_le_mul (show m-1≤a+1 by linarith)
    (show (m-2)*t-2≤a*t-2 by nlinarith) h₁ (by linarith)
  nlinarith [mul_nonneg (show 0≤a by linarith) (sub_nonneg.mpr hu)]

theorem allUsed (a h : ℚ) :
    (a+h-1)*((a+h-2)*a-2*h)-(a+h)*a^2 =
    (h-3)*a^2+(h^2-5*h+2)*a-2*h*(h-1) := by ring

theorem needFour (a h : ℚ) (ha : 1≤a) (hh : 1≤h)
    (hu : (a+h)*a^2 ≤ (a+h-1)*((a+h-2)*a-2*h)) : 3<h := by
  by_contra! h₀
  have h₁ : h^2-5*h+2≤-2 := by nlinarith
  have h₂ := mul_le_mul_of_nonneg_right h₁ (show 0≤a by linarith)
  have h₃ := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h₀) (sq_nonneg a)
  nlinarith [allUsed a h]

theorem residualCost (R c T : ℚ) (hT : 42≤T) (hR : c-1≤R)
    (hc : 3≤c) (hs : (R-1)*T≤2*c^2) : T<2*c+5 := by
  have h₀ : (c-2)*T≤2*c^2 := by
    nlinarith [mul_le_mul_of_nonneg_right hR (show 0≤T by linarith)]
  have h₁ : 42*(c-2)≤2*c^2 := by
    nlinarith [mul_le_mul_of_nonneg_right hT (show 0≤c-2 by linarith)]
  have h₂ : 15≤c := by
    by_contra! h
    nlinarith
  by_contra! h
  nlinarith [mul_le_mul_of_nonneg_right h (show 0≤c-2 by linarith)]

#print axioms diagonalCorrection
#print axioms reciprocalStep
#print axioms dividedWeights
#print axioms oneNode
#print axioms highIndex
#print axioms doubleIndex
#print axioms allUsed
#print axioms needFour
#print axioms residualCost

end SheetBounds
