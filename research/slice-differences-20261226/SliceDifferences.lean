import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Order.Interval.Finset.Nat
open Finset
namespace SliceDifferences

section Order

def slope (m u i : ℕ) : ℕ := (u*i)%m

theorem slope_injective (m u i j : ℕ) (hu : m.Coprime u)
    (hi : i<m) (hj : j<m) (h : slope m u i=slope m u j) : i=j := by
  have he : u*i ≡ u*j [MOD m] := h
  exact (he.cancel_left_of_coprime hu).eq_of_lt_of_lt hi hj

theorem slope_no_opposite (m u i j : ℕ) (hu : m.Coprime u)
    (hi : 0 < i) (hj : i+j<m) : slope m u i + slope m u j ≠ m := by
  intro he
  have hd : u*(i+j) ≡ 0 [MOD m] := by
    change u*(i+j)%m=0%m
    rw [Nat.mul_add, Nat.add_mod]
    change (slope m u i + slope m u j)%m=0%m
    rw [he, Nat.mod_self, Nat.zero_mod]
  have dvd := hu.dvd_of_dvd_mul_left (Nat.modEq_zero_iff_dvd.mp hd)
  exact (not_le.mpr hj) (Nat.le_of_dvd (by omega) dvd)

theorem slope_step (m u i j : ℕ) (hm : 0<m) (h : j < i) :
    slope m u j+slope m u (i-j)=slope m u i ∨
    slope m u j+slope m u (i-j)=m+slope m u i := by
  have h0 : (slope m u j+slope m u (i-j))%m = slope m u i := by
    unfold slope
    rw [← Nat.add_mod, ← Nat.mul_add, Nat.add_sub_of_le h.le]
  have h1 : slope m u j < m := Nat.mod_lt _ hm
  have h2 : slope m u (i-j) < m := Nat.mod_lt _ hm
  by_cases hc : slope m u j+slope m u (i-j)<m
  · rw [Nat.mod_eq_of_lt hc] at h0
    exact Or.inl h0
  · rw [Nat.mod_eq_sub_mod (by omega : m ≤ slope m u j+slope m u (i-j)),
        Nat.mod_eq_of_lt (by omega : slope m u j+slope m u (i-j)-m<m)] at h0
    exact Or.inr (by omega)

theorem separated_step (p q v k i j : ℕ)
    (hpq : p+2 ≤ q) (hi : i ≤ k) (h : j < i)
    (hb : ∀ a, 1≤a → a≤k → q-p<slope q v a ∧ slope q v a<p) :
    slope q v i+2<slope q v j ∨ slope q v j+2<slope q v i := by
  have hd := hb (i-j) (by omega) (by omega)
  have hs := slope_step q v i j (by omega) h
  omega

theorem short_order (p q v k : ℕ) (hpq : p+2≤q)
    (hb : ∀ a, 1≤a → a≤k → q-p<slope q v a ∧ slope q v a<p)
    (hk : 0<k) : 2*k<p := by
  have hp := hb 1 (by omega) hk
  have hcard : #(Icc 1 k) ≤ #(Icc 1 ((p-1)/3)) := by
    apply card_le_card_of_injOn (fun i => slope q v i/3)
    · intro i hi
      have hr := mem_Icc.mp hi
      have hr1 := hb i hr.1 hr.2
      change slope q v i/3 ∈ Icc 1 ((p-1)/3)
      rw [mem_Icc]
      omega
    · intro i hi j hj he
      have hri := mem_Icc.mp hi
      have hrj := mem_Icc.mp hj
      change slope q v i/3 = slope q v j/3 at he
      rcases lt_trichotomy i j with hh | hh | hh
      · have := separated_step p q v k j i hpq hrj.2 hh hb
        omega
      · exact hh
      · have := separated_step p q v k i j hpq hri.2 hh hb
        omega
  rw [Nat.card_Icc, Nat.card_Icc] at hcard
  omega

end Order


section Match

