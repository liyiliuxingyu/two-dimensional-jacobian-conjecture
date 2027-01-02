import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Passports

def cost (xs : List ℕ) : ℕ := (xs.map (fun i => i-1)).sum

theorem lengthCost (xs : List ℕ) (hx : ∀ x ∈ xs, 1 ≤ x) :
    xs.length + cost xs = xs.sum := by
  induction xs with
  | nil => simp [cost]
  | cons x xs ih =>
    have h := hx x (by simp)
    have ht := ih (fun y hy => hx y (by simp [hy]))
    simp [cost] at ht ⊢
    omega

theorem noSingles (xs : List ℕ) (hx : ∀ x ∈ xs, 2 ≤ x) :
    2*xs.length ≤ xs.sum ∧ xs.sum ≤ 2*cost xs := by
  induction xs with
  | nil => simp [cost]
  | cons x xs ih =>
    have h := hx x (by simp)
    have ht := ih (fun y hy => hx y (by simp [hy]))
    simp [cost] at ht ⊢
    omega

theorem fitsEverywhere (ds rs : List ℕ) (hd : ∀ x ∈ ds, 2 ≤ x)
    (hr : ∀ x ∈ rs, 2 ≤ x) (h : cost rs+1=ds.length) :
    rs.sum + 2 ≤ ds.sum := by
  have h1 := (noSingles ds hd).1
  have h2 := (noSingles rs hr).2
  omega

theorem atMostOne (xs ys : List ℕ)
    (hx : ∀ x ∈ xs, 2 ≤ x) (hy : ∀ y ∈ ys, 2 ≤ y)
    (he : xs.sum=ys.sum) : xs.sum ≤ cost xs + cost ys := by
  have h1 := (noSingles xs hx).2
  have h2 := (noSingles ys hy).2
  omega

theorem twoValues (a b l : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) :
    let u := l*(b-1)
    let v := l*(a-1)
    let N := 1+2*l*(a-1)*(b-1)
    (a-1)*u+(b-1)*v+1=N ∧ a*u ≤ N ∧ b*v ≤ N := by
  dsimp only
  refine ⟨by ring,?_,?_⟩
  · calc
      _ ≤ 2*(a-1)*(l*(b-1)) := Nat.mul_le_mul_right _ (by omega)
      _ = 2*l*(a-1)*(b-1) := by ring
      _ ≤ _ := by omega
  · calc
      _ ≤ 2*(b-1)*(l*(a-1)) := Nat.mul_le_mul_right _ (by omega)
      _ = 2*l*(a-1)*(b-1) := by ring
      _ ≤ _ := by omega

theorem oneValue (rs : List ℕ) (n : ℕ) (hr : ∀ x ∈ rs, 2 ≤ x)
    (h : cost rs + 1=n) (hc : rs.sum ≤ n) :
    rs.length ≤ 1 := by
  have he := lengthCost rs (fun x hx => Nat.le_trans (by decide) (hr x hx))
  omega

#print axioms lengthCost
#print axioms noSingles
#print axioms fitsEverywhere
#print axioms atMostOne
#print axioms twoValues
#print axioms oneValue

end Passports
