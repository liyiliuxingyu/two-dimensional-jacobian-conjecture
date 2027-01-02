import Mathlib.Data.Finset.Card
import Mathlib.Logic.Function.Iterate
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace WholeFibres

variable {α β : Type*} (p : α → β)

theorem fullCycle (σ : α → α) (τ : β → β) (S : Finset α)
    (hp : ∀ x, p (σ x) = τ (p x))
    (hs : ∀ x, x ∈ S ↔ σ x ≠ x)
    (hcyc : ∀ x ∈ S, ∀ y ∈ S, ∃ n : ℕ, (σ^[n]) x = y)
    (small : ∀ y, ¬ ∀ x ∈ S, p x = y) :
    ∀ x, x ∈ S ↔ τ (p x) ≠ p x := by
  intro x
  constructor
  · intro hx hf
    apply small (p x)
    intro y hy
    obtain ⟨n,hn⟩ := hcyc x hx y hy
    rw [← hn]
    clear hn
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [Function.iterate_succ_apply', hp, ih, hf]
  · intro hm
    rw [hs]
    intro h
    exact hm ((hp x).symm.trans (congrArg p h))

theorem tooLarge (S : Finset α) (T : β → Finset α) (k : ℕ)
    (ht : ∀ x y, p x = y → x ∈ T y)
    (hs : k<S.card) (hc : ∀ y, (T y).card=k) :
    ∀ y, ¬ ∀ x ∈ S, p x = y := by
  intro y h
  have hsub : S ⊆ T y := fun x hx => ht x y (h x hx)
  have := Finset.card_le_card hsub
  rw [hc] at this
  exact (not_le_of_gt hs) this

theorem intersection [DecidableEq α] (S T : Finset α) (Q R : β → Prop)
    (hs : ∀ x, x ∈ S ↔ Q (p x)) (ht : ∀ x, x ∈ T ↔ R (p x)) :
    ∀ x, x ∈ S ∩ T ↔ Q (p x) ∧ R (p x) := by
  intro x
  rw [Finset.mem_inter, hs, ht]

theorem nestedBlock (k φ D : ℕ) (h : k ∣ φ) : k ∣ φ*D ∧ k ∣ φ*(1+D) := by
  exact ⟨dvd_mul_of_dvd_left h D,dvd_mul_of_dvd_left h _⟩

theorem doubleLeaf (k φ D : ℕ) (hk : 0<k) (hp : 0<φ) (hd : 0<D)
    (h : k ∣ φ) (he : φ*(1+D)=k*2) : φ=k ∧ D=1 := by
  have ht := Nat.le_of_dvd hp h
  have hg := Nat.mul_le_mul_left φ (show 2≤1+D by omega)
  have hh : φ=k := by omega
  rw [hh] at he
  have := Nat.eq_of_mul_eq_mul_left hk he
  exact ⟨hh,by omega⟩

theorem genusDifference (g g₀ k N t e e₀ : ℤ)
    (he : e=k*e₀)
    (hu : 2*g=1-k*N+t*(e-1))
    (hl : 2*g₀=1-N+t*(e₀-1)) :
    2*g=2*k*g₀+(k-1)*(t-1) := by
  linear_combination hu - k*hl + t*he

theorem orderedPairs (g a b s t : ℤ) (hs : s=2*g*(a+b)-t) (ht : t=2*g*b) :
    s=2*g*a := by
  linear_combination hs - ht

theorem compatible (d t k c j h : ℕ) (hd : 0<d) (ha : t*j=d)
    (hb : c*h=d) (hc : c=t*k) : j=k*h := by
  have ht : 0<t := by
    by_contra! hn
    rw [show t=0 by omega, Nat.zero_mul] at ha
    omega
  apply Nat.eq_of_mul_eq_mul_left ht
  rw [← Nat.mul_assoc, ← hc, hb, ha]

#print axioms fullCycle
#print axioms tooLarge
#print axioms intersection
#print axioms nestedBlock
#print axioms doubleLeaf
#print axioms genusDifference
#print axioms orderedPairs
#print axioms compatible

end WholeFibres
