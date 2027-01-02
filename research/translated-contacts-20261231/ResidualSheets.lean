import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

open Finset
namespace ResidualSheets
section
variable {E S : Type*} [DecidableEq S]

def change (A : Finset S) (x : S) : ZMod 2 := if x ∈ A then 0 else 1

theorem oneDifferent (edges : Finset E) (i : E) (hi : i ∈ edges)
    (R : Finset S) (U : E → Finset S)
    (hp : ∀ x ∈ R, ∑ j ∈ edges, change (U j) x = 0)
    (agree : ∀ j ∈ edges, j≠i → R ⊆ U j) :
    R ⊆ U i := by
  intro x hx
  have h := hp x hx
  rw [sum_eq_single i] at h
  · by_contra hh
    simp [change,hh] at h
  · intro j hj ne
    simp [change,agree j hj ne hx]
  · exact fun ni => (ni hi).elim

theorem leafBound (i : E) (R : Finset S) (U : E → Finset S)
    (hp : ∀ x ∈ R, ∑ j ∈ ({i} : Finset E), change (U j) x = 0) :
    R.card ≤ (U i).card := by
  apply card_le_card (oneDifferent {i} i (by simp) R U hp ?_)
  intro j hj ne
  exact (ne (mem_singleton.mp hj)).elim

theorem propagate (edges : Finset E) (i : E) (hi : i ∈ edges)
    (R : Finset S) (U : E → Finset S)
    (hp : ∀ x ∈ R, ∑ j ∈ edges, change (U j) x = 0)
    (agree : ∀ j ∈ edges, j≠i → R = U j)
    (size : (U i).card=R.card) :
    R=U i := by
  exact Finset.eq_of_subset_of_card_le
    (oneDifferent edges i hi R U hp (fun j h n => (agree j h n).le)) size.le
end

theorem treeInduction {V E : Type*} [Fintype E] (u v : E → V) (height : V → ℕ)
    (higher : ∀ i, height (v i)<height (u i))
    (distinct : Function.Injective u)
    (ok : E → Prop)
    (localRule : ∀ i, (∀ j, j≠i → (u j=u i ∨ v j=u i) → ok j) → ok i) :
    ∀ i, ok i := by
  classical
  intro k
  by_contra hk
  let bad := univ.filter (fun e => ¬ok e)
  have hne : bad.Nonempty := ⟨k,mem_filter.mpr ⟨mem_univ _,hk⟩⟩
  obtain ⟨i,hi,hmax⟩ := exists_max_image bad (fun e => height (u e)) hne
  apply (mem_filter.mp hi).2
  apply localRule
  intro j ne h
  rcases h with eq|eq
  · exact (ne (distinct eq)).elim
  · by_contra hn
    have hj : j∈bad := mem_filter.mpr ⟨mem_univ _,hn⟩
    have hb := hmax j hj
    have hl := higher j
    rw [eq] at hl
    omega

theorem bothLeaves (n t : ℕ) (h : t=2*n-1) (hn : 0<n) : t<2*n := by omega

theorem equalSizes (M a b : ℕ) (hi : 2*a≤M) (hj : 2*b≤M)
    (h : a+b<M) (ha : M-2*a≤M-2*b) (hb : M-2*b≤M-2*a) :
    a=b ∧ 0<M-2*a := by omega

theorem invariantSet {S G : Type*} (op : G → S → S) (R : Set S)
    (tr : ∀ x y, ∃ g, op g x=y) (ne : R.Nonempty)
    (stable : ∀ x∈R, ∀ g, op g x∈R) : ∀ y, y∈R := by
  intro y
  obtain ⟨x,hx⟩ := ne
  obtain ⟨g,rfl⟩ := tr x y
  exact stable x hx g

#print axioms oneDifferent
#print axioms leafBound
#print axioms propagate
#print axioms treeInduction
#print axioms bothLeaves
#print axioms equalSizes
#print axioms invariantSet

end ResidualSheets
