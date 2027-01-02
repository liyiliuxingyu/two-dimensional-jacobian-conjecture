import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

namespace GroupedEnds

theorem group_bound (n b h E p0 p1 p2 : ℝ)
    (a0 : p0=b+h-2*E) (a1 : p1=4*E) (a2 : p2= -h-2*E)
    (idx : (n-2)*(n-3)*p2 - (n-3)*p1 + 2*p0 ≤ 0) :
    2*b ≤ (n-1)*(n-4)*h + 2*(n-1)*(n-2)*E := by
  rw [a0,a1,a2] at idx
  linarith

theorem positive (p q n : ℤ)
    (table : (2 ≤ q ∧ p=2*q+1 ∧ n=2*q+1) ∨
      (3 ≤ q ∧ p=2*q-2 ∧ n=2*q) ∨ (3 ≤ q ∧ p=2*q-1 ∧ n=2*q)) :
    (n-1)*(n-4) < 4*((p-1)*(q-1)-2) := by
  rcases table with h|h|h <;> rcases h with ⟨hq,rfl,rfl⟩
  · nlinarith
  · nlinarith
  · nlinarith

theorem singular (n A K c E : ℤ)
    (nn : 5 ≤ n) (kk : 4 ≤ K) (cc : c ≤ K) (ep : 0 ≤ E)
    (pos : (n-1)*(n-4)<4*(A-2))
    (ineq : 2*(A-2)*K^2 ≤ (n-1)*(n-4)*(K+c)+2*(n-1)*(n-2)*E) :
    0 < E := by
  by_contra! h
  have eq : E=0 := by omega
  subst E
  have pp : 0 ≤ (n-1)*(n-4) := mul_nonneg (by omega) (by omega)
  have a : (n-1)*(n-4) < (A-2)*K := by
    have : 0 < A-2 := by linarith
    nlinarith
  have b := mul_lt_mul_of_pos_right a (show 0 < 2*K by omega)
  have d := mul_le_mul_of_nonneg_left cc pp
  linarith

theorem nine (b H E : ℤ) (h : H ≤ 2) (e : E ≤ 6)
    (lo : 372-4*H ≤ b) (hi : b ≤ 20*H+56*E) :
    H=2 ∧ E=6 ∧ 364 ≤ b ∧ b ≤ 376 := by omega

theorem early_pair (b i : ℤ)
    (eq : b = 364 + 2*(53-i)) (hb : b ≤ 376) (lt : i<53)
    (res : i%4=2) : i=50 := by omega

theorem twist (m : ℤ) (turns : m=50 ∨ m=53) :
    ¬ 3 ∣ m ∧ 3 ∣ (53-m) := by omega

#print axioms group_bound
#print axioms positive
#print axioms singular
#print axioms nine
#print axioms early_pair
#print axioms twist

end GroupedEnds
