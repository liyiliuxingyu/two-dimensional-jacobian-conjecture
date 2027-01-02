import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace OddObstruction

open Polynomial
variable {K : Type*} [Field K]

theorem stepRight (a : K) (ha : a ≠ 0) (P Q : K[X])
    (h : X * P^2 = (X-C a)*Q^2) : X ∣ Q := by
  rw [X_dvd_iff, coeff_zero_eq_eval_zero]
  have h0 := congrArg (eval (0:K)) h
  simp only [eval_mul, eval_X, eval_pow, eval_sub, eval_C, zero_mul, zero_sub] at h0
  by_contra hn
  exact mul_ne_zero (neg_ne_zero.mpr ha) (pow_ne_zero 2 hn) h0.symm

theorem stepLeft (a : K) (P Q : K[X])
    (h : P^2 = (X-C a)*X*Q^2) : X ∣ P := by
  rw [X_dvd_iff, coeff_zero_eq_eval_zero]
  have h0 := congrArg (eval (0:K)) h
  simp only [eval_mul,eval_X,eval_pow,mul_zero,zero_mul] at h0
  by_contra hn
  exact pow_ne_zero 2 hn h0

theorem descend (a : K) (ha : a ≠ 0) (P Q : K[X]) (hp : P ≠ 0)
    (h : X * P^2 = (X-C a)*Q^2) :
    ∃ P' Q' : K[X], P' ≠ 0 ∧ P'.natDegree < P.natDegree ∧
      X * P'^2 = (X-C a)*Q'^2 := by
  obtain ⟨Q', hq⟩ := stepRight a ha P Q h
  subst Q
  have hw : P^2 = (X-C a)*X*Q'^2 := by
    apply mul_left_cancel₀ (X_ne_zero (R:=K))
    rw [h]
    ring
  obtain ⟨P',he⟩ := stepLeft a P Q' hw
  subst P
  have hn : P' ≠ 0 := fun hh => hp (by rw [hh,mul_zero])
  refine ⟨P',Q',hn,?_,?_⟩
  · rw [natDegree_X_mul hn]
    omega
  · apply mul_left_cancel₀ (X_ne_zero (R:=K))
    calc
      _ = (X*P')^2 := by ring
      _ = _ := by rw [hw]; ring

theorem noTwoLinearFactors (a : K) (ha : a ≠ 0) (P Q : K[X])
    (h : X * P^2 = (X-C a)*Q^2) : P=0 := by
  generalize hP : P.natDegree=n
  induction n using Nat.strong_induction_on generalizing P Q with
  | ind n ih =>
    by_contra hn
    obtain ⟨P',Q',hp',lt',H'⟩ := descend a ha P Q hn h
    rw [hP] at lt'
    exact hp' (ih _ lt' P' Q' H' rfl)

theorem reflectedSquare (a : K) (ha : a ≠ 0) (P : K[X])
    (h : (X*P^2).comp (C a-X) + X*P^2=0) : P=0 := by
  rw [mul_comp, X_comp, pow_comp] at h
  apply noTwoLinearFactors a ha P (P.comp (C a-X))
  calc
    _ = -((C a-X)*(P.comp (C a-X))^2) := eq_neg_of_add_eq_zero_right h
    _ = _ := by ring

theorem distinctJets (A B u v : K) (hv : u ≠ v)
    (h : A+B=0) (h' : A*u+B*v=0) : B=0 := by
  have hb : B*(v-u)=0 := by
    rw [eq_neg_of_add_eq_zero_left h] at h'
    rw [mul_sub]
    rw [neg_mul,neg_add_eq_zero] at h'
    exact sub_eq_zero.mpr h'.symm
  exact (mul_eq_zero.mp hb).resolve_right (sub_ne_zero.mpr (Ne.symm hv))

#print axioms stepRight
#print axioms stepLeft
#print axioms descend
#print axioms noTwoLinearFactors
#print axioms reflectedSquare
#print axioms distinctJets

end OddObstruction