theorem increasing_match (p q u v k : ℕ) (hpq : p+2 ≤ q) (hk : 0 < k)
    (hu : p.Coprime u) (hv : q.Coprime v)
    (hb : ∀ a, 1 ≤ a → a ≤ k → q-p < slope q v a ∧ slope q v a < p)
    (f g : ℕ → ℕ)
    (hf : ∀ a, 1 ≤ a → a ≤ k →
      1 ≤ f a ∧ f a ≤ k ∧ slope p u a = slope q v (f a))
    (hg : ∀ a, 1 ≤ a → a ≤ k →
      1 ≤ g a ∧ g a ≤ k ∧ slope q v a = slope p u (g a)) :
    ∀ i j, 1 ≤ j → j < i → i ≤ k → f j < f i := by
  have ht := short_order p q v k hpq hb hk
  intro i j hj h hi
  obtain ⟨fi, fi', ei⟩ := hf i (by omega) hi
  obtain ⟨fj, fj', ej⟩ := hf j hj (by omega)
  have ne : slope p u i ≠ slope p u j := by
    intro he
    have := slope_injective p u i j hu (by omega) (by omega) he
    omega
  by_contra! hc
  have hh : f i < f j := by
    have hne : f i ≠ f j := by
      intro he
      rw [he] at ei
      exact ne (ei.trans ej.symm)
    omega
  have hs := slope_step p u i j (by omega) h
  have hs' := slope_step q v (f j) (f i) (by omega) hh
  have ha := hb (f j-f i) (by omega) (by omega)
  obtain ⟨fa, fa', ea⟩ := hf (i-j) (by omega) (by omega)
  obtain ⟨gb, gb', eb⟩ := hg (f j-f i) (by omega) (by omega)
  have h1 := slope_no_opposite p u (i-j) (g (f j-f i)) hu (by omega) (by omega)
  have h2 := slope_no_opposite q v (f (i-j)) (f j-f i) hv (by omega) (by omega)
  have h3 : slope p u (i-j) < p := Nat.mod_lt _ (by omega)
  have h4 := hb (f i) fi fi'
  have h5 := hb (f j) fj fj'
  omega

theorem interval_identity (f : ℕ → ℕ) (k : ℕ)
    (hb : ∀ a, 1 ≤ a → a ≤ k → 1 ≤ f a ∧ f a ≤ k)
    (hs : ∀ i j, 1 ≤ j → j < i → i ≤ k → f j < f i) :
    ∀ a, 1 ≤ a → a ≤ k → f a = a := by
  have step : ∀ b d, 1 ≤ b → b+d ≤ k → f b+d ≤ f (b+d) := by
    intro b d
    induction d with
    | zero => simp
    | succ d ih =>
      intro hb0 hd
      have he := ih hb0 (by omega)
      have he' := hs (b+(d+1)) (b+d) (by omega) (by omega) hd
      omega
  intro a ha ha'
  have h1 := hb 1 (by omega) (by omega)
  have h2 := step 1 (a-1) (by omega) (by omega)
  have h3 := hb k (by omega) (by omega)
  have h4 := step a (k-a) ha (by omega)
  rw [Nat.add_sub_of_le ha] at h2
  rw [Nat.add_sub_of_le ha'] at h4
  omega

theorem equal_slopes (p q u v k : ℕ) (hpq : p+2 ≤ q) (hk : 0 < k)
    (hu : p.Coprime u) (hv : q.Coprime v)
    (hb : ∀ a, 1 ≤ a → a ≤ k → q-p < slope q v a ∧ slope q v a < p)
    (he : ∀ n, (∃ a, 1 ≤ a ∧ a ≤ k ∧ slope p u a = n) ↔
                (∃ b, 1 ≤ b ∧ b ≤ k ∧ slope q v b = n)) :
    ∀ a, 1 ≤ a → a ≤ k → slope p u a = slope q v a := by
  classical
  have hfor : ∀ a : ℕ, ∃ b, 1 ≤ a → a ≤ k →
      1 ≤ b ∧ b ≤ k ∧ slope p u a = slope q v b := by
    intro a
    by_cases h : 1 ≤ a ∧ a ≤ k
    · obtain ⟨b, hl, hr, h'⟩ := (he (slope p u a)).mp ⟨a,h.1,h.2,rfl⟩
      exact ⟨b, fun _ _ => ⟨hl,hr,h'.symm⟩⟩
    · exact ⟨0, fun l r => False.elim (h ⟨l,r⟩)⟩
  have hrev : ∀ b : ℕ, ∃ a, 1 ≤ b → b ≤ k →
      1 ≤ a ∧ a ≤ k ∧ slope q v b = slope p u a := by
    intro b
    by_cases h : 1 ≤ b ∧ b ≤ k
    · obtain ⟨a, hl, hr, h'⟩ := (he (slope q v b)).mpr ⟨b,h.1,h.2,rfl⟩
      exact ⟨a, fun _ _ => ⟨hl,hr,h'.symm⟩⟩
    · exact ⟨0, fun l r => False.elim (h ⟨l,r⟩)⟩
  let f := fun a => Classical.choose (hfor a)
  let g := fun b => Classical.choose (hrev b)
  have hf := fun a => Classical.choose_spec (hfor a)
  have hg := fun b => Classical.choose_spec (hrev b)
  have hinc := increasing_match p q u v k hpq hk hu hv hb f g hf hg
  have hid := interval_identity f k
    (fun a l r => ⟨(hf a l r).1, (hf a l r).2.1⟩) hinc
  intro a ha ha'
  have heq : slope p u a = slope q v (f a) := (hf a ha ha').2.2
  rw [hid a ha ha'] at heq
  exact heq

end Match

#print axioms slope_injective
#print axioms slope_no_opposite
#print axioms slope_step
#print axioms separated_step
#print axioms short_order
#print axioms increasing_match
#print axioms interval_identity
#print axioms equal_slopes

end SliceDifferences
