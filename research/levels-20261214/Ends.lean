import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Numerical consequences of A31, A33, A35, A36, A38 and G54.
   The hypotheses encode geometric or combinatorial inputs. -/
namespace Ends

theorem minimum (r H : ℤ) (a : 8 ≤ H) (b : 4 ≤ r-H)
    (e : 2*r-H ≤ 16) : H = 8 ∧ r = 12 := by omega

theorem terminal (m n : ℤ) (hm : 2 ≤ m) (hn : m ≤ n)
    (bound : 3*(m+n)-1 ∣ 5*m ∨ 3*(m+n)-1 ∣ 5*n) :
    2*n = 3*m-1 := by
  have hS : 5*m < 3*(m+n)-1 := by omega
  rcases bound with ⟨k,h⟩ | ⟨k,h⟩
  · have pos : 0 < k := by
      by_contra! hk
      have := mul_nonpos_of_nonneg_of_nonpos (by omega : 0 ≤ 3*(m+n)-1) hk
      omega
    have := mul_le_mul_of_nonneg_left (by omega : 1 ≤ k) (by omega : 0 ≤ 3*(m+n)-1)
    nlinarith
  · have pos : 0 < k := by
      by_contra! hk
      have := mul_nonpos_of_nonneg_of_nonpos (by omega : 0 ≤ 3*(m+n)-1) hk
      omega
    by_cases h1 : k = 1
    · rw [h1, mul_one] at h
      omega
    · have := mul_le_mul_of_nonneg_left (by omega : 2 ≤ k) (by omega : 0 ≤ 3*(m+n)-1)
      nlinarith

theorem contactWeight (m n j d : ℚ) (hm : m = 2*j+1) (hn : n = 3*j+1)
    (hd : 12*n*d = 4*n-1) : 4*n*d = 2*m-1 ∧ 4*n*d-n = j := by
  constructor <;> linarith

theorem jet (a b c t : ℚ) (h : (b+c*t)-2*a-t*c = 0) :
    2*a=b := by linarith

theorem genera (m n j gf gg : ℤ) (hm : m = 2*j+1) (hn : n = 3*j+1)
    (hf : 2*gf-2 = 4*m-2*(n+1)-2) (hg : 2*gg-2 = 4*n-3*(m+1)) :
    gf = j ∧ gg = 3*j ∧ 2*m-1-(n+1) = j-1 ∧ 2*m-1-(m+1) = m-2 := by
  omega

theorem cuspEquality (b : ℤ) (gap : 6 ≤ b)
    (hodge : 2*(b-4)-4 ≤ 0) : b = 6 := by omega

#print axioms minimum
#print axioms terminal
#print axioms contactWeight
#print axioms jet
#print axioms genera
#print axioms cuspEquality
end Ends
