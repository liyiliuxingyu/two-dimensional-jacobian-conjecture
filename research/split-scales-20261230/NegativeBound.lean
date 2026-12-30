import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace NegativeBound

theorem cap (m e N D : ℤ) (mp : 0 < m)
    (ep : e ≤ 2) (np : 1 ≤ N) (dp : 0 < D)
    (coeff : D*N ≤ m*e) : D ≤ 2*m := by nlinarith

theorem forced (m e N D : ℤ) (mp : 0 < m)
    (ep : e ≤ 2) (np : 1 ≤ N) (dp : m < D)
    (coeff : D*N ≤ m*e) : e=2 ∧ N=1 := by
  have step : N=1 := by
    by_contra! no
    have hi : 2 ≤ N := by omega
    nlinarith
  subst N
  have : 2 ≤ e := by
    by_contra! no
    have low : e ≤ 1 := by omega
    nlinarith
  omega

theorem unit (m e N : ℤ) (mp : 0 < m)
    (ep : e ≤ 2) (np : 1 ≤ N) (coeff : m*N ≤ m*e) :
    (N=1 ∧ e=1) ∨ (N=1 ∧ e=2) ∨ (N=2 ∧ e=2) := by
  have : N ≤ e := by nlinarith
  omega

theorem grouped (count contact deriv : ℤ) (h : count-1 ≤ contact)
    (eq : deriv=count-contact) (high : deriv=2) : False := by omega

theorem remaining (f : ℤ) (pos : 1 ≤ f) :
    14 ≤ 6+9*f ∧ 5 ≤ 2+3*f := by omega

theorem pole_budget (J A B X K : ℤ) (bd : 14 ≤ J) (root : J ≤ A-B)
    (pole : A-B ≤ 2*X) (total : X ≤ K) (ev : 2 ∣ K) :
    7 ≤ X ∧ 8 ≤ K := by omega

#print axioms cap
#print axioms forced
#print axioms unit
#print axioms grouped
#print axioms remaining
#print axioms pole_budget

end NegativeBound
