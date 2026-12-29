import Mathlib.Data.Set.Image
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Linarith

namespace BlockTransport

section Selection

variable {Ω I J : Type*} (P Q k : Equiv.Perm Ω)
  (x a : I → Ω) (y c : J → Ω)

theorem detects
    (source : ∀ i, P (k (x i))=a i)
    (target : ∀ j, Q (y j)=c j)
    (fixed : ∀ j, P (c j)=c j)
    (i : I) (j : J) :
    P (Q (P.symm (a i)))=c j ↔ k (x i)=y j := by
  have back := congrArg P.symm (source i)
  rw [P.symm_apply_apply] at back
  rw [← back,← fixed j,P.apply_eq_iff_eq,← target j,Q.apply_eq_iff_eq]

theorem unique_match (x' : I → Ω) (y' : J → Ω)
    (hx : Function.Injective x') (hy : Function.Injective y')
    {i i' : I} {j j' : J} (h : k (x' i)=y' j) (g : k (x' i')=y' j') :
    i=i' ↔ j=j' := by
  rw [← hx.eq_iff,← k.apply_eq_iff_eq,h,g,hy.eq_iff]

theorem all_or_none (test : Set I → Prop)
    (minimal : ∀ S : Set I, test S → S.Nonempty → ∀ i, i ∈ S)
    (obtained : test {i | ∃ j, k (x i)=y j})
    (hit : ∃ i j, k (x i)=y j) :
    ∀ i, ∃ j, k (x i)=y j :=
  minimal _ obtained hit

theorem whole_column
    (forward : (∃ i j, k (x i)=y j) → ∀ i, ∃ j, k (x i)=y j)
    (back : (∃ j i, k.symm (y j)=x i) → ∀ j, ∃ i, k.symm (y j)=x i)
    (hit : ∃ i j, k (x i)=y j) :
    k '' Set.range x=Set.range y := by
  obtain ⟨i,j,h⟩ := hit
  refine Set.Subset.antisymm ?_ ?_
  · rintro _ ⟨_,⟨u,rfl⟩,rfl⟩
    obtain ⟨v,hv⟩ := forward ⟨i,j,h⟩ u
    exact ⟨v,hv.symm⟩
  · rintro _ ⟨v,rfl⟩
    have rev : k.symm (y j)=x i := by rw [← h,k.symm_apply_apply]
    obtain ⟨u,hu⟩ := back ⟨j,i,rev⟩ v
    exact ⟨x u,⟨u,rfl⟩,by rw [← hu,k.apply_symm_apply]⟩

end Selection

section Coarsest

variable {Ω I B C : Type*} (chart : Ω → I) (block : Ω → B)
    (column : Ω → C) (G : Set (Ω → Ω))

theorem refines
    (stable : ∀ f ∈ G, ∀ x y, block x=block y → block (f x)=block (f y))
    (single : ∀ x y, chart x=chart y → block x=block y → x=y)
    (separate : ∀ x y, column x≠column y →
      ∃ f ∈ G, chart (f x)=chart x ∧ f x≠x ∧ f y=y) :
    ∀ x y, block x=block y → column x=column y := by
  intro x y h
  by_contra bad
  obtain ⟨f,hf,cf,mv,fy⟩ := separate x y bad
  have b := stable f hf x y h
  rw [fy] at b
  exact mv (single _ _ cf (b.trans h.symm))

end Coarsest

theorem order_three (h m L t n z B A : ℕ)
    (odd : h % 2=1) (gt : 1<h) (choice : L=1 ∨ L=2)
    (term : h ∣ t) (plain : h ∣ n) (four : h ∣ z)
    (count : B=m*t+L*n+z) (high : A+3*L=3*B)
    (greater : B ≤ A) (center : h ∣ A-B) : h=3 := by
  have hb : h ∣ B := count.symm ▸
    Nat.dvd_add (Nat.dvd_add (dvd_mul_of_dvd_right term m)
      (dvd_mul_of_dvd_right plain L)) four
  have ha : h ∣ A := by
    rw [← Nat.sub_add_cancel greater]
    exact Nat.dvd_add center hb
  have div : h ∣ 3*L := by
    apply (Nat.dvd_add_right ha).mp
    rw [high]
    exact dvd_mul_of_dvd_right hb 3
  have h6 : h ∣ 6 := by
    rcases choice with rfl|rfl
    · exact dvd_trans div (by decide)
    · exact div
  have hh : h≤6 := Nat.le_of_dvd (by decide) h6
  have cases : h=3 ∨ h=5 := by omega
  rcases cases with h3 | h5
  · exact h3
  · rw [h5] at h6
    exact False.elim (by revert h6; decide)

#print axioms detects
#print axioms unique_match
#print axioms all_or_none
#print axioms whole_column
#print axioms refines
#print axioms order_three

end BlockTransport
