import Mathlib.Data.Finset.Card
import Mathlib.Logic.Function.Iterate

namespace DescendOrbit

variable {α β : Type*} (p : α → β) (σ : α → α) (τ : β → β)

theorem projectIter (h : ∀ x, p (σ x) = τ (p x)) (r : ℕ) (x : α) :
    p ((σ^[r]) x) = (τ^[r]) (p x) := by
  induction r with
  | zero => rfl
  | succ r ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', h, ih]

theorem commuteIter (θ : α → α) (h : ∀ x, θ (σ x) = σ (θ x)) (r : ℕ) (x : α) :
    θ ((σ^[r]) x) = (σ^[r]) (θ x) :=
  projectIter θ σ σ h r x

theorem projectionPower (S : Set α) (a θ : α → α) (b ψ : β → β) (x : α)
    (ht : ∀ y ∈ S, ∃ n : ℕ, (a^[n]) x = y)
    (hc : ∀ y, θ (a y) = a (θ y))
    (ha : ∀ y ∈ S, ∀ k : ℕ, p ((a^[k]) y) = (b^[k]) (p y))
    (he : ∀ y, p (θ y) = ψ (p y)) (hy : θ x ∈ S) :
    ∃ r : ℕ, ∀ z ∈ p '' S, ψ z = (b^[r]) z := by
  obtain ⟨r,hr⟩ := ht _ hy
  refine ⟨r,?_⟩
  rintro _ ⟨y,hs,rfl⟩
  rw [← he, ← ha y hs]
  apply congrArg p
  obtain ⟨k,rfl⟩ := ht y hs
  rw [commuteIter a θ hc, ← hr, ← Function.iterate_add_apply,
      ← Function.iterate_add_apply, Nat.add_comm]

theorem downstairs (b ψ : β ≃ β) (r : ℕ) (T : Set β)
    (hT : ∀ y, y ∈ T ↔ b y ≠ y) (h : ∀ y ∈ T, ψ y = (b^[r]) y)
    (hout : ∀ y ∉ T, ψ y ∉ T) : ∀ y, b (ψ y) = ψ (b y) := by
  intro y
  by_cases hy : y ∈ T
  · have hy' : b y ∈ T := by
      rw [hT, ne_eq, b.injective.eq_iff]
      exact (hT y).mp hy
    rw [h _ hy, h _ hy']
    exact (Function.iterate_succ_apply' (⇑b) r y).symm.trans (Function.iterate_succ_apply (⇑b) r y)
  · have hn : b y = y := by simpa [hT y] using hy
    have hm : b (ψ y) = ψ y := by simpa [hT (ψ y)] using hout y hy
    rw [hn,hm]

theorem liftMotion (h : ∀ x, p (σ x) = τ (p x)) (x : α) (hy : τ (p x) ≠ p x) :
    σ x ≠ x := by
  intro hx
  exact hy ((h x).symm.trans (congrArg p hx))

theorem noEmpty {I : Type*} (S T : Set I) (R : I → I → Prop) (keep : S ⊆ T)
    (witness : ∀ x ∈ S, ∃ y ∈ S, R x y) :
    S ⊆ {x ∈ T | ∃ y ∈ T, R x y} := by
  intro x hx
  obtain ⟨y,hy,h⟩ := witness x hx
  exact ⟨keep hx,y,keep hy,h⟩

#print axioms projectIter
#print axioms commuteIter
#print axioms projectionPower
#print axioms downstairs
#print axioms liftMotion
#print axioms noEmpty

end DescendOrbit
