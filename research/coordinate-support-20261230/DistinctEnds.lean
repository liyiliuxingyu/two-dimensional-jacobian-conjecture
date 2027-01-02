import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace DistinctEnds

variable {K : Type*} [Field K]

theorem fixedRatio (t : K) (h : t=t⁻¹) (hn : t≠0) : t=1 ∨ t= -1 := by
  have hh : t*t = 1 := calc
    _ = t*t⁻¹ := congrArg (fun x => t*x) h
    _ = 1 := mul_inv_cancel₀ hn
  have he : (t-1)*(t+1)=0 := by linear_combination hh
  rcases mul_eq_zero.mp he with ha | hb
  · exact Or.inl (sub_eq_zero.mp ha)
  · exact Or.inr (eq_neg_of_add_eq_zero_left hb)

theorem separated (c : ℚ) (hc : c≠0) : -c/c ≠ 1 := by
  intro h
  have := (div_eq_iff hc).mp h
  apply hc
  linarith

theorem homogeneous (d e a b da db t : K) :
    (d*a-t*da)*db-da*(e*b-t*db) = d*a*db-e*b*da := by ring

theorem monomial (d e i j : ℤ) :
    (d-i)*j-i*(e-j)=d*j-e*i := by ring

theorem two (a b r : ℤ) (ha : a ≥ 1) (hb : b ≥ 1)
    (hs : a+b ≤ r) (hr : r-1 ≤ 1) : r=2 ∧ a=1 ∧ b=1 := by omega

theorem firstRoot (u v t p q : K) (ht : t=p) :
    v*(t-p)*(t-q)+u*(t-q)+u*(t-p) = u*(p-q) := by
  rw [ht]
  ring

theorem secondRoot (u v t p q : K) (ht : t=q) :
    v*(t-p)*(t-q)+u*(t-q)+u*(t-p) = u*(q-p) := by
  rw [ht]
  ring

theorem chain (vs vt us ut w : K) (h : vs+vt*w=0) :
    vs*ut-vt*us = -vt*(us+ut*w) := by linear_combination ut*h

theorem transform (x : K) :
    (-x^2)*x-(0:K)*(-x^2) = -x^3 := by ring

theorem pole (d e n m b : ℤ) (hn : d+e=n+2)
    (h : -b-1= -n-3+d-m) : b=e+m := by omega

theorem compare (d n m b c : ℤ) (hb : -b-1= -n-3+d-m)
    (hc : -c-1= -n-3+d-m) : b=c := by omega

theorem different (q p g r : ℤ) (hq : q≥2)
    (hg : g=2*q-1) (hr : p=g*r) (h : r>0) : 2*r < 2*p := by
  nlinarith

#print axioms fixedRatio
#print axioms separated
#print axioms homogeneous
#print axioms monomial
#print axioms two
#print axioms firstRoot
#print axioms secondRoot
#print axioms chain
#print axioms transform
#print axioms pole
#print axioms compare
#print axioms different

end DistinctEnds
