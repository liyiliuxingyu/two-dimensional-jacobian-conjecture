import Mathlib.Tactic.Linarith

namespace OuterRows

theorem parity (j z l k : ℤ) (hj : 2 ≤ j) (hz : 1 ≤ z)
    (hk : k ≤ z) (hl : 4*l=4*z+2-j) (hu : 5*j ≤ 12*z+10) :
    8*z ≤ 20*l ∧ k < 3*l ∧ l ≤ z ∧
    4*l-12*z-5 < -2*j-4*z-2 := by
  omega

theorem parityProjection (j z k h : ℤ) (hj : 2 ≤ j) (hk : 1 ≤ k)
    (hh : h < 2*z) : 3-12*(j+z) < 4*(k-z-h)-3 := by
  omega

theorem shiftBound (t N d k : ℤ) (ht : N-t=2*d) (hd : 0 ≤ d)
    (hk : 2*k ≤ N) : (k-d)*N ≤ k*t := by
  have h := mul_le_mul_of_nonneg_right hk hd
  rw [show t=N-2*d by omega]
  nlinarith

theorem evenInterference (z k r h a : ℤ) (ha : 0 ≤ a)
    (hh : h=4*a+1) (hr : k < r)
    (hc : 4*(r-2*z)-2 ≤ 4*(k-z-h)-1-min (4*z+1) (20*a+5)) :
    9*a+2 ≤ z-(r-k) ∧ h < z-(r-k) := by
  omega

theorem firstThree (l D k z : ℤ) (hl : 3 ≤ l) (hd : D < z)
    (hz : 1 ≤ z) (hk : k ≤ 3) : k < l ∨ k=l ∧ D < 2*z := by
  omega

theorem orderThree (j l D z : ℤ) (ht : 6*l=4*z+2-j)
    (he : 6*D=5*j-2) (hd : D < z) (hz : 1 ≤ z) :
    15*l > 7*z+4 ∧ 2*z < 5*l ∧ 3*j ≠ 7*z+4 := by
  omega

theorem orderFour (j l D z : ℤ) (ht : 8*l=4*z+2-j)
    (he : 8*D=5*j-2) (hd : D < z) (hz : 1 ≤ z) (hj : z < j) :
    30*l > 9*z+6 ∧ 18*l > 5*z+2 ∧
    2*(j+z) > 8*l ∧ 16*l > j+z := by
  omega

theorem orderSix (j l D z a : ℤ) (ht : 12*l=4*z+2-j)
    (he : 12*D=5*j-2) (ha : 9*a+2 ≤ z-D) (hz : 17 ≤ z)
    (hj : 2*z+2 ≤ j) :
    4*(5*a+2) < 3*l ∧ 3*l ≤ z := by
  omega

theorem orderSixOdd (l g : ℤ) (hl : 4 ∣ 6*l)
    (hg : g ∣ 12*l) (hp : 0 < l) (ho : ¬2 ∣ g) :
    2*g ≤ 3*l := by
  rcases hg with ⟨k,hk⟩
  have hk8 : 8 ∣ k := by
    have h8 : 8 ∣ g*k := by omega
    have hr : g%8=1 ∨ g%8=3 ∨ g%8=5 ∨ g%8=7 := by omega
    have hmul := Int.mul_emod g k 8
    rcases hr with h|h|h|h <;> rw [h] at hmul <;> omega
  by_cases h : g ≤ 0
  · omega
  have hk0 : 0 < k := pos_of_mul_pos_right (show 0 < g*k by omega) (by omega)
  have hh := mul_le_mul_of_nonneg_left (show 8 ≤ k by omega) (show 0 ≤ g by omega)
  omega

#print axioms parity
#print axioms parityProjection
#print axioms shiftBound
#print axioms evenInterference
#print axioms firstThree
#print axioms orderThree
#print axioms orderFour
#print axioms orderSix
#print axioms orderSixOdd

end OuterRows
