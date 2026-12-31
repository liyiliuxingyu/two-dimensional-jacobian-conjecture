import Mathlib.Logic.Function.Basic

namespace TwoTangencies

variable {α : Type*}

theorem conjugateFix (T w : α → α) (hinv : ∀ x, T (T x) = x)
    (h : ∀ x, w x ≠ x → w (T x) = T x) (x : α) :
    w (T x) ≠ T x → w x = x := by
  intro hm
  simpa only [hinv] using h (T x) hm

theorem leftMoved (v p q : α → α) (S B : α → Prop)
    (hv : ∀ x, B x → v x=x) (hp : ∀ x, B x → ¬ S (p x))
    (hq : ∀ x, S x → ∃ y, B y ∧ q y=x)
    (hc : ∀ x, p (v x)=v (q x)) (x : α) (hx : S x) : v x ≠ x := by
  obtain ⟨y,hy,rfl⟩ := hq x hx
  intro he
  have h₁ := hc y
  rw [hv y hy, he] at h₁
  apply hp y hy
  rw [h₁]
  exact hx

theorem fixedAlong (w p : α → α) (hc : ∀ x, w (p x)=p (w x))
    (hi : Function.Injective p) (x : α) : w (p x)=p x ↔ w x=x := by
  rw [hc]
  exact hi.eq_iff

theorem fixedRight (T w Q : α → α) (V : α → Prop)
    (hv : ∀ x, V x → V (T x))
    (hq : ∀ x, V x → ¬ V (Q x)) (hc : ∀ x, Q (w x)=w (T x))
    (hw : Function.Injective w)
    (x : α) (hx : V x) (hf : w x=x) : w (Q x)≠Q x := by
  have h₁ := hc x
  rw [hf] at h₁
  intro he
  have hi : w (T x) ≠ T x := by
    intro ha
    rw [ha] at h₁
    exact hq x hx (h₁.symm ▸ hv x hx)
  rw [h₁] at he
  exact hi (hw he)

theorem rightTest (P Q T w : α → α) (V V' B : α → Prop)
    (hP : ∀ x, V' x → V (P x))
    (hQ : ∀ x, V' x → V (Q x))
    (hT : ∀ x, V x → V (T x))
    (hV : ∀ x, V x → ¬ V (Q x))
    (hi : Function.Injective P) (hw : Function.Injective w)
    (hqq : ∀ x, Q (Q x)=x)
    (hc : ∀ x, Q (w x)=w (T x))
    (hp : ∀ x, w (P x)=P (w x))
    (hdis : ∀ x, w x≠x → w (T x)=T x)
    (hb : ∀ x, B x → V' x) (htb : ∀ x, B x → B (T x))
    (hfinal : (∀ x, B x → w (P (Q x))=P (Q x)) ∨
              (∀ x, B x → w (Q (P x))=Q (P x))) :
    ∀ x, ¬ B x := by
  have hs : ∀ x, B x → w x ≠ x := by
    intro x hx hf
    rcases hfinal with ha|ha
    · have ho := (fixedAlong w P hp hi (Q x)).mp (ha x hx)
      have hn := fixedRight T w Q V hT hV hc hw (Q x) (hQ x (hb x hx)) ho
      rw [hqq] at hn
      exact hn hf
    · have ho := (fixedAlong w P hp hi x).mpr hf
      exact fixedRight T w Q V hT hV hc hw (P x) (hP x (hb x hx)) ho (ha x hx)
  intro x hx
  exact hs (T x) (htb x hx) (hdis x (hs x hx))

#print axioms conjugateFix
#print axioms leftMoved
#print axioms fixedAlong
#print axioms fixedRight
#print axioms rightTest

end TwoTangencies
