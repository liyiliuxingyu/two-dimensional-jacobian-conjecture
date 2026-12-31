import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace MiddleRoot

variable {α : Type*}

theorem central (E K : α → Prop) (L q : α → α)
    (hq : ∀ x, E x → E (q x))
    (hl : ∀ x, E x → ¬ E (L x))
    (heq : ∀ x, ¬ K x → q x=L x) :
    ∀ x, E x → K x := by
  intro x hx
  by_contra h
  exact hl x hx ((heq x h) ▸ hq x hx)

theorem outside (K E B D A A' W : α → Prop) (L L' T R Q q : α → α)
    (hE : ∀ x, E x → K x)
    (hA : ∀ x, A x → K x)
    (hK : ∀ x, K (q x) ↔ K x)
    (h0 : ∀ x, ¬ K x → L x=q x)
    (h1 : ∀ x, ¬ B x → ¬ D x → q x=T x)
    (h2 : ∀ x, A' x → A (T x))
    (h3 : ∀ x, ¬ A x → ¬ A' x → Q x=T x)
    (h4 : ∀ x, ¬ A x → ¬ E x → L' x=L x)
    (h5 : ∀ x, W (L' x) ↔ W x)
    (h6 : ∀ x, (W (Q x) ↔ W x) → R x=Q x)
    (h7 : ∀ x, L x=T x → R x=T x → E x)
    (x : α) (hx : ¬ K x) :
    B x ∨ D x := by
  by_contra! hn
  have hl := h0 x hx
  have ht := h1 x hn.1 hn.2
  have hn₁ : ¬ A x := fun h => hx (hA x h)
  have hn₂ : ¬ E x := fun h => hx (hE x h)
  have hn₃ : ¬ A' x := by
    intro h
    apply hx
    apply (hK x).mp
    rw [ht]
    exact hA _ (h2 x h)
  have hq := h3 x hn₁ hn₃
  have ht' := h5 x
  rw [h4 x hn₁ hn₂,hl,ht,←hq] at ht'
  exact hn₂ (h7 x (hl.trans ht) ((h6 x ht').trans hq))

theorem twoPoint (L R T F : α → α)
    (hl : ∀ x, L (L x)=x) (hr : ∀ x, R (R x)=x)
    (ht : ∀ x, T (T x)=x) (hc : ∀ x, F (T x)=T (F x))
    (x : α) (h₁ : L x=T x) (h₂ : R x=T x) (h₃ : F x=x) :
    ∀ y, y=x ∨ y=T x →
      (L y=x ∨ L y=T x) ∧ (R y=x ∨ R y=T x) ∧
      (T y=x ∨ T y=T x) ∧ F y=y := by
  intro y hy
  rcases hy with h|h
  · subst y
    exact ⟨Or.inr h₁,Or.inr h₂,Or.inr rfl,h₃⟩
  · subst y
    refine ⟨Or.inl ?_,Or.inl ?_,Or.inl (ht x),?_⟩
    · rw [←h₁,hl]
    · rw [←h₂,hr]
    · rw [hc,h₃]

theorem balance (M a b s : ℕ)
    (h₁ : 2*M-4*a=2*s) (h₂ : 2*M-4*b=2*s)
    (ha : 2*a≤M) (hb : 2*b≤M) :
    a+b+s=M := by omega

theorem impossible (M a b s : ℕ)
    (h₁ : 2*M=4*a+2*s) (h₂ : 2*M=4*b+2*s)
    (hs : a+b+s < M) : False := by omega

#print axioms central
#print axioms outside
#print axioms twoPoint
#print axioms balance
#print axioms impossible

end MiddleRoot
