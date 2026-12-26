import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin

/- G16. A transitive family preserving two distinct unordered bipartitions
   forces any permutation taking the first to the second to move at least
   as many points as it fixes. Choose the orientation of the second
   partition by transport. -/
namespace JCHalf
variable {α : Type*}

def Preserves (f : α → Bool) (k : Equiv.Perm α) : Prop :=
  ∀ x y, f x = f y ↔ f (k x) = f (k y)

theorem flip (a b c d : Bool) (h : (a = b) ↔ (c = d)) (hne : a ≠ c) :
    b ≠ d := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all

theorem opposite (f g : α → Bool) (k : Equiv.Perm α)
    (hf : Preserves f k) (hg : Preserves g k) (u : α)
    (hu : f u = g u) (hv : f (k u) ≠ g (k u)) (z : α)
    (hz : f z = g z) : f (k z) ≠ g (k z) := by
  apply flip _ _ _ _ _ hv
  rw [← hf u z, ← hg u z, hu, hz]

theorem movesHalf [Fintype α] [DecidableEq α] (f g : α → Bool) (p : Equiv.Perm α)
    (htrans : ∀ u v : α, ∃ k : Equiv.Perm α, k u = v ∧ Preserves f k ∧ Preserves g k)
    (h : ∀ x, g (p x) = f x)
    (hdiff : ∃ v, f v ≠ g v) :
    Fintype.card {x : α // p x = x} ≤ Fintype.card {x : α // p x ≠ x} := by
  have agree : ∀ x, p x = x → f x = g x := by
    intro x hx
    rw [← h x, hx]
  by_cases fix : ∃ x, p x = x
  · obtain ⟨u, hu⟩ := fix
    obtain ⟨v, hv⟩ := hdiff
    obtain ⟨k, hk, hf, hg⟩ := htrans u v
    rw [← hk] at hv
    have nofix : ∀ x, p x = x → p (k x) ≠ k x := by
      intro x hx eq
      exact opposite f g k hf hg u (agree u hu) hv x (agree x hx) (agree _ eq)
    refine Fintype.card_le_of_injective
      (fun x : {x : α // p x = x} => (⟨k x.val, nofix _ x.property⟩ :
        {x : α // p x ≠ x})) ?_
    intro x y hxy
    exact Subtype.ext (k.injective (congrArg Subtype.val hxy))
  · have : IsEmpty {x : α // p x = x} := ⟨fun x => fix ⟨x.val, x.property⟩⟩
    simp

#print axioms flip
#print axioms opposite
#print axioms movesHalf
end JCHalf
