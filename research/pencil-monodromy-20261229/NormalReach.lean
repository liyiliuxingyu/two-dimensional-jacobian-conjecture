import Mathlib.Data.Set.Basic
import Mathlib.Logic.Equiv.Basic

namespace NormalReach

variable {Ω B : Type*}

-- Edges are conjugates and can be traversed in both directions.
inductive Walk (H S : Set (Equiv.Perm Ω)) : Ω → Ω → Prop where
  | refl (u) : Walk H S u u
  | edge (h k) (hh : h ∈ H) (hk : k ∈ S) (u) : Walk H S (h u) (h (k u))
  | symm {u v} : Walk H S u v → Walk H S v u
  | trans {u v w} : Walk H S u v → Walk H S v w → Walk H S u w

theorem invariant (H S : Set (Equiv.Perm Ω)) (P : Ω → Prop)
    (edges : ∀ h ∈ H, ∀ k ∈ S, ∀ u, P (h u) ↔ P (h (k u)))
    {x y : Ω} (p : Walk H S x y) : P x ↔ P y := by
  induction p with
  | refl _ => rfl
  | edge h k hh hk u => exact edges h hh k hk u
  | symm _ ih => exact ih.symm
  | trans _ _ ih ik => exact ih.trans ik

theorem fixed_block (H : Set (Equiv.Perm Ω)) (f : Ω → B)
    (δ : Equiv.Perm Ω) (d : Equiv.Perm B)
    (lift : ∀ x, f (δ x) = d (f x))
    (central : ∀ h ∈ H, ∀ x, f (h (δ x)) = d (f (h x)))
    {x y : Ω} (p : Walk H {δ} x y) (fy : δ y=y) :
    f x=f y := by
  have eq : d (f y)=f y := by rw [← lift,fy]
  have e : ∀ h ∈ H, ∀ k ∈ ({δ} : Set (Equiv.Perm Ω)), ∀ u,
      f (h u)=f y ↔ f (h (k u))=f y := by
    intro h hh k hk u
    have hv : k = δ := hk
    rw [hv,central h hh u]
    exact (d.injective.eq_iff.trans Iff.rfl).symm.trans (by rw [eq])
  exact (invariant H {δ} (fun u => f u=f y) e p).mpr rfl

def compatible (f : Ω → B) (G : Set (Equiv.Perm Ω)) : Prop :=
  ∀ h ∈ G, ∀ x y, f x=f y → f (h x)=f (h y)

theorem kernel (G H K : Set (Equiv.Perm Ω)) (f : Ω → B)
    (δ : Equiv.Perm Ω) (d : Equiv.Perm B)
    (lift : ∀ x, f (δ x) = d (f x))
    (central : ∀ h ∈ H, ∀ x, f (h (δ x)) = d (f (h x)))
    (disk : δ ∈ K) (sub : K ⊆ G)
    (blocks : compatible f G)
    (reach : ∀ x, ∃ y, Walk H {δ} x y ∧ ∀ k ∈ K, k y=y) :
    ∀ k ∈ K, ∀ x, f (k x)=f x := by
  intro k hk x
  obtain ⟨y,p,s⟩ := reach x
  have a := fixed_block H f δ d lift central p (s δ disk)
  exact (blocks k (sub hk) x y a).trans (by rw [s k hk,a])

theorem collapse (G H K : Set (Equiv.Perm Ω)) (f : Ω → B)
    (δ : Equiv.Perm Ω) (d : Equiv.Perm B)
    (lift : ∀ x, f (δ x) = d (f x))
    (central : ∀ h ∈ H, ∀ x, f (h (δ x)) = d (f (h x)))
    (disk : δ ∈ K) (sub : K ⊆ G) (blocks : compatible f G)
    (reach : ∀ x, ∃ y, Walk H {δ} x y ∧ ∀ k ∈ K, k y=y)
    (generate : ∀ x y, Walk G K x y) :
    ∀ x y, f x=f y := by
  have he := kernel G H K f δ d lift central disk sub blocks reach
  intro x y
  have e : ∀ h ∈ G, ∀ k ∈ K, ∀ u,
      f (h u)=f y ↔ f (h (k u))=f y := by
    intro h hh k hk u
    rw [blocks h hh (k u) u (he k hk u)]
  exact (invariant G K (fun v => f v=f y) e (generate x y)).mpr rfl

#print axioms invariant
#print axioms fixed_block
#print axioms kernel
#print axioms collapse

end NormalReach
