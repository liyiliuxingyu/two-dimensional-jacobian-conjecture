import Mathlib.Data.Set.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace ActivityDescent

variable {X Y I J : Type}

def moved (f : I → X → X) (x : X) : Prop := ∃ i, f i x ≠ x

theorem movedOfImage (π : X → Y) (f : I → X → X) (g : I → Y → Y)
    (he : ∀ i x, π (f i x) = g i (π x)) (x : X) (h : moved g (π x)) :
    moved f x := by
  obtain ⟨i, hi⟩ := h
  refine ⟨i, ?_⟩
  intro e
  exact hi ((he i x).symm.trans (congrArg π e))

theorem moveAlong (g : I → Y → Y) (u : Y → Y) (inj : Function.Injective u)
    (h : ∀ i, ∃ j, ∀ y, u (g i y)=g j (u y)) {y : Y} (hy : moved g y) :
    moved g (u y) := by
  obtain ⟨i,hi⟩ := hy
  obtain ⟨j,hj⟩ := h i
  refine ⟨j, ?_⟩
  rw [← hj]
  exact fun e => hi (inj e)

theorem fullPreimage (π : X → Y) (sur : Function.Surjective π)
    (f : I → X → X) (g : I → Y → Y) (he : ∀ i x, π (f i x) = g i (π x))
    (h₀ : ∃ y, moved g y)
    (B : J → X → X) (C : J → Y → Y)
    (hc : ∀ j x, π (B j x)=C j (π x)) (inj : ∀ j, Function.Injective (C j))
    (hn : ∀ j i, ∃ l, ∀ y, C j (g i y)=g l (C j y))
    (tr : ∀ x z, moved f x → moved f z → ∃ j, B j x=z)
    (x : X) : moved f x ↔ moved g (π x) := by
  obtain ⟨y,hy⟩ := h₀
  obtain ⟨z, rfl⟩ := sur y
  refine ⟨?_, movedOfImage π f g he x⟩
  intro hx
  obtain ⟨j,hj⟩ := tr z x (movedOfImage π f g he z hy) hx
  rw [← hj, hc]
  exact moveAlong g (C j) (inj j) (hn j) hy

def same (f : J → X → X) (A : X → Prop) (x y : X) : Prop :=
  ∀ i, A (f i x) ↔ A (f i y)

theorem classes (f : J → X → X) (A : X → Prop) : Equivalence (same f A) := by
  refine ⟨fun _ _ => Iff.rfl, ?_, ?_⟩
  · intro x y h i
    exact (h i).symm
  · intro x y z e d i
    exact (e i).trans (d i)

theorem invariant (f : J → X → X) (A : X → Prop)
    (comp : ∀ i j, ∃ k, ∀ x, f k x = f i (f j x))
    {x y : X} (h : same f A x y) (j : J) : same f A (f j x) (f j y) := by
  intro i
  obtain ⟨k,hk⟩ := comp i j
  rw [← hk, ← hk]
  exact h k

theorem refineAll (f : J → X → X) (A : X → Prop) (R : X → X → Prop)
    (inv : ∀ i x y, R x y → R (f i x) (f i y))
    (sat : ∀ x y, R x y → (A x ↔ A y)) :
    ∀ x y, R x y → same f A x y := by
  intro x y h i
  exact sat _ _ (inv i x y h)

theorem notOneBlock (f : J → X → X) (A : X → Prop)
    (e : J) (he : ∀ x, f e x=x) (x y : X) (hx : A x) (hy : ¬ A y) :
    ¬ same f A x y := by
  intro h
  have h₁ := h e
  rw [he,he] at h₁
  exact hy (h₁.mp hx)

theorem sameInteger (P v m n : ℚ) (hv : 0<v) (hm : 0<m) (hn : 0<n)
    (h : (P*m-1)/(v*m)=(P*n-1)/(v*n)) : m=n := by
  field_simp at h
  nlinarith

#print axioms movedOfImage
#print axioms moveAlong
#print axioms fullPreimage
#print axioms classes
#print axioms invariant
#print axioms refineAll
#print axioms notOneBlock
#print axioms sameInteger

end ActivityDescent
