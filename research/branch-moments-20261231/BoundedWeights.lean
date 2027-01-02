import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Polynomial Lagrange
namespace BoundedWeights
variable {K : Type*} [Field K] [DecidableEq K]

noncomputable def den (s : Finset K) (x : K) := ∏ y ∈ s.erase x, (x-y)

theorem denNonzero (s : Finset K) (x : K) : den s x ≠ 0 := by
  unfold den
  apply Finset.prod_ne_zero_iff.mpr
  intro y hy
  exact sub_ne_zero.mpr (Finset.mem_erase.mp hy).1.symm

theorem coefficient (s : Finset K) (f : K[X]) (h : f.degree<s.card) :
    ∑ x ∈ s, eval x f / den s x = f.coeff (s.card-1) := by
  exact (Lagrange.coeff_eq_sum (Set.injOn_id _) h).symm

theorem total (s : Finset K) (k : ℕ) (hk : k+1<s.card) :
    ∑ x ∈ s, x^k / den s x = 0 := by
  have h : (X^k:K[X]).degree<s.card := by
    rw [degree_X_pow]
    exact_mod_cast (show k<s.card by omega)
  have he := coefficient s (X^k) h
  simpa [coeff_X_pow,show s.card-1≠k by omega] using he

theorem test (s t : Finset K) (f : K[X]) (n : ℕ) (hf : f.natDegree<n)
    (h : ∀ k<n, ∑ x ∈ t, x^k / den s x = 0) :
    ∑ x ∈ t, eval x f / den s x = 0 := by
  simp only [eval_eq_sum_range' hf,div_eq_mul_inv,Finset.sum_mul,mul_assoc]
  simp only [div_eq_mul_inv] at h
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro k hk
  rw [← Finset.mul_sum,h k (Finset.mem_range.mp hk),mul_zero]

theorem small (s t : Finset K) (n : ℕ) (hle : t.card≤n)
    (h : ∀ k<n, ∑ x ∈ t, x^k / den s x = 0) : t=∅ := by
  by_contra he
  obtain ⟨x,hx⟩ := Finset.ne_empty_iff_nonempty.mp he
  have hp := Finset.card_pos.mpr (show t.Nonempty from ⟨x,hx⟩)
  have hdeg : (Lagrange.basis t id x).natDegree<n := by
    rw [natDegree_basis (Set.injOn_id _) hx]
    omega
  have hs := test s t _ n hdeg h
  rw [Finset.sum_eq_single x] at hs
  · have e : eval x (Lagrange.basis t id x) = 1 := eval_basis_self (Set.injOn_id _) hx
    rw [e] at hs
    exact div_ne_zero one_ne_zero (denNonzero s x) hs
  · intro y hy hyx
    have e : eval y (Lagrange.basis t id x)=0 := eval_basis_of_ne hyx.symm hy
    rw [e,zero_div]
  · exact fun h0 => False.elim (h0 hx)

theorem allOrNone (s t : Finset K) (ht : t⊆s) (n : ℕ) (hc : s.card=2*n)
    (h : ∀ k<n, ∑ x ∈ t, x^k / den s x = 0) : t=∅ ∨ t=s := by
  by_cases he : t.card≤n
  · exact Or.inl (small s t n he h)
  right
  have hsize : (s \ t).card ≤ n := by rw [Finset.card_sdiff_of_subset ht]; omega
  have hem : s \ t = ∅ := by
    apply small s _ n hsize
    intro k hk
    rw [Finset.sum_sdiff_eq_sub ht,total s k (by omega),h k hk,sub_zero]
  exact Finset.Subset.antisymm ht (Finset.sdiff_eq_empty_iff_subset.mp hem)

theorem derivativeAtNode (s : Finset K) (x : K) (hx : x∈s) :
    eval x (derivative (Lagrange.nodal s id)) = den s x := by
  have e := Lagrange.eval_nodal_derivative_eval_node_eq (v:=id) hx
  simpa [Lagrange.eval_nodal,den] using e

theorem weightFormula (s : Finset K) (c : K) (x : K) (hx : x∈s) :
    eval x (derivative (C c * Lagrange.nodal s id))=c*den s x := by
  simp [derivative_mul,derivativeAtNode s x hx]

theorem sumIdentity (s : Finset K) (c : K) (f : K[X]) (hf : f.degree<s.card) :
    (∑ x ∈ s, eval x f / eval x (derivative (C c * Lagrange.nodal s id))) =
    f.coeff (s.card-1)/c := by
  rw [← coefficient s f hf,div_eq_mul_inv,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro x hx
  rw [weightFormula s c x hx]
  simp only [div_eq_mul_inv,mul_inv_rev,mul_assoc]

theorem key (s : Finset K) (J : K[X]) (E R D M : K)
    (hJ : J.degree<s.card) (hc : J.coeff (s.card-1)=D)
    (hE : E*M=R*D) (hn : E≠0) :
    R * (∑ x ∈ s, eval x J / eval x (derivative (C E * Lagrange.nodal s id)))=M := by
  rw [sumIdentity s E J hJ,hc,← mul_div_assoc,← hE,mul_comm, mul_div_cancel_right₀ M hn]

theorem count [CharZero K] (s t : Finset K) (ht : t⊆s) (n : ℕ) (hc : s.card=2*n)
    (h : ∀ k<n, ∑ x ∈ t, x^k / den s x = 0) (P : K → K)
    (a b : ℕ) (ha : a>0) (hs : ∑ x ∈ s, P x=(b:K)) (he : ∑ x ∈ t, P x=(a:K)) :
    t=s ∧ a=b := by
  rcases allOrNone s t ht n hc h with z|e
  · rw [z,Finset.sum_empty] at he
    exact False.elim (Nat.cast_ne_zero.mpr (Nat.ne_of_gt ha) he.symm)
  · rw [e,hs] at he
    exact ⟨e, Nat.cast_injective (R:=K) he.symm⟩

theorem remaining (s n j b m : ℕ) (he : 4*s=5*j-2+n) (hb : b=5*j-2)
    (hs : b+m=4*s) : m=n := by omega

#print axioms denNonzero
#print axioms coefficient
#print axioms total
#print axioms test
#print axioms small
#print axioms allOrNone
#print axioms derivativeAtNode
#print axioms weightFormula
#print axioms sumIdentity
#print axioms key
#print axioms count
#print axioms remaining

end BoundedWeights
