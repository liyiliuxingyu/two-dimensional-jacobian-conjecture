import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace TwoCharts

theorem long_turn (g M W : ℤ) (lower : 3 ≤ g) (pos : 0 < M)
    (mass : 2*M ≤ g+1) (weight : g*W=M+2) : W=1 := by
  have a : 0 < g*W := by omega
  have b : g*W < 2*g := by omega
  have c : W > 0 := by by_contra! neg; nlinarith
  have d : W < 2 := by by_contra! more; nlinarith
  omega

theorem cross (S u x y : ℤ) (sp : 2 ≤ S) (small : u ≤ S)
    (delta : 0 ≤ y) (slope : (S-1)*x ≤ (u-1)*y) :
    x ≤ y := by
  by_contra! h
  nlinarith

theorem at_least_three (p q u v z g r : ℤ) (qp : 3 ≤ q)
    (up : 1 ≤ u) (zp : 1 ≤ z)
    (ui : g ≤ q*u) (vj : (q-1)*v ≤ r)
    (sep : z*r < g) (cap : q*u ≤ p+1) :
    u+z*v ≤ p+q := by
  have a : (q-1)*(z*v) < q*u := by
    have : z*((q-1)*v) ≤ z*r := by nlinarith
    nlinarith
  have b : 2*(z*v) < 3*u := by
    by_contra! h
    have : (q-1)*(3*u) ≤ (q-1)*(2*(z*v)) := by nlinarith
    nlinarith
  nlinarith

theorem half (p u z k r g : ℤ) (pp : 0 < p) (up : 2*u ≤ p+1)
    (kp : 0 < k) (rp : 0 < r)
    (slope : (z*(p+1)+k*(p+2-u))*r ≤ g*(p+1)) :
    (2*z+k)*r ≤ 2*g := by
  have h : k*(p+1) ≤ 2*k*(p+2-u) := by nlinarith
  have h' : k*(p+1)*r ≤ 2*k*(p+2-u)*r := by nlinarith
  have ans : ((2*z+k)*r)*(p+1) ≤ 2*g*(p+1) := by nlinarith
  by_contra! bad
  nlinarith

theorem both_short (p g r z k u v : ℤ)
    (pz : 1 ≤ z) (pk : 1 ≤ k) (rg : 3 ≤ r)
    (congr : g ≤ 2*z+3*k) (cap : g ≤ p)
    (half_sep : (2*z+k)*r ≤ 2*g)
    (left : 2*u ≤ p+1) (right : 2*v=r+1) : u+z*v ≤ p+2 := by
  have a : 2*z ≤ 3*k := by nlinarith
  have b : 2*z ≤ r*k := by nlinarith
  have c : 2*z*v ≤ g := by nlinarith
  nlinarith

theorem one_full (p g r z u v : ℤ) (pz : 1 ≤ z)
    (sep : z*r < g) (cap : g ≤ p) (left : 2*u ≤ p+1)
    (right : v ≤ r) (full : (g=2 ∧ u=1) ∨ (r=2 ∧ v=1)) :
    u+z*v ≤ p+2 := by
  rcases full with ⟨hg, hu⟩ | ⟨hr, hv⟩
  · nlinarith
  · nlinarith

theorem last_endpoint (S E u f z v : ℤ) (ep : 0 < E)
    (fp : 0 < f) (cost : u+z*v ≤ S) :
    f*E+u*(f*E)+f*v*(z*E) ≤ (S+1)*f*E := by
  have a : 0 ≤ f*E := by nlinarith
  have : (u+z*v)*(f*E) ≤ S*(f*E) := by nlinarith
  nlinarith

#print axioms long_turn
#print axioms cross
#print axioms at_least_three
#print axioms half
#print axioms both_short
#print axioms one_full
#print axioms last_endpoint

end TwoCharts
