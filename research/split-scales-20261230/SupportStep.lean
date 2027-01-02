import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace SupportStep

theorem spare (n total fixed active : ℤ)
    (all : total = n) (cut : total - fixed = 3)
    (separate : fixed + active ≤ n) : active ≤ 3 := by omega

theorem mixed (m b R j W : ℤ) (hp : 1 ≤ j) (bp : 1 ≤ b)
    (pos : W < j*m) (neg : j*b < W) (cap : R ≤ 3) :
    2 ≤ m ∧ 2*R ≤ 3*m := by
  have big : b < m := by
    by_contra! bad
    nlinarith
  omega

theorem single (s f g : ℤ) (sp : 1 ≤ s) (fp : 2 ≤ f) (gp : 1 ≤ g)
    (cap : ((s-1)*f+1)*g ≤ 3) :
    s=1 ∨ (s=2 ∧ f=2 ∧ g=1) := by
  have k : 0 ≤ (s-1)*f := by nlinarith
  have h : (s-1)*f+1 ≤ 3 := by nlinarith
  by_cases one : s=1
  · exact Or.inl one
  have s2 : 2 ≤ s := by omega
  have eq : s=2 := by nlinarith
  subst s
  have ef : f=2 := by linarith
  subst f
  exact Or.inr ⟨rfl, rfl, by linarith⟩

theorem preserve (m R M J f : ℤ) (fp : 2 ≤ f)
    (mass : M = f*m) (height : J = f*R)
    (allowed : R=3*m ∨ R=2*m) : J=3*M ∨ J=2*M := by
  rcases allowed with e | e
  · left
    nlinarith
  · right
    nlinarith

theorem special (m R M J j : ℤ) (mass : M = 2*m)
    (height : J=4) (rate : R=3) (odd : j*m=5)
    (allowed : R=3*m ∨ R=2*m ∨ 2*R=3*m) : J=2*M := by
  have one : m=1 := by
    by_contra! neg
    have two : m=2 := by omega
    rw [two] at odd
    omega
  omega

theorem third (m R : ℤ) (rp : 0 < R) (rate : 2*R=3*m)
    (cap : R ≤ 3) : m=2 ∧ R=3 := by omega

#print axioms spare
#print axioms mixed
#print axioms single
#print axioms preserve
#print axioms special
#print axioms third

end SupportStep
