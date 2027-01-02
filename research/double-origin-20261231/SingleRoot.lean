import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.Ring

namespace SingleRoot
open Polynomial

variable {k : Type*} [Field k] [CharZero k] [IsAlgClosed k]

omit [CharZero k] in
theorem onlyRoot {f : k[X]} (hf : f ≠ 0) (t : k)
    (ht : ∀ r : k, f.IsRoot r → r=t) :
    f = C f.leadingCoeff * (X-C t)^f.natDegree := by
  have h := IsAlgClosed.splits f
  have e : Multiset.map (fun r => X - C r) f.roots =
      Multiset.map (fun _ => X - C t) f.roots := by
    refine Multiset.map_congr rfl ?_
    intro r hr
    rw [ht r ((mem_roots hf).mp hr)]
  have g := h.eq_prod_roots
  rw [e, Multiset.map_const', Multiset.prod_replicate,
      ← h.natDegree_eq_card_roots] at g
  exact g

theorem uniqueNonzero {f : k[X]} (h0 : f.eval 0 ≠ 0)
    (h1 : (derivative f).eval 0=0) (t : k)
    (ht : ∀ r : k, f.IsRoot r → r=t) :
    f.natDegree = 0 := by
  have hf : f ≠ 0 := by
    intro e
    exact h0 (by rw [e,eval_zero])
  by_contra hdeg
  obtain ⟨r,hr⟩ := IsAlgClosed.exists_root f
    (ne_of_gt (natDegree_pos_iff_degree_pos.mp (Nat.pos_of_ne_zero hdeg)))
  have hn : t ≠ 0 := by
    intro e
    rw [ht r hr,e] at hr
    exact h0 hr
  have he := onlyRoot hf t ht
  rw [he,derivative_C_mul,derivative_pow,derivative_X_sub_C,mul_one,
      eval_mul,eval_C,eval_mul,eval_C,eval_pow,eval_sub,eval_X,eval_C,zero_sub] at h1
  exact (mul_ne_zero (leadingCoeff_ne_zero.mpr hf)
      (mul_ne_zero (Nat.cast_ne_zero.mpr hdeg) (pow_ne_zero _ (neg_ne_zero.mpr hn)))) h1

omit [CharZero k] [IsAlgClosed k] in
theorem noLinearTerm (p q : k[X]) (n : ℕ) :
    (derivative (p.comp (X^2)+X^(n+2)*q.comp (X^2))).eval 0=0 := by
  rw [derivative_add,derivative_comp,derivative_mul,
    derivative_X_pow,derivative_X_pow]
  simp [eval_mul,eval_add,eval_pow]

theorem obstruction (p q : k[X]) (n : ℕ) (hp : p.eval 0 ≠ 0)
    (t : k) (ht : ∀ r : k, (p.comp (X^2)+X^(n+2)*q.comp (X^2)).IsRoot r → r=t) :
    (p.comp (X^2)+X^(n+2)*q.comp (X^2)).natDegree = 0 := by
  refine uniqueNonzero ?_ (noLinearTerm p q n) t ht
  simpa [eval_comp] using hp

#print axioms onlyRoot
#print axioms uniqueNonzero
#print axioms noLinearTerm
#print axioms obstruction

end SingleRoot
