import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebraic steps for C18. Q in the kernel statement is the polynomial
   after multiplication by the nonzero scalar p/q. The construction of
   the initial polynomials and analytic implicit function step are separate. -/
namespace JCSeven
open Polynomial
variable {F : Type*} [Field F]

theorem lowMultiple (P U : F[X]) (h1 : P.eval 0 = 1) (h2 : U.eval 0 = 0)
    (hdeg : U.natDegree ≤ P.natDegree) (hdiv : P ∣ U) : U = 0 := by
  have hp : P ≠ 0 := by
    intro hz
    simp [hz] at h1
  obtain ⟨W, rfl⟩ := hdiv
  by_cases hw : W = 0
  · simp [hw]
  rw [natDegree_mul hp hw] at hdeg
  have hd : W.natDegree = 0 := by omega
  have hc := eq_C_of_natDegree_eq_zero hd
  rw [eval_mul, h1, hc, eval_C, one_mul] at h2
  rw [hc, h2, map_zero, mul_zero]

theorem kernel (P Q U V A B : F[X]) (c : F)
    (hc : IsCoprime P Q) (hp : P.eval 0 = 1)
    (hu : U.eval 0 = 0) (ha : A.eval 0 = 0)
    (du : U.natDegree ≤ P.natDegree) (da : A.natDegree ≤ P.natDegree)
    (h : P * V - Q * U = C c * (P * B - Q * A)) :
    U = C c * A ∧ V = C c * B := by
  have heq : Q * (U - C c * A) = P * (V - C c * B) := by
    calc
      Q * (U - C c * A) = P * V - (P * V - Q * U) - Q * C c * A := by ring
      _ = _ := by rw [h]; ring
  have hd : (U - C c * A).natDegree ≤ P.natDegree := by
    apply (natDegree_sub_le _ _).trans
    rw [C_mul']
    exact max_le du ((natDegree_smul_le _ _).trans da)
  have hz : U - C c * A = 0 :=
    lowMultiple P _ hp (by simp [hu, ha]) hd
      (hc.dvd_of_dvd_mul_left ⟨V - C c * B, heq⟩)
  have pne : P ≠ 0 := by
    intro hzero
    simp [hzero] at hp
  rw [hz, mul_zero] at heq
  exact ⟨sub_eq_zero.mp hz, sub_eq_zero.mp
    ((mul_eq_zero.mp heq.symm).resolve_left pne)⟩

theorem passportBound (p q d D n : ℕ)
    (hp : 3 ≤ p) (hq : 2 ≤ q) (h : p*d ≤ n) (h' : q*D ≤ n) :
    6*(d+D) ≤ 5*n := by
  have a := (Nat.mul_le_mul_right d hp).trans h
  have b := (Nat.mul_le_mul_right D hq).trans h'
  omega

theorem zeroCluster (s den : ℕ) (hs : 2 ≤ s) (hp : den ≤ s)
    (h : 5*s-2 ≤ 4*den) : s = 2 := by omega

#print axioms lowMultiple
#print axioms kernel
#print axioms passportBound
#print axioms zeroCluster
end JCSeven
