import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Arithmetic consequences only. Analytic inputs are explicit hypotheses. -/
namespace JCSlices

theorem childStep (T D η s r c b : ℚ)
    (h : D*r = T*c) (h' : (D-(s-1)*η)*r = (T+s*η)*b) :
    η*(s*(r+b)-r) = T*(c-b) := by
  linarith only [h,h']

theorem strictDrop (T η s r c b : ℚ) (ht : 0 < T) (hl : 0 < η)
    (hs : 2 ≤ s) (hr : 0 < r) (hb : 0 < b)
    (h : η*(s*(r+b)-r) = T*(c-b)) : b < c := by
  have hp : 0 < s*(r+b)-r := by nlinarith
  have hprod := mul_pos hl hp
  by_contra! hbc
  have hn := mul_nonpos_of_nonneg_of_nonpos ht.le (sub_nonpos.mpr hbc)
  linarith

-- C12, one Puiseux root. Sum these inequalities over the M roots.
theorem lastSplit (M r b e d τ : ℚ) (hb : 0 < b)
    (h : (e-d)*r = (d+τ)*b) (hmin : τ ≤ d) (hmax : d ≤ (M-1)*τ) :
    e*M*b ≤ (e-d)*((r+b)*M-r) ∧ (e-d)*(r+2*b) ≤ 2*e*b := by
  have heq := congrArg (fun x : ℚ => x * (M-1)) h
  constructor
  · linarith only [heq, mul_le_mul_of_nonneg_left hmax hb.le]
  · linarith only [h, mul_le_mul_of_nonneg_left hmin hb.le]

-- C13, a nonterminal invariant cluster. All variables are integral.
theorem reverseStep (s t r c A h : ℤ) (ht : 1 < t) (hs : t < s)
    (hr : 0 < r) (hc : 0 < c) (hA : 0 < A) (hh : 0 < h)
    (hrel : (s-t)*A = h*(s*(r+c)-r)) :
    0 < A-(r+c)*h ∧ s ≤ A*t := by
  have hL : 0 < s*(r+c)-r := by nlinarith
  have hK : 0 < t*(r+c)-r := by nlinarith
  have hid : (A-(r+c)*h)*(s*(r+c)-r) = A*(t*(r+c)-r) := by
    have hmul := congrArg (fun x : ℤ => x * (r+c)) hrel
    linarith only [hmul]
  have hpos : 0 < A-(r+c)*h := by
    by_contra! hneg
    have := mul_nonpos_of_nonpos_of_nonneg hneg hL.le
    linarith only [this,hid,mul_pos hA hK]
  have hint : 1 ≤ A-(r+c)*h := by omega
  refine ⟨hpos, ?_⟩
  linarith only [mul_le_mul_of_nonneg_left hint (show 0 ≤ s by omega), hrel, mul_pos hr hh]

#print axioms childStep
#print axioms strictDrop
#print axioms lastSplit
#print axioms reverseStep
end JCSlices
