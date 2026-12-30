import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset

namespace Renewal

def R (b : ℕ → ℚ) (n : ℕ) := b (n+1) / b n
def weight (a b : ℕ → ℚ) (n i : ℕ) := a i * b (n-i) / b (n+1)
def Conv (a b : ℕ → ℚ) : Prop :=
  ∀ n, b (n+1)=∑ i ∈ range (n+1), a i*b (n-i)

variable {a b : ℕ → ℚ}
theorem mass (hb : ∀ n, 0<b n) (h : Conv a b) (n : ℕ) :
    ∑ i ∈ range (n+1),weight a b n i=1 := by
  simp only [weight,div_eq_mul_inv,← sum_mul,← h n]
  exact mul_inv_cancel₀ (hb _).ne'

theorem average (ha : ∀ n, 0<a n) (hb : ∀ n, 0<b n) (h : Conv a b)
    (n : ℕ) : R b (n+1) = a 0 + ∑ i ∈ range (n+1),weight a b n i * R a i := by
  unfold R weight
  rw [div_eq_iff (hb _).ne',add_mul,sum_mul,h (n+1),sum_range_succ',add_comm]
  simp only [Nat.sub_zero]
  congr 1
  apply sum_congr rfl
  intro i _
  rw [show n+1-(i+1)=n-i by omega]
  have pa := ha i
  have pb := hb (n+1)
  field_simp

theorem transfer {n : ℕ} (f g v : ℕ → ℚ)
    (hf : ∑ i ∈ range n, f i=1)
    (hg : ∑ i ∈ range (n+1), g i=1)
    (hw : ∀ i<n, g i≤f i) (hv : ∀ i<n, v i≤v n) :
    ∑ i ∈ range n,f i*v i ≤ ∑ i ∈ range (n+1),g i*v i := by
  have h : ∑ i ∈ range n,g i*(v n-v i) ≤ ∑ i ∈ range n,f i*(v n-v i) := by
    apply sum_le_sum
    intro i hi
    have hp := mem_range.mp hi
    exact mul_le_mul_of_nonneg_right (hw i hp) (sub_nonneg.mpr (hv i hp))
  simp only [mul_sub,sum_sub_distrib,← sum_mul,hf] at h
  rw [sum_range_succ] at hg ⊢
  rw [eq_sub_of_add_eq hg] at h
  linarith

theorem massShift (ha : ∀ n, 0<a n) (hb : ∀ n, 0<b n) {n i : ℕ}
    (hi : i≤n) (hh : R b (n-i)≤R b (n+1)) :
    weight a b (n+1) i≤weight a b n i := by
  unfold R at hh
  rw [div_le_div_iff₀ (hb _) (hb _)] at hh
  unfold weight
  rw [div_le_div_iff₀ (hb _) (hb _),show n+1-i=n-i+1 by omega]
  rw [mul_assoc,mul_assoc, mul_comm (b (n-i))]
  exact mul_le_mul_of_nonneg_left hh (ha i).le

theorem factor (hb : ∀ n, 0<b n) (ht : ∀ n : ℕ, a n=b n/(2*(n:ℚ)+1))
    (n : ℕ) : R a n=((2*(n:ℚ)+1)/(2*n+3))*R b n := by
  unfold R
  rw [ht,ht]
  push_cast
  have hn:=hb n
  have hl : 0<(2:ℚ)*n+3 := by positivity
  field_simp
  ring

theorem increase (hb : ∀ n, 0<b n) (ht : ∀ n : ℕ, a n=b n/(2*(n:ℚ)+1))
    {i j : ℕ} (hij : i<j) (hr : R b i≤R b j) : R a i<R a j := by
  rw [factor hb ht, factor hb ht]
  have h1 : 0<(2:ℚ)*i+3 := by positivity
  have h2 : 0<(2:ℚ)*j+3 := by positivity
  have hl : (2*(i:ℚ)+1)/(2*i+3)<(2*(j:ℚ)+1)/(2*j+3) := by
    rw [div_lt_div_iff₀ h1 h2]
    have hq : (i:ℚ)<j := by exact_mod_cast hij
    linarith
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_right hl (div_pos (hb _) (hb _)))
    (mul_le_mul_of_nonneg_left hr (by positivity))

