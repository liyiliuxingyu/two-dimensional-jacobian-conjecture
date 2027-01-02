import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Linarith

namespace CycleSplit

variable {α : Type*} (a σ b : α ≃ α) (S T : Finset α)

theorem keepSupport (hS : ∀ x, x ∈ S ↔ a x ≠ x) (hc : ∀ x, a (σ x) = σ (a x))
    (x : α) : σ x ∈ S ↔ x ∈ S := by
  rw [hS, hS, hc, ne_eq, ne_eq, σ.injective.eq_iff]

theorem keepOwn (hS : ∀ x, x ∈ S ↔ a x ≠ x) (x : α) : a x ∈ S ↔ x ∈ S := by
  exact keepSupport a a S hS (fun _ => rfl) x

theorem supports (hS : ∀ x, x ∈ S ↔ a x ≠ x) (hc : ∀ x, a (σ x) = σ (a x))
    (hT : ∀ x ∈ T, ∀ y ∈ T, ∃ k : ℕ, (σ^[k]) x = y)
    (card : S.card = T.card) : T = S ∨ Disjoint S T := by
  by_cases h : Disjoint S T
  · exact Or.inr h
  left
  obtain ⟨x,hx,ht⟩ := Finset.not_disjoint_iff.mp h
  have iter : ∀ k : ℕ, (σ^[k]) x ∈ S := by
    intro k
    induction k with
    | zero => exact hx
    | succ k ih =>
      rw [Function.iterate_succ_apply']
      exact (keepSupport a σ S hS hc _).mpr ih
  apply Finset.eq_of_subset_of_card_le _ card.le
  intro y hy
  obtain ⟨k,rfl⟩ := hT x ht y hy
  exact iter k

theorem markedCommute (hS : ∀ x, x ∈ S ↔ a x ≠ x) (hc : ∀ x, a (σ x) = σ (a x))
    (hT : ∀ x ∈ T, ∀ y ∈ T, ∃ k : ℕ, (σ^[k]) x = y)
    (card : S.card = T.card) (onT : ∀ x ∈ T, b x = σ x)
    (offT : ∀ x ∉ T, b x = x) : ∀ x, a (b x) = b (a x) := by
  intro x
  rcases supports a σ S T hS hc hT card with he|hd
  · subst T
    by_cases hx : x ∈ S
    · rw [onT x hx, onT (a x) ((keepOwn a S hS x).mpr hx), hc]
    · rw [offT x hx, offT (a x) (mt (keepOwn a S hS x).mp hx)]
  · by_cases hx : x ∈ S
    · rw [offT x (Finset.disjoint_left.mp hd hx),
          offT (a x) (Finset.disjoint_left.mp hd ((keepOwn a S hS x).mpr hx))]
    · have hb : b x ∉ S := by
        by_cases ht : x ∈ T
        · rw [onT x ht]
          exact mt (keepSupport a σ S hS hc x).mp hx
        · rw [offT x ht]
          exact hx
      have hf : a x = x := by simpa [hS x] using hx
      have hf' : a (b x) = b x := by simpa [hS (b x)] using hb
      rw [hf, hf']

theorem correction {H : Type*} [Group H] (x y c d : H) (hc : c * y = y * c) :
    (x * c) * (y * d) = (x * y) * (c * d) := by
  rw [← mul_assoc, mul_assoc x c, hc, ← mul_assoc, mul_assoc]

theorem packet {H : Type*} [Group H] (x c : H) (h : c * x = x * c) :
    x * c⁻¹ * c = x ∧ c * (x * c⁻¹) = x := by
  rw [mul_assoc, inv_mul_cancel, mul_one, ← mul_assoc, h, mul_assoc,
      mul_inv_cancel, mul_one]
  exact ⟨rfl,rfl⟩

theorem budget (total diag mixed : ℚ) (h0 : total = diag+mixed)
    (h1 : mixed ≤ total) : 0 ≤ diag := by linarith

#print axioms keepSupport
#print axioms keepOwn
#print axioms supports
#print axioms markedCommute
#print axioms correction
#print axioms packet
#print axioms budget

end CycleSplit
