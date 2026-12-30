import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace TerminalWindow

theorem radial (p q d r n : ℤ)
    (positive : 0 < p) (minOrbit : p ≤ d)
    (length : 1 ≤ r) (cap : r*d ≤ n)
    (small : n < 2*p) (ratio : q < p) :
    r=1 ∧ d<2*p ∧ q<n := by
  have one : r=1 := by
    by_contra! bad
    have : 2 ≤ r := by omega
    nlinarith
  subst r
  omega

theorem mass (p q M g : ℤ) (q2 : 2 ≤ q) (mp : 1 ≤ M)
    (divisor : g ≤ p) (cap : q*M ≤ 2*g) :
    M+1 ≤ p+q := by nlinarith

theorem gap (S M g j f W k : ℤ)
    (mp : 1 ≤ M) (gp : 0 < g) (fp : 0 < f)
    (small : M+1 ≤ S) (kp : 0 < k) (kf : k < f)
    (balance : g*W=M*k+f) (width : g*j=f*S+k) :
    W < j := by
  have lo : M*k < M*f := by nlinarith
  have hi : M*f+f ≤ f*S := by nlinarith
  have : g*W < g*j := by linarith
  nlinarith

theorem side (j W m : ℤ) (jp : 0 < j) (mp : 1 ≤ m)
    (bound : W < j) : 0 < j*m-W := by nlinarith

theorem low_degree (n p k : ℤ) (pp : 0 < p)
    (small : n < 2*p) (pos : 0 < k) (pole : k*p ≤ n) :
    k=1 := by
  by_contra! bad
  have : 2 ≤ k := by omega
  nlinarith

theorem saturation (e r p n a b : ℤ) (pp : 0 < p)
    (deg : n=2*p) (split : e+r=n) (first : p*a ≤ e)
    (second : p*b ≤ r) (large : 2 ≤ a+b) :
    e=p*a ∧ r=p*b ∧ a+b=2 := by
  have : p*(a+b) ≤ 2*p := by nlinarith
  have ab : a+b=2 := by nlinarith
  constructor
  · nlinarith
  exact ⟨by nlinarith, ab⟩

#print axioms radial
#print axioms mass
#print axioms gap
#print axioms side
#print axioms low_degree
#print axioms saturation

end TerminalWindow
