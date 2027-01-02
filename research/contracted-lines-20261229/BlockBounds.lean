import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.GroupTheory.Perm.Basic

namespace BlockBounds

theorem residual_identity (R k : ℤ) :
    (2*R-3)*(3*R-2)-2-R*(1+k*(R-1)) =
    (R-1)*((6-k)*R-8)-4 := by ring

theorem initial_degree (R k : ℤ) :
    (1+k*R)*(R-1)+1=R*(1+k*(R-1)) := by ring

theorem cusp_comparison (i j R : ℤ)
    (h₁ : j<i) (h₂ : j≤R-1) (h₃ : 1<R) : R*j≤(R-1)*i := by
  nlinarith [mul_le_mul_of_nonneg_left (show j+1≤i by omega)
    (show 0≤R-1 by omega)]

theorem defect_divisible (R k J N : ℤ)
    (e : 2*(R-1)*J-((R-1)*((6-k)*R-8)-4)=N) :
    R-1 ∣ N-4 := by
  exact ⟨2*J-((6-k)*R-8),by rw [← e]; ring⟩

theorem no_extra_rank_zero (R k J : ℤ)
    (hR : 3≤R) (hk : 1≤k) (hk' : k≤5) (hJ : 0≤J)
    (e : 2*(R-1)*J-((R-1)*((6-k)*R-8)-4)=0) :
    (R=3 ∧ k=2) ∨ (R=5 ∧ (k=1 ∨ k=3)) := by
  have dvd := defect_divisible R k J 0 e
  have hb : R-1≤4 := by
    have pos : R-1 ∣ (4 : ℤ) := by
      have h₁ : (0:ℤ)-4 = -4 := by omega
      rw [h₁] at dvd
      obtain ⟨z, hz⟩ := dvd
      exact ⟨-z, by nlinarith⟩
    exact Int.le_of_dvd (by decide) pos
  have hR' : R≤5 := by omega
  interval_cases R <;> norm_num at e <;> omega

theorem threshold (z m t n : ℤ)
    (hs : 3*(t+n+z)≤m*t+2*n+z) :
    2*z≤(m-3)*t-n := by nlinarith

theorem finite_index (b c g I : ℤ)
    (hc : 2≤c) (hg : 0≤g) (e : I=b+c+2*g-2) :
    b≤I := by omega

theorem missing_motion (b q m t n Z A B : ℤ)
    (hq : 0<q) (limit : 2*Z≤(m-3)*t-n)
    (moved : b*(2*A+4*B)≤4*q*Z)
    (cost : t*q*m≤b*(A+3*B)) :
    q*(3*t+n)≤b*B := by
  nlinarith only [mul_le_mul_of_nonneg_left limit hq.le, moved, cost]

theorem need_four_cycle (b q t n B : ℤ)
    (hb : 0<b) (hq : 0<q) (ht : 0<t) (hn : 0<n)
    (cost : q*(3*t+n)≤b*B) : 0<B := by
  by_contra! h
  have hp := mul_pos hq (show 0<3*t+n by omega)
  exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos hb.le h)) (hp.trans_le cost)

theorem capacity (b q A B Z m t : ℤ)
    (hb : 0<b) (hq : 0<q) (ha : 0≤A)
    (moved : b*(2*A+4*B)≤4*q*Z)
    (cost : t*q*m≤b*(A+3*B)) : m*t≤3*Z := by
  by_contra! h
  have he := mul_lt_mul_of_pos_left h hq
  nlinarith only [he, moved, cost, mul_nonneg hb.le ha]

theorem all_simple (b I : ℤ) (lb : 2*b-2≤I)
    (ub : 2*I<3*b) (four : 4≤b) : False := by omega

theorem other_sources (b q m t n Z S J L c g : ℤ)
    (hq : 0<q) (limit : 2*Z≤(m-3)*t-n)
    (move : b*J≤4*q*Z+S)
    (loss : b*(J+L)=2*(t*q*m+b*(c+2*g-2))) :
    2*q*(3*t+n)+2*b*(c+2*g-2)≤S+b*L := by
  nlinarith only [mul_le_mul_of_nonneg_left limit hq.le, move, loss]

theorem moves_fixed {α : Type*} (s t : Equiv.Perm α) (x : α)
    (hs : s x=x) (ht : t x=x) :
    (s*t*s⁻¹) x=x := by
  have inv : s⁻¹ x=x := by
    have eq := congrArg (fun y => s⁻¹ y) hs
    simpa using eq.symm
  simp [Equiv.Perm.mul_apply,inv,ht,hs]

#print axioms residual_identity
#print axioms initial_degree
#print axioms cusp_comparison
#print axioms defect_divisible
#print axioms no_extra_rank_zero
#print axioms threshold
#print axioms finite_index
#print axioms missing_motion
#print axioms need_four_cycle
#print axioms capacity
#print axioms all_simple
#print axioms other_sources
#print axioms moves_fixed

end BlockBounds
