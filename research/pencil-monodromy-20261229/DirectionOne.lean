import Mathlib.Tactic.Linarith
namespace DirectionOne

-- Let a count ordinary preimages of the repeated value, b all others.
theorem pair_large (D a b : ℤ) (count : a+b=D-1)
    (small : 4*a ≤ D-4) (rest : 4*b < 3*D) : False := by
  omega

theorem pair_23 (D a b e t : ℤ) (count : a+b=D-1) (small : 7*a ≤ D-4)
    (rest : 6*b ≤ 5*D-2) (lb : 7≤e*t) (sum : e+t≤D)
    (ep : 1≤e) (tp : 1≤t) : False := by
  have hp : 0 ≤ e+t := by omega
  have hd : e+t≤4 := by omega
  nlinarith [sq_nonneg (e-t)]

theorem triple (D a b e t r : ℤ) (count : a+b=D-1) (ap : 0≤a)
    (small : r*a ≤ D-6) (rest : 6*b ≤ 5*D) (rmin : 6≤r)
    (strict : 6*b=5*D → 6<r) (upper : r≤e*t)
    (sum : e+t+1≤D) (ep : 1≤e) (tp : 1≤t) : False := by
  have h6 : 6*a≤D-6 := by nlinarith
  have r7 : 7≤r := strict (by omega)
  have h7 : 7*a≤D-6 := by nlinarith
  have hd : e+t≤5 := by omega
  have hp : 0≤e+t := by omega
  nlinarith [sq_nonneg (e-t)]

theorem linear (D A B : ℤ) (dp : 1≤D) (pos : 0<A)
    (ineq : D*A≤B) (distinct : B≤A) : D=1 := by
  by_contra! h
  have d : 2≤D := by omega
  nlinarith

#print axioms pair_large
#print axioms pair_23
#print axioms triple
#print axioms linear

end DirectionOne
