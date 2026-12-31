import Mathlib.Data.Finset.Card
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace MeridianSupports

variable {α : Type*} [DecidableEq α]

theorem motion (σ : α ≃ α) (S A E : Finset α)
    (hA : Disjoint S A) (hAE : Disjoint A E)
    (hfix : ∀ x, x ∉ A → x ∉ E → σ x = x)
    (hst : ∀ x, x ∈ A → σ.symm x ∈ A)
    (hmove : Disjoint S (S.image σ)) :
    2*S.card ≤ E.card := by
  have sub : S ⊆ E := by
    intro x hx
    by_contra he
    have ha : x ∉ A := Finset.disjoint_left.mp hA hx
    have eq := hfix x ha he
    exact Finset.disjoint_left.mp hmove hx (Finset.mem_image.mpr ⟨x,hx,eq⟩)
  have sub' : S.image σ ⊆ E := by
    intro x hx
    obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp hx
    by_contra he
    have ha : σ y ∉ A := by
      intro hc
      have ht := hst (σ y) hc
      rw [σ.symm_apply_apply] at ht
      exact Finset.disjoint_left.mp hAE ht (sub hy)
    have eq := σ.injective (hfix (σ y) ha he)
    exact he (eq.symm ▸ sub hy)
  have hi : S ∪ S.image σ ⊆ E := Finset.union_subset sub sub'
  have hi' := Finset.card_le_card hi
  rw [Finset.card_union_of_disjoint hmove, Finset.card_image_of_injective S σ.injective] at hi'
  omega

theorem twoDirections (a b : ℕ) (hab : 2*a≤b) (hba : 2*b≤a) : a=0 ∧ b=0 := by
  omega

omit [DecidableEq α] in
theorem respectBlocks {β : Type*} (f : α → β) (surj : Function.Surjective f)
    (s t : α → α) (u v : β → β)
    (hs : ∀ x, f (s x)=u (f x)) (ht : ∀ x, f (t x)=v (f x))
    (h : ∀ x, s x=x ∨ t x=x) : ∀ y, u y=y ∨ v y=y := by
  intro y
  obtain ⟨x,rfl⟩ := surj y
  rw [← hs, ← ht]
  rcases h x with hx|hx
  · exact Or.inl (congrArg f hx)
  · exact Or.inr (congrArg f hx)

theorem compareImag (a b : ℝ) (ha : 0<a) (hb : a<b) :
    3*a^2<3*b^2 := by nlinarith

theorem positiveDisc {R : Type*} [CommRing R] (t : R) :
    36*(72*t^2+49)^3-(432*t^4+8568*t^2-2038-1024*t)^2 =
    256*(5-t)*(t+1)*(27*t^3+54*t^2-207*t+8)^2 := by ring

theorem zeroDisc {R : Type*} [CommRing R] (t : R) :
    36*(72*t^2+49)^3-(432*t^4+8568*t^2+2058)^2 =
    -6912*t^2*(3*t^2-49)^2*(3*t^2+1) := by ring

theorem minusDisc {R : Type*} [CommRing R] (t : R) :
    36*(72*t^2+49)^3-(432*t^4+8568*t^2-2038+1024*t)^2 =
    256*(1-t)*(5+t)*(27*t^3-54*t^2-207*t-8)^2 := by ring

theorem otherAxis {R : Type*} [CommRing R] (t : R) :
    36*(49-72*t)^3-(432*t^2-8568*t+2058)^2 =
    6912*t*(1-3*t)*(3*t+49)^2 := by ring

#print axioms motion
#print axioms twoDirections
#print axioms respectBlocks
#print axioms compareImag
#print axioms positiveDisc
#print axioms zeroDisc
#print axioms minusDisc
#print axioms otherAxis

end MeridianSupports
