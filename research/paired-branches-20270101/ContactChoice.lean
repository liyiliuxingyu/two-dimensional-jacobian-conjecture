import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Rat
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset


namespace ContactChoice

variable {α ι : Type} [DecidableEq ι]

def energy (s : α → α → ℚ) (T : Finset ι) (f : ι → α) : ℚ :=
  ∑ i ∈ T, ∑ j ∈ T, if i = j then 0 else s (f i) (f j)

theorem removeOne (s : α → α → ℚ) (sym : ∀ x y, s x y = s y x)
    (T : Finset ι) (f : ι → α) (i : ι) (hi : i ∈ T) :
    energy s T f = energy s (T.erase i) f +
      2 * ∑ j ∈ T.erase i, s (f i) (f j) := by
  let W := T.erase i
  let R := fun a b : ι => if a = b then (0 : ℚ) else s (f a) (f b)
  have hr : ∑ b ∈ T, R i b = ∑ b ∈ W, s (f i) (f b) := by
    rw [← sum_erase_add T (R i) hi]
    have hzero : R i i = 0 := ite_eq_left rfl
    rw [hzero, add_zero]
    exact sum_congr rfl (fun b hb => ite_eq_right (Ne.symm (mem_erase.mp hb).1))
  have hs : ∀ a ∈ W, ∑ b ∈ T, R a b =
      (∑ b ∈ W, R a b) + s (f i) (f a) := by
    intro a ha
    rw [← sum_erase_add T (R a) hi]
    have hlast : R a i = s (f a) (f i) := ite_eq_right (mem_erase.mp ha).1
    rw [hlast, sym (f a) (f i)]
  change (∑ a ∈ T, ∑ b ∈ T, R a b) =
    (∑ a ∈ W, ∑ b ∈ W, R a b) + 2 * ∑ a ∈ W, s (f i) (f a)
  rw [← sum_erase_add T (fun a => ∑ b ∈ T, R a b) hi,hr,
      sum_congr (rfl : T.erase i = W) hs, sum_add_distrib]
  ring

theorem chooseMax [Fintype ι] [Fintype α] [Nonempty α] (s : α → α → ℚ)
    (sym : ∀ x y, s x y = s y x) (T : Finset ι) :
    ∃ f : ι → α, ∀ i ∈ T, ∀ x,
      ∑ j ∈ T.erase i, s x (f j) ≤ ∑ j ∈ T.erase i, s (f i) (f j) := by
  classical
  obtain ⟨f,_,hf⟩ := exists_max_image univ (energy s T) univ_nonempty
  refine ⟨f, ?_⟩
  intro i hi x
  let g := Function.update f i x
  have hfg : ∀ j ∈ T.erase i, g j = f j :=
    fun j hj => Function.update_of_ne (mem_erase.mp hj).1 x f
  have hsame : energy s (T.erase i) g = energy s (T.erase i) f := by
    apply sum_congr rfl
    intro j hj
    apply sum_congr rfl
    intro k hk
    rw [hfg j hj,hfg k hk]
  have hnew : ∑ j ∈ T.erase i, s (g i) (g j) = ∑ j ∈ T.erase i, s x (f j) := by
    have hx : g i = x := Function.update_self i x f
    apply sum_congr rfl
    intro j hj
    rw [hfg j hj,hx]
  have hh := hf g (mem_univ g)
  rw [removeOne s sym T g i hi,removeOne s sym T f i hi,hsame,hnew] at hh
  linarith

omit [DecidableEq ι] in
theorem meanBound [Fintype α] (s : α → α → ℚ)
    (sym : ∀ x y, s x y = s y x) (a : ℚ) (rows : ∀ x, a ≤ ∑ y, s x y)
    (J : Finset ι) (f : ι → α) (v : ℚ)
    (bound : ∀ x, ∑ j ∈ J, s x (f j) ≤ v) :
    (J.card : ℚ)*a ≤ (Fintype.card α : ℚ)*v := by
  have h1 : ∑ _ ∈ J, a ≤ ∑ j ∈ J, ∑ x, s x (f j) := by
    apply sum_le_sum
    intro j _
    have h : (∑ x, s x (f j)) = ∑ x, s (f j) x :=
      sum_congr rfl (fun x _ => sym x (f j))
    rw [h]
    exact rows (f j)
  rw [sum_comm (s := J) (t := univ)] at h1
  have h2 := h1.trans (sum_le_sum (fun x (_ : x ∈ univ) => bound x))
  simpa only [sum_const,nsmul_eq_mul,card_univ] using h2

