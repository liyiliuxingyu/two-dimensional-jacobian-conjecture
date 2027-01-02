import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace PolarGrowth

theorem twoFibers {d a b : ℤ}
    (ha : d ≤ 2*a) (hb : d ≤ 2*b) (h : a+b ≤ d-1) : False := by
  omega

theorem degreeBound {m n b B gap : ℤ}
    (hm : 0 < m) (hn : 0 < n) (hb : 0 < b) (hg : 0 < gap)
    (hd : n ∣ m) (h : b + m*gap ≤ B) : n ≤ B-1 := by
  obtain ⟨k,hk⟩ := hd
  have ht : 1 ≤ k := by
    by_contra! he
    have : k ≤ 0 := by omega
    nlinarith
  have ht2 : n ≤ m := by nlinarith
  nlinarith [show 1 ≤ gap by omega]

theorem complement (a s e : ℚ) (he : s*e=1) :
    a-2*s+s^2*e = a-s := by
  linear_combination s*he

theorem negativeSquare (p s e : ℚ)
    (hex : e=s-2*p+p) (he : e ≤ 0) :
    s ≤ p ∧ (s=p ↔ e=0) := by
  constructor
  · linarith
  constructor <;> intro h <;> linarith

theorem rankOne {u n : ℤ} (hu : 0 ≤ u) (hn : 1 < n)
    (he : 2 = n*(1+u)) : n=2 ∧ u=0 := by
  have h2 : 2 ≤ n := by omega
  have h3 : n ≤ 2 := by nlinarith
  constructor
  · omega
  · nlinarith

theorem squareLoss {n r c h z : ℤ} (hc : 0 < c)
    (hz : 2*z=c*h) (hv : c*(n-2*r)=2*z^2) :
    2*(n-2*r)=c*h^2 := by
  apply mul_left_cancel₀ (show c ≠ 0 by omega)
  linear_combination 2*hv+(2*z+c*h)*hz

theorem equalOrbit {a r delta : ℚ}
    (he : delta = -(r-2*a+r)) :
    a = r ↔ delta=0 := by
  constructor <;> intro h <;> linarith

#print axioms twoFibers
#print axioms degreeBound
#print axioms complement
#print axioms negativeSquare
#print axioms rankOne
#print axioms squareLoss
#print axioms equalOrbit

end PolarGrowth
