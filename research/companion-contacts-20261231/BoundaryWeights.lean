import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int

namespace BoundaryWeights

theorem unramified {e w : ℤ} (he : 1 ≤ e)
    (h : e*w+e-1=0) : e=1 ∧ w=0 := by
  have hw : 0 ≤ w := by
    by_contra! hneg
    have hw1 : w ≤ -1 := by omega
    nlinarith
  have hem : 0 ≤ e*w := by nlinarith
  have he1 : e=1 := by omega
  subst e
  omega

theorem totalAtMost {d m : ℤ} {a : ℚ}
    (h : d=2-m)
    (hne : 0 < (d : ℚ)+a)
    (hcoef : 2*a ≤ (m : ℚ)) :
    m ≤ 3 := by
  have h1 : (d : ℚ)=2-(m : ℚ) := by exact_mod_cast h
  have h2 : (m : ℚ)<4 := by linarith
  have h3 : m<4 := by exact_mod_cast h2
  omega

theorem totalExact {d m : ℤ} (h : d=2-m)
    (hu : m ≤ 3) (hneg : d < 0) :
    m=3 ∧ d= -1 := by omega

theorem squareBound {a g r : ℚ} (h : 2*a+g=3)
    (hpos : 0 < -1+a) (hg : 0 ≤ g)
    (hh : (-1+a)*r ≤ 1) :
    0 ≤ g ∧ g < 1 ∧ (1-g)*r ≤ 2 := by
  refine ⟨hg, by linarith, ?_⟩
  have hr := congrArg (fun t : ℚ => t*r) h
  linarith

theorem isolatedVertex {b n : ℤ}
    (h : b*1=b-2+2*1+n) : n=0 := by omega

theorem oneVertex {m b : ℤ} (hb : 2 ≤ b)
    (h : b*m=b-2+2) : m=1 := by
  have h1 : b*(m-1)=0 := by linarith
  have h2 := (mul_eq_zero.mp h1).resolve_left (by omega)
  omega

theorem threeShapes {a b c : ℤ} (ha : 1 ≤ a) (hb : a ≤ b) (hc : b ≤ c)
    (h : a+b+c=3) : a=1 ∧ b=1 ∧ c=1 := by omega

#print axioms unramified
#print axioms totalAtMost
#print axioms totalExact
#print axioms squareBound
#print axioms isolatedVertex
#print axioms oneVertex
#print axioms threeShapes

end BoundaryWeights