omit [DecidableEq ι] in
theorem forceStrict [Fintype α] (s : α → α → ℚ)
    (sym : ∀ x y, s x y = s y x) (diag : ∀ x y, s x x ≤ s x y)
    (ultra : ∀ x y z, s x z ≤ max (s x y) (s y z))
    (a : ℚ) (rows : ∀ x, a ≤ ∑ y, s x y)
    (high : ∃ x, a < ∑ y, s x y)
    (J : Finset ι) (hn : J.Nonempty) (f : ι → α) (v : ℚ)
    (bound : ∀ x, ∑ j ∈ J, s x (f j) ≤ v) :
    (J.card : ℚ)*a < (Fintype.card α : ℚ)*v := by
  have hr : ∀ j ∈ J, a ≤ ∑ x, s x (f j) := by
    intro j _
    have h : (∑ x, s x (f j)) = ∑ x, s (f j) x :=
      sum_congr rfl (fun x _ => sym x (f j))
    rw [h]
    exact rows (f j)
  by_contra hc
  have hlo : ∑ _ ∈ J, a ≤ ∑ j ∈ J, ∑ x, s x (f j) := sum_le_sum hr
  have hup : ∑ x, ∑ j ∈ J, s x (f j) ≤ ∑ _ : α, v :=
    sum_le_sum (fun x _ => bound x)
  have heq : (∑ _ ∈ J, a) = ∑ _ : α, v := by
    simpa only [sum_const,nsmul_eq_mul,card_univ] using
      (le_antisymm (meanBound s sym a rows J f v bound) (le_of_not_gt hc))
  have hl : (∑ _ ∈ J, a) = ∑ j ∈ J, ∑ x, s x (f j) := by
    apply le_antisymm hlo
    rw [sum_comm,heq]
    exact hup
  have hu : (∑ x, ∑ j ∈ J, s x (f j)) = ∑ _ : α, v := by
    rw [sum_comm,←hl,heq]
  have low := (sum_eq_sum_iff_of_le hr).mp hl
  have flat := (sum_eq_sum_iff_of_le
    (s := (univ : Finset α)) (fun x _ => bound x)).mp hu
  obtain ⟨x,hx⟩ := high
  obtain ⟨j,hj,near⟩ := exists_min_image J (fun j => s x (f j)) hn
  have hcmp : ∀ k ∈ J, s (f j) (f k) ≤ s x (f k) := by
    intro k hk
    have h := ultra (f j) x (f k)
    rw [sym (f j) x,max_eq_right (near k hk)] at h
    exact h
  have hsum : (∑ k ∈ J, s (f j) (f k)) = ∑ k ∈ J, s x (f k) :=
    (flat (f j) (mem_univ _)).trans (flat x (mem_univ _)).symm
  have hdiag := (sum_eq_sum_iff_of_le hcmp).mp hsum j hj
  have hdown : ∀ y : α, s x y ≤ s y (f j) := by
    intro y
    have h := ultra x (f j) y
    rw [←hdiag,max_eq_right (diag (f j) y),sym (f j) y] at h
    exact h
  have hall : (∑ y, s x y) ≤ ∑ y, s y (f j) := sum_le_sum (fun y _ => hdown y)
  exact (not_lt_of_ge (hall.trans (low j hj).symm.le)) hx

theorem chooseRows [Fintype ι] [Fintype α] [Nonempty α]
    (s : α → α → ℚ) (sym : ∀ x y, s x y = s y x)
    (diag : ∀ x y, s x x ≤ s x y)
    (ultra : ∀ x y z, s x z ≤ max (s x y) (s y z))
    (a : ℚ) (rows : ∀ x, a ≤ ∑ y, s x y)
    (T : Finset ι) (hn : T.Nontrivial) :
    ∃ f : ι → α, ∀ i ∈ T,
      let l := ((T.card-1 : ℕ) : ℚ)*a
      let r := (Fintype.card α : ℚ)*∑ j ∈ T.erase i, s (f i) (f j)
      l ≤ r ∧ ((∃ x, a < ∑ y, s x y) → l < r) := by
  obtain ⟨f,hf⟩ := chooseMax s sym T
  refine ⟨f, ?_⟩
  intro i hi
  have hcard := card_erase_of_mem hi
  constructor
  · have h := meanBound s sym a rows (T.erase i) f _ (hf i hi)
    rw [hcard] at h
    exact h
  · intro high
    have h := forceStrict s sym diag ultra a rows high (T.erase i)
      ((erase_nonempty hi).mpr hn) f _ (hf i hi)
    rw [hcard] at h
    exact h

#print axioms removeOne
#print axioms chooseMax
#print axioms meanBound
#print axioms forceStrict
#print axioms chooseRows

end ContactChoice
