import Mathlib.Tactic.Linarith
namespace AffineBudget

-- l is the degree of the upper map.  W and E are the two integer sums.
theorem push (n l W E : ℤ) (pos : 1≤l)
    (ineq : l*(W+E) ≤ n*l-1) : W+E ≤ n-1 := by
  by_contra! k
  have a : n≤W+E := by omega
  nlinarith

theorem contact (n W E : ℤ) (bound : W+E ≤ n-1)
    (single : n-W ≤ E) : False := by omega

theorem heavy (n w other E : ℤ) (bound : w+other+E≤n-1)
    (pos : 0≤other) (ep : 0≤E) (cost : other=0 ∨ 2≤other)
    (contact : other=0 → 2*w≤n) (big : n<2*w) : w≤n-3 := by omega

theorem four (W E : ℤ) (low : 2≤W) (bound : W+E≤4-1)
    (ep : 0≤E) (self : 2*W≤4) : W=2 ∧ E≤1 := by omega

theorem tangle (n e d : ℤ) (tiny : n≤5) (large : 3≤e) (pos : 1≤d)
    (self : 2*(e*d)≤n) : False := by nlinarith

theorem coprime_product (e r : ℤ) (ep : 2≤e) (rp : 2≤r)
    (cop : ¬(e=2 ∧ r=2)) : 6≤e*r := by
  have h : 3≤e ∨ 3≤r := by omega
  rcases h with h|h <;> nlinarith

theorem hodge (b x : ℤ) (low : 6≤b) (proj : x+4=b)
    (square : x-2≤0) : b=6 ∧ x=2 := by omega

#print axioms push
#print axioms contact
#print axioms heavy
#print axioms four
#print axioms tangle
#print axioms coprime_product
#print axioms hodge

end AffineBudget
