import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.RingDivision
import Mathlib.Tactic.Ring

namespace VerticalCenter
open Polynomial
variable {k : Type*} [Field k]

theorem nondiv (f : k[X]) (h : f.eval 0 ≠ 0) : ¬ X ∣ f := by
  rintro ⟨q,rfl⟩
  exact h (by simp)

theorem bound (f : k[X]) (r s : ℕ) (h : f.eval 0 ≠ 0)
    (hd : X^r ∣ X^s*f) : r ≤ s := by
  by_contra! hn
  have hp : X^s * X ∣ X^s * f := by
    rw [← pow_succ]
    exact dvd_trans (pow_dvd_pow _ hn) hd
  exact nondiv f h ((mul_dvd_mul_iff_left (pow_ne_zero _ X_ne_zero)).mp hp)

theorem simpleCongruence (F b : k[X]) (n : ℕ)
    (hz : F.eval (b.eval 0) = 0) (hs : (derivative F).eval (b.eval 0) ≠ 0)
    (hd : X^n ∣ F.comp b) : X^n ∣ b - C (b.eval 0) := by
  obtain ⟨q,hq⟩ := dvd_iff_isRoot.mpr (show F.IsRoot (b.eval 0) from hz)
  have hnz : (q.comp b).eval 0 ≠ 0 := by
    rw [hq,derivative_mul] at hs
    simpa only [eval_comp,derivative_sub,derivative_X,derivative_C,
      sub_zero,eval_add,eval_mul,eval_one,one_mul,eval_sub,eval_X,
      eval_C,sub_self,zero_mul,add_zero] using hs
  rw [hq,mul_comp,sub_comp,X_comp,C_comp] at hd
  exact prime_X.pow_dvd_of_dvd_mul_right n (nondiv _ hnz) hd

theorem center (F b : k[X]) (m a : ℕ) (hm : 2 ≤ m) (ha : 1 ≤ a)
    (hz : F.eval (b.eval 0)=0) (hs : (derivative F).eval (b.eval 0) ≠ 0)
    (h0 : X^(m*a) ∣ F.comp b)
    (h1 : X^(m*a) ∣ X^((m-1)*a+1)*(derivative F).comp b) :
    a=1 ∧ X^m ∣ b - C (b.eval 0) := by
  have hnz : ((derivative F).comp b).eval 0 ≠ 0 := by rw [eval_comp]; exact hs
  have hi := bound _ _ _ hnz h1
  have he : m*a=(m-1)*a+a := by
    conv => lhs; lhs; rw [show m=m-1+1 by omega]
    rw [Nat.add_mul, one_mul]
  have ht : a=1 := by omega
  rw [ht,mul_one] at h0
  exact ⟨ht,simpleCongruence F b m hz hs h0⟩

theorem gap (M j a : ℤ) :
    (a < M+a-j ↔ j < M) ∧ (a+j < M+a ↔ j < M) ∧
    M+a-j-(a-2*j)=M+j := by omega

noncomputable def lifted (F b : k[X]) (h : ℕ) : Polynomial k[X] :=
  (F.map C).comp (C b + C (X^h) * X)

theorem valueCoeff (F b : k[X]) (h : ℕ) :
    (lifted F b h).coeff 0 = F.comp b := by
  rw [lifted,coeff_zero_eq_eval_zero,eval_comp,eval_add,eval_mul,eval_X,
      mul_zero,add_zero,eval_C,eval_map]
  rfl

theorem slopeCoeff (F b : k[X]) (h : ℕ) :
    (lifted F b h).coeff 1 = X^h * (derivative F).comp b := by
  have h0 : (derivative (lifted F b h)).coeff 0 = (lifted F b h).coeff 1 := by
    rw [coeff_derivative]
    simp
  rw [← h0,coeff_zero_eq_eval_zero,lifted,derivative_comp,derivative_map,
      derivative_add,derivative_C,zero_add,derivative_C_mul,derivative_X,
      mul_one,eval_mul,eval_C,eval_comp,eval_add,eval_C,eval_mul,eval_X,
      mul_zero,add_zero,eval_map]
  rfl

theorem regularCenter (F b : k[X]) (m a : ℕ) (hm : 2 ≤ m) (ha : 1 ≤ a)
    (hs : ∀ t, F.eval t = 0 → (derivative F).eval t ≠ 0)
    (hd : C (X^(m*a)) ∣ lifted F b ((m-1)*a+1)) :
    a=1 ∧ F.eval (b.eval 0)=0 ∧ X^m ∣ b - C (b.eval 0) := by
  obtain ⟨q,hq⟩ := hd
  have d0 : X^(m*a) ∣ F.comp b := by
    rw [← valueCoeff F b ((m-1)*a+1),hq,coeff_C_mul]
    exact dvd_mul_right _ _
  have d1 : X^(m*a) ∣ X^((m-1)*a+1)*(derivative F).comp b := by
    rw [← slopeCoeff F b ((m-1)*a+1),hq,coeff_C_mul]
    exact dvd_mul_right _ _
  have hz : F.eval (b.eval 0)=0 := by
    obtain ⟨r,hr⟩ := d0
    rw [← eval_comp, hr, eval_mul, eval_pow, eval_X, zero_pow
        (Nat.ne_of_gt (Nat.mul_pos (by omega) ha)),zero_mul]
  have step := center F b m a hm ha hz (hs _ hz) d0 d1
  exact ⟨step.1,hz,step.2⟩

theorem centerIff (F b : k[X]) (m a : ℕ) (hm : 2 ≤ m) (ha : 1 ≤ a)
    (hs : ∀ t, F.eval t = 0 → (derivative F).eval t ≠ 0) :
    C (X^(m*a)) ∣ lifted F b ((m-1)*a+1) ↔
    a=1 ∧ F.eval (b.eval 0)=0 ∧ X^m ∣ b - C (b.eval 0) := by
  refine ⟨regularCenter F b m a hm ha hs, ?_⟩
  rintro ⟨rfl,hz,⟨s,hs'⟩⟩
  obtain ⟨q,hq⟩ := dvd_iff_isRoot.mpr (show F.IsRoot (b.eval 0) from hz)
  rw [Nat.mul_one,Nat.mul_one,show m-1+1=m by omega,lifted,hq,
    Polynomial.map_mul,Polynomial.map_sub,Polynomial.map_X,Polynomial.map_C,
    mul_comp,sub_comp,X_comp,C_comp]
  apply dvd_mul_of_dvd_left
  refine ⟨C s+X,?_⟩
  have h' := congrArg (C : k[X] →+* Polynomial k[X]) hs'
  rw [_root_.map_sub,_root_.map_mul] at h'
  rw [mul_add,← h']
  ring

#print axioms nondiv
#print axioms bound
#print axioms simpleCongruence
#print axioms center
#print axioms gap
#print axioms valueCoeff
#print axioms slopeCoeff
#print axioms regularCenter
#print axioms centerIff

end VerticalCenter