theorem boundedMono (b : ℕ → ℚ) (n : ℕ) (h : ∀ j<n, R b j≤R b (j+1))
    {i k : ℕ} (hik : i≤k) (hkn : k≤n) : R b i≤R b k := by
  induction k, hik using Nat.le_induction with
  | base => exact le_rfl
  | succ j _ ih => exact le_trans (ih (by omega)) (h j (by omega))

theorem ratioMono (ha : ∀ n, 0<a n) (hb : ∀ n, 0<b n) (h : Conv a b)
    (ht : ∀ n : ℕ, a n=b n/(2*(n:ℚ)+1)) : Monotone (R b) := by
  apply monotone_nat_of_le_succ
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    cases n with
    | zero =>
      have hv : R b 0=a 0 := by
        unfold R
        rw [div_eq_iff (hb _).ne', h 0]
        simp
      rw [hv,average ha hb h]
      exact le_add_of_nonneg_right (sum_nonneg fun i _ =>
        mul_nonneg (div_pos (mul_pos (ha _) (hb _)) (hb _)).le (div_pos (ha _) (ha _)).le)
    | succ k =>
      rw [average ha hb h k,average ha hb h (k+1)]
      apply add_le_add_right
      apply transfer _ _ _ (mass hb h k) (mass hb h (k+1))
      · intro i hi
        exact massShift ha hb (by omega) (boundedMono b (k+1) ih (by omega) le_rfl)
      · intro i hi
        exact (increase hb ht hi (boundedMono b (k+1) ih hi.le le_rfl)).le

theorem strict (ha : ∀ n, 0<a n) (hb : ∀ n, 0<b n) (h : Conv a b)
    (ht : ∀ n : ℕ, a n=b n/(2*(n:ℚ)+1)) : StrictMono (R a) :=
  fun _ _ hij => increase hb ht hij (ratioMono ha hb h ht hij.le)

theorem spaced (ha : ∀ n, 0<a n) (hs : StrictMono (R a))
    (n m : ℕ) (lt : n<m) (d : ℕ) (hd : 0<d) :
    a (n+d) * a m < a (m+d) * a n := by
  induction d with
  | zero => omega
  | succ d ih =>
    have h := hs (show n+d<m+d by omega)
    unfold R at h
    rw [div_lt_div_iff₀ (ha _) (ha _)] at h
    have h0 : a (n+d) * a m ≤ a (m+d) * a n := by
      by_cases u : d=0
      · rw [u,Nat.add_zero,Nat.add_zero,mul_comm]
      exact (ih (by omega)).le
    have h1:=mul_lt_mul_of_pos_right h (ha m)
    have h2:=mul_le_mul_of_nonneg_left h0 (ha (m+d+1)).le
    apply lt_of_mul_lt_mul_right _ (ha (m+d)).le
    rw [Nat.add_succ,Nat.add_succ]
    linarith

theorem initialPos (b : ℕ → ℚ) (h0 : b 0=1)
    (h : Conv (fun n => b n/(2*(n:ℚ)+1)) b) (n : ℕ) : 0<b n := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    cases n with
    | zero => rw [h0]; decide
    | succ k =>
      rw [h k]
      apply sum_pos
      · intro i hi
        have hl:=mem_range.mp hi
        exact mul_pos (div_pos (ih i hl) (by positivity)) (ih _ (by omega))
      · exact ⟨0,mem_range.mpr (by omega)⟩

theorem strictConvex (b : ℕ → ℚ) (h0 : b 0=1)
    (h : Conv (fun n => b n/(2*(n:ℚ)+1)) b) (n d : ℕ) (hd : 0<d) :
    let u:=fun i : ℕ => b i/(2*(i:ℚ)+1)
    u (n+d)^2 < u (n+d+d)*u n := by
  intro u
  have hb:=initialPos b h0 h
  have hu : ∀ i,0<u i := fun i => div_pos (hb i) (by positivity)
  rw [sq]
  exact spaced hu (strict hu hb h fun _ => rfl) n (n+d) (by omega) d hd

#print axioms mass
#print axioms average
#print axioms transfer
#print axioms massShift
#print axioms factor
#print axioms increase
#print axioms boundedMono
#print axioms ratioMono
#print axioms strict
#print axioms spaced
#print axioms initialPos
#print axioms strictConvex

end Renewal
