import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DualBudget

theorem otherCenter (M r N i : ℤ) (hN : 2≤N) :
    M-(1+N-i)*(r+1)-(i-2)*(r+1)+r*N<M+r := by nlinarith

theorem chosenCenter (M r N i k : ℤ) (hN : 2≤N) (hk : 0≤k) :
    M-(N-i)*(r+1)-(i+k-1)*(r+1)+k*r+N*r<M+r := by nlinarith

theorem pairs (m l : ℤ) :
    2*(m-1)*2*(m-2)*m+(m-1)*3*l=(m-1)*(4*m*(m-2)+3*l) := by ring

theorem sameLabel (u r : ℤ) :
    u*(u-1)+u-1+3*(r-1) =
    (u-1)*(u-2)+3*(u-1)+3*(r-1) := by ring

theorem fullCost (m l : ℤ) :
    4*m*(m-2)+3*l-3*(2*m+l-4)=2*(2*m-3)*(m-2) := by ring

theorem branches (n u d : ℤ) (h : u=2*d-n+1) (he : (n-1)^2≤u) :
    u-1 ≤ 3*(u-d) := by
  have hr : 0≤(n-2)*(n-3) := by
    rcases le_or_gt n 2 with hl | hl
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  nlinarith

theorem oneCurve (h l b : ℤ) (hh : 3≤h) (hl : 0≤l) (hb : b≤3*l) :
    h*(h-1) ≤ (h+l)*(h+l-1)-2*b := by
  rcases eq_or_lt_of_le hl with he|he
  · subst l
    nlinarith
  · nlinarith [show 1≤l by omega]

theorem fourImpossible (m : ℤ) (hm : 4≤m) :
    2*(2*m-3)*(m-2)<4*((m-1)*(m-2)) := by nlinarith

theorem noPolar (h j m k : ℤ) (hh : 1≤h) (hj : j≤2)
    (hm : m=3*h+j) (hk : k*h≤m-2) : k≤3 := by
  by_contra h0
  nlinarith [show 4≤k by omega]

#print axioms otherCenter
#print axioms chosenCenter
#print axioms pairs
#print axioms sameLabel
#print axioms fullCost
#print axioms branches
#print axioms oneCurve
#print axioms fourImpossible
#print axioms noPolar

end DualBudget
