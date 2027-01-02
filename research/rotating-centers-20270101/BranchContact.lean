import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace BranchContact

theorem smoothImage (lead hx hy unit f g : ℚ)
    (he : lead*(f*hx+g*hy)=unit) (hu : unit ≠ 0) :
    hx ≠ 0 ∨ hy ≠ 0 := by
  by_contra! h
  rw [h.1,h.2,mul_zero,mul_zero,add_zero,mul_zero] at he
  exact hu he.symm

theorem contacts (d n l : ℤ) :
    l*((d-1)*(n-1)-1)+1 = l*(d*n-d-n)+1 := by ring

theorem coprimeSum (a d n l h t : ℚ)
    (ha : a=l*d*t) (hh : h=t*(l*(d+n)-1)) :
    a*n-h=t*(l*(d*n-d-n)+1) := by rw [ha,hh];ring

theorem orbitIdentity (a b d n h l k : ℤ)
    (hh : k=d*l + n*l-h*b) (hl : l*d=b*a) :
    d*k=b*(a*(d+n)-d*h) := by
  rw [hh]; linear_combination (d+n)*hl

theorem coprimeStep (h d : ℕ) (hd : 2 ≤ d) :
    Nat.Coprime d ((h-1)*d+1) := by
  have he : ((h-1)*d+1) % d = 1 := by
    rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (by omega)]
  change Nat.gcd d _ = 1
  rw [Nat.gcd_rec, he, Nat.gcd_one_left]

theorem transverse (h d n : ℤ) (hn : n=(h-1)*d+1) :
    (d-1)*(n-1) = d*((d-1)*(h-1)) ∧ n-h=(d-1)*(h-1) := by
  rw [hn]
  constructor <;> ring

theorem lowerDegree (d n : ℕ) (hd : 2 ≤ d) (hn : 2 ≤ n)
    (hne : d ≠ n) : d+n < d*n := by
  rcases lt_or_gt_of_ne hne with h | h
  · nlinarith
  · nlinarith

#print axioms smoothImage
#print axioms contacts
#print axioms coprimeSum
#print axioms orbitIdentity
#print axioms coprimeStep
#print axioms transverse
#print axioms lowerDegree

end BranchContact
