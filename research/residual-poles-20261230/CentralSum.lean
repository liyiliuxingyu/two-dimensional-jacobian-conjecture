import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
open Finset

namespace CentralSum
variable {p b : ℕ} [Fact p.Prime]

theorem powerSum (p n : ℕ) [Fact p.Prime] (hn : n≠0) :
    (∑ x : ZMod p, x^n) = (if p-1 ∣ n then -1 else 0 : ZMod p) := by
  have h := FiniteField.sum_pow_units (ZMod p) n
  rw [ZMod.card] at h
  refine Eq.trans ?_ h
  symm
  apply Fintype.sum_of_injective (fun x : (ZMod p)ˣ => (x : ZMod p))
    (fun _ _ e => Units.ext e)
  · intro a ha
    have h0 : a=0 := by
      by_contra e
      exact ha ⟨Units.mk0 a e,rfl⟩
    simp [h0,hn]
  · intro x
    rfl

omit [Fact p.Prime] in
theorem uniqueIndex (hp : p=4*b+1) (hb : 0<b) (j : ℕ)
    (hj : j≤2*b) (hd : p-1 ∣ 2*b+2*j) : j=b := by
  obtain ⟨k,hk⟩ := hd
  have h1 : k<2 := by
    by_contra h
    have h2 := Nat.mul_le_mul_left (p-1) (show 2≤k by omega)
    omega
  rcases (show k=0 ∨ k=1 by omega) with rfl|rfl <;> simp at hk <;> omega

theorem expanded (x : ZMod p) (n : ℕ) :
    (x^3-x)^n = ∑ j ∈ range (n+1),
      x^(n+2*j)*((-1)^(n-j)*(n.choose j : ZMod p)) := by
  rw [show x^3-x=x*(x^2+ -1) by ring,mul_pow,add_pow,mul_sum]
  refine sum_congr rfl ?_
  intro i hi
  rw [pow_add,pow_mul]
  ring

theorem central (hp : p=4*b+1) (hb : 0<b) :
    (∑ x : ZMod p, (x^3-x)^(2*b)) =
      -1*((-1)^b*((2*b).choose b : ZMod p)) := by
  simp only [expanded]
  rw [sum_comm]
  rw [sum_eq_single b]
  · rw [← Finset.sum_mul,powerSum p _ (by omega)]
    rw [ite_eq_left (show p-1 ∣ 2*b+2*b by rw [show 2*b+2*b=p-1 by omega])]
    rw [show 2*b-b=b by omega]
  · intro j hj he
    rw [← Finset.sum_mul,powerSum p _ (by omega)]
    have h := mem_range.mp hj
    rw [ite_eq_right (fun hd => he (uniqueIndex hp hb j (by omega) hd)), zero_mul]
  · intro h
    exact False.elim (h (mem_range.mpr (by omega)))

theorem three (hp : p=4*b+1) (hb : 0<b) :
    (univ \ ({0,1,-1} : Finset (ZMod p))).card=p-3 := by
  have : Fact (2<p) := ⟨by omega⟩
  have ne : (-1 : ZMod p)≠1 := ZMod.neg_one_ne_one
  rw [card_sdiff_of_subset (subset_univ _),card_univ,ZMod.card]
  rw [card_insert_of_notMem,card_insert_of_notMem,card_singleton]
  · simp [ne.symm]
  · simp

theorem square (hp : p=4*b+1) (x : ZMod p)
    (h : x∈univ \ ({0,1,-1} : Finset (ZMod p))) :
    (x^3-x)^(2*b)=1 ∨ (x^3-x)^(2*b)= -1 := by
  have he : x^3-x≠0 := by
    rw [show x^3-x=x*(x-1)*(x+1) by ring]
    simp at h
    exact mul_ne_zero (mul_ne_zero h.1 (sub_ne_zero.mpr h.2.1))
      (fun e => h.2.2 (eq_neg_of_add_eq_zero_left e))
  apply sq_eq_one_iff.mp
  rw [← pow_mul,show 2*b*2=p-1 by omega, ZMod.pow_card_sub_one_eq_one he]

theorem sumSigns (s : Finset (ZMod p)) (f : ZMod p → ZMod p)
    (h : ∀ x ∈ s, f x=1 ∨ f x= -1) :
    ∃ a : ℕ, a≤s.card ∧ ∑ x ∈ s, f x=2*(a:ZMod p)-s.card := by
  refine ⟨(s.filter (fun x => f x=1)).card,card_filter_le _ _,?_⟩
  have he : ∑ x ∈ s, f x=∑ x ∈ s, (2*(if f x=1 then 1 else 0 : ZMod p)-1) := by
    apply sum_congr rfl
    intro x hx
    by_cases hy : f x=1
    · simp [hy]
      ring
    · rw [ite_eq_right hy,(h x hx).resolve_left hy]
      ring
  rw [he,sum_sub_distrib,← mul_sum,← sum_filter]
  simp

theorem limit (hp : p=4*b+1) (hb : 0<b) :
    ∃ a : ℕ, a≤p-3 ∧
      (∑ x : ZMod p, (x^3-x)^(2*b)) = 2*(a:ZMod p)-((p-3:ℕ):ZMod p) := by
  let s := univ \ ({0,1,-1} : Finset (ZMod p))
  have h := sumSigns s (fun x => (x^3-x)^(2*b)) (square hp)
  have hc : s.card=p-3 := three hp hb
  rw [hc] at h
  have he : (∑ x ∈ s, (x^3-x)^(2*b))=∑ x : ZMod p, (x^3-x)^(2*b) := by
    apply sum_subset (subset_univ s)
    intro x hx hn
    have : x=0 ∨ x=1 ∨ x= -1 := by
      simp [s] at hn
      exact or_iff_not_imp_left.mpr (fun h => or_iff_not_imp_left.mpr (hn h))
    rcases this with rfl|rfl|rfl <;> norm_num [zero_pow (show 2*b≠0 by omega)]
  rwa [he] at h

theorem evenGap (p a k : ℕ) (hp : 5≤p) (hodd : p=4*k+1) (ha : a≤p-3) (z : ℤ)
    (hz : z=1 ∨ z= -1) (hd : (p:ℤ) ∣ 2*(a:ℤ)-((p-3:ℕ):ℤ)-z) : False := by
  have hx : 2*(a:ℤ)-((p-3:ℕ):ℤ)-z≠0 := by omega
  rcases lt_or_gt_of_ne hx with h|h
  · have := Int.le_of_dvd (neg_pos.mpr h) (dvd_neg.mpr hd)
    omega
  · have := Int.le_of_dvd h hd
    omega

theorem binomial (hp : p=4*b+1) (hb : 0<b) :
    ((2*b).choose b : ZMod p)^2 ≠ 1 := by
  intro hc
  obtain ⟨a,ha,he⟩ := limit hp hb
  have hs : (∑ x : ZMod p, (x^3-x)^(2*b))^2=1 := by
    rw [central hp hb,mul_pow,mul_pow,hc,← pow_mul,mul_comm b 2,pow_mul]
    simp
  rw [he] at hs
  rcases sq_eq_one_iff.mp hs with hz|hz
  · apply evenGap p a b (by omega) hp ha 1 (by simp)
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    push_cast
    rw [hz,sub_self]
  · apply evenGap p a b (by omega) hp ha (-1) (by simp)
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    push_cast
    rw [hz,sub_self]

#print axioms powerSum
#print axioms uniqueIndex
#print axioms expanded
#print axioms central
#print axioms three
#print axioms square
#print axioms sumSigns
#print axioms limit
#print axioms evenGap
#print axioms binomial

end CentralSum
