import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace LayerWeights

theorem lower (a l : ℤ) (ha : 1≤a) (hl : 1≤l) (hk : 1<(2*a+1)*l-2) :
    4≤l*(3*a+1)-3 := by
  by_cases he : a=1
  · subst a
    omega
  · have := mul_le_mul_of_nonneg_left hl (show 0≤3*a+1 by omega)
    have h₂ : 2≤a := by omega
    nlinarith

theorem oneIndex (A B i j : ℤ) (hA : 4≤A) (hB : 4≤B)
    (hi : 0≤i) (hj : 0≤j) (hp : 1≤i+j) (hu : i*A+j*B≤5) :
    i=1 ∧ j=0 ∨ i=0 ∧ j=1 := by
  have ha := mul_le_mul_of_nonneg_left hA hi
  have hb := mul_le_mul_of_nonneg_left hB hj
  omega

theorem smallLayer (a l : ℤ) (ha : 1≤a) (hl : 1≤l)
    (hk : 1<(2*a+1)*l-2) (hw : l*(3*a+1)-3≤5) :
    (a=1 ∧ l=2) ∨ (a=2 ∧ l=1) := by
  have hs := mul_le_mul_of_nonneg_left hl (show 0≤3*a+1 by omega)
  have hh : a≤2 := by nlinarith
  rcases (show a=1 ∨ a=2 by omega) with h|h <;> subst a <;> omega

theorem shiftCases (h : ℤ) (hr : h%3=2) (hk : 4 ∣ 3*h+1) : h%12=5 := by
  omega

theorem separation (a h : ℤ) (ha : 1≤a) (hh : 2≤h)
    (he : a=1 → h≠2) (hr : h%3=2) : 9≤(2*a+1)*h+1 := by
  by_cases hz : a=1
  · subst a
    have hh' := he rfl
    omega
  · have ht : 2≤a := by omega
    nlinarith

variable {K : Type*} [Field K]

theorem baseCoeff (b h L w g Y : K)
    (he : b*(h+1)*Y-w*g*L=h*L*w*g) : (h+1)*(b*Y-w*g*L)=0 := by
  linear_combination he

theorem momentSign (n a b x : K) (he : b*(2*a-n+1)*x=n-1-a-2*b*(n-1)) :
    (2*a-n+1)*(1-2*b+b*x)=a*(1-4*b) := by
  linear_combination he

theorem mixed (h w n a z g D : K) (hn : n=2*w+h+1) (ha : 3*a=3*w+h)
    (hu : -n*D + 2*(n-1-2*w)*g*z = 0) :
    n*((3*n-3*a-1)*D+6*(a-n+1+w)*g*z)-6*w*(2*a-n+1)*g*z=0 := by
  subst n
  linear_combination -(3*(2*w+h+1)-3*a-1)*hu + 2*g*z*ha

#print axioms lower
#print axioms oneIndex
#print axioms smallLayer
#print axioms shiftCases
#print axioms separation
#print axioms baseCoeff
#print axioms momentSign
#print axioms mixed

end LayerWeights
