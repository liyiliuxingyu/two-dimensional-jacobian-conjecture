import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

namespace TripleCounts

theorem kernel (n j : ℝ) :
    (n-1)*(n-2)*(j*(j-1))-8*(n-1)*j+36 =
    2*(n-1)*(n-6)*j+36-(n-1)*(n-2)*(j*(3-j)) := by ring

theorem rank_cost (r a : ℤ) :
    6*(r-1)=3*((2*r+1)-3) ∧
    6*(a-1)+3=3*((2*a+2)-3) ∧
    6*(a-2)=2*(3*((a+1)-3)) := by omega

theorem hodge (n k p q b M N E : ℝ)
    (nn : 6 ≤ n)
    (one : 3*((p+q+1)*k-2) ≤ M)
    (two : N ≤ 9*E)
    (idx : 2*(n-1)*(n-6)*M+36*b ≤ (n-1)*(n-2)*N) :
    6*(n-1)*(n-6)*((p+q+1)*k-2)+36*b ≤ 9*(n-1)*(n-2)*E := by
  have u := mul_le_mul_of_nonneg_left one
    (show 0 ≤ 2*(n-1)*(n-6) from
      mul_nonneg (by linarith) (by linarith))
  have v := mul_le_mul_of_nonneg_left two
    (show 0 ≤ (n-1)*(n-2) from
      mul_nonneg (by linarith) (by linarith))
  linarith

theorem necessary (n k p q b E : ℝ) (nn : 6 ≤ n)
    (kp : 1 ≤ k) (bb : 0 < b)
    (shape : 3*(n-2) ≤ 2*(p+q-1))
    (bound : 6*(n-1)*(n-6)*((p+q+1)*k-2)+36*b ≤ 9*(n-1)*(n-2)*E) :
    (n-6)*k < E := by
  have base : 3*(n-2)*k ≤ 2*((p+q+1)*k-2) := by
    nlinarith [mul_le_mul_of_nonneg_right shape (show 0≤k by linarith)]
  have a := mul_le_mul_of_nonneg_left base
    (show 0 ≤ 3*(n-1)*(n-6) from mul_nonneg (by linarith) (by linarith))
  by_contra! h
  have b' := mul_le_mul_of_nonneg_left h
    (show 0 ≤ 9*(n-1)*(n-2) from mul_nonneg (by linarith) (by linarith))
  linarith

theorem impossible (n k E : ℤ) (nn : 8 ≤ n) (kp : 1 ≤ k)
    (budget : E ≤ n-6 ∨ (2 ≤ k ∧ E ≤ n-4))
    (nec : (n-6)*k < E) : False := by
  rcases budget with h | ⟨a,b⟩
  · nlinarith
  · nlinarith

#print axioms kernel
#print axioms rank_cost
#print axioms hodge
#print axioms necessary
#print axioms impossible

end TripleCounts
