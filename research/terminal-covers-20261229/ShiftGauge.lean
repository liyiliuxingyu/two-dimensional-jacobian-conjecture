import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Abel
namespace ShiftGauge

variable {G X C : Type*} [Group G] [AddCommGroup C]

section Lift

variable (p : G → X → X) (t : G → X → C)
    (act : ∀ g h x, p (g*h) x = p g (p h x))
    (unit : ∀ x, p 1 x = x)
    (shift : ∀ g h x, t (g*h) x = t h x + t g (p h x))
    (zero : ∀ x, t 1 x = 0)
    (agree : ∀ g x y, p g x=x → p g y=y → t g x=t g y)

include act unit in
theorem cancel (g : G) (x : X) : p g⁻¹ (p g x) = x := by
  rw [← act, inv_mul_cancel, unit]

include shift zero in
theorem cancel_shift (g : G) (x : X) : t g⁻¹ (p g x) = -t g x := by
  have h := shift g⁻¹ g x
  rw [inv_mul_cancel,zero] at h
  exact eq_neg_of_add_eq_zero_right h.symm

include act unit shift zero agree in
theorem compare_lifts (g h : G) (x r : X)
    (same : p g x=p h x) (fr : p g r=r) (sr : p h r=r) :
    t g x - t g r = t h x - t h r := by
  have hx : p (h⁻¹*g) x=x := by rw [act,same,cancel p act unit]
  have hr : p (h⁻¹*g) r=r := by rw [act, show p g r=p h r from fr.trans sr.symm,cancel p act unit]
  have v := agree _ _ _ hx hr
  rw [shift,shift,same,show p g r=p h r from fr.trans sr.symm,
      cancel_shift p t shift zero,cancel_shift p t shift zero] at v
  calc
    _ = (t g x + -t h x) + t h x - t g r := by abel
    _ = _ := by rw [v]; abel

include shift in
theorem relative_square (g : G) (x y r : X)
    (xy : p g x=y) (fr : p g r=r) :
    t (g*g) x - t (g*g) r = (t g x - t g r) + (t g y - t g r) := by
  rw [shift,shift,fr,xy]
  abel

end Lift

theorem translation_origin (d : X → X → C)
    (trans : ∀ x y z, d x z = d x y + d y z) :
    ∃ v : X → C, ∀ x y, d x y + v x - v y = 0 := by
  by_cases h : Nonempty X
  · obtain ⟨r⟩ := h
    refine ⟨d r, fun x y => ?_⟩
    rw [trans r x y]
    abel
  · exact ⟨fun _ => 0, fun x => (h ⟨x⟩).elim⟩

theorem constant_after_change (t v : X → C) (p : X → X)
    (z : C) (shift : ∀ x, t x-z = v (p x)-v x) :
    ∀ x, t x+v x-v (p x)=z := by
  intro x
  calc
    _ = t x - (v (p x) - v x) := by abel
    _ = z := by rw [← shift x]; abel

theorem same_in_quotient {D : Type*} [Group D] (q : G →* D)
    (g h t : G) (hg : q g=1) (hh : q h=1) :
    q ((g*t*g⁻¹) * (h*t*h⁻¹)⁻¹) = 1 := by
  simp [hg,hh]

#print axioms cancel
#print axioms cancel_shift
#print axioms compare_lifts
#print axioms relative_square
#print axioms translation_origin
#print axioms constant_after_change
#print axioms same_in_quotient

end ShiftGauge
