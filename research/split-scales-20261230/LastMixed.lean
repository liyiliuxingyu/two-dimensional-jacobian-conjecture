import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace LastMixed

theorem balance (s a W cost : ℤ) (aw : a ≤ s) (big : 3 < W)
    (loss : 0 < cost) (eq : (s-a)*W=3-cost) :
    s=a ∧ cost=3 := by
  have same : s=a := by
    by_contra! no
    have lo : 1 ≤ s-a := by omega
    nlinarith
  subst s
  exact ⟨rfl, by linarith⟩

theorem positive_zero (a f j : ℤ) (eq : a*(j-3*f)=3) :
    a*(2*j-3*f)=3*(2+a*f) := by nlinarith

theorem partition (a h : ℤ) (ap : 1 ≤ a) (hp : 1 ≤ h) (eq : a*h=3) :
    (a=1 ∧ h=3) ∨ (a=3 ∧ h=1) := by
  by_cases aa : a=1
  · subst a
    exact Or.inl ⟨rfl, by linarith⟩
  have a2 : 2 ≤ a := by omega
  have hh : h=1 := by
    by_contra! no
    have h2 : 2 ≤ h := by omega
    nlinarith
  subst h
  exact Or.inr ⟨by linarith, rfl⟩

theorem zero_present (a f h : ℤ) (ap : 1 ≤ a) (fp : 1 ≤ f)
    (hp : 1 ≤ h) (eq : ((a-1)*f+1)*h=3) :
    (a=1 ∧ h=3) ∨ (a=3 ∧ f=1 ∧ h=1) ∨ (a=2 ∧ f=2 ∧ h=1) := by
  rcases partition ((a-1)*f+1) h (by nlinarith) hp eq with v | v
  · left
    exact ⟨by nlinarith [v.1], v.2⟩
  right
  by_cases ff : f=1
  · subst f
    exact Or.inl ⟨by linarith [v.1], rfl, v.2⟩
  have f2 : 2 ≤ f := by omega
  have aa : a=2 := by
    have ne : a≠1 := by intro ae; subst a; linarith [v.1]
    have lo : 2 ≤ a := by omega
    nlinarith [v.1]
  subst a
  exact Or.inr ⟨rfl, by linarith [v.1], v.2⟩

theorem empty_zero (a f j h : ℤ) (ap : 2 ≤ a)
    (jp : 4 ≤ j) (hp : 1 ≤ h) (eq : (a-1)*(j-3)+h=3)
    (t : f*h=2*j-3) :
    (a=2 ∧ j=5 ∧ f=7) ∨ (a=3 ∧ j=4 ∧ f=5) := by
  have h2 : h ≤ 2 := by nlinarith
  have hh : h=1 := by
    by_contra! no
    have he : h=2 := by omega
    subst h
    omega
  subst h
  by_cases two : a=2
  · subst a
    left
    exact ⟨rfl, by linarith, by linarith⟩
  have a3 : 3 ≤ a := by omega
  have je : j=4 := by nlinarith
  subst j
  exact Or.inr ⟨by linarith, rfl, by linarith⟩

#print axioms balance
#print axioms positive_zero
#print axioms partition
#print axioms zero_present
#print axioms empty_zero

end LastMixed
