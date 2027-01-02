import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace UniversalRows

theorem seriesTerm (m n k d j : ℤ)
    (h : (6+n)*m+(k-2)*(m-3)<(d-m+n*d)*(m-3)) :
    (4*m+6+n*m+j*(m-3))+k*(m-3)<(d-m+n*d+j)*(m-3) := by
  linarith

theorem affine53 (u : ℚ) (hu : u ≠ 0) (he : u^2-18225/28*u=0) :
    u=18225/28 := by
  have hs : u*(u-18225/28)=0 := by linear_combination he
  exact sub_eq_zero.mp ((mul_eq_zero.mp hs).resolve_left hu)

theorem leadingAtThree :
    (10562389875/43904:ℚ)-14282476875/43904*3+1793613375/21952*3^2 = 0 := by
  ring

theorem derivativeAtThree :
    (-14282476875/43904:ℚ)+2*1793613375/21952*3 = 7240883625/43904 := by
  ring

theorem precision (n : ℤ) (h : 44<n) : 2*6 < n-32 := by omega

theorem recurrence (m n i j z t : ℤ) (hw : (m-3)*z+3*m*t ≤ i*m)
    (hm : m ≥ 4) (ht : t ≥ 0)
    (hp : (m-3)*j ≤ m*(n-i)) :
    (m-3)*(j+z+t) ≤ m*n := by
  nlinarith [mul_nonneg (show 0≤2*m+3 by omega) ht]

theorem positiveDegree (a b c d e n : ℤ) (hc : 1 ≤ c)
    (ha : a ≤ e) (hb : b ≤ e-1) (hs : e*c ≤ d*n) :
    a*(c-1)+b ≤ d*n-1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hc)]

theorem four (c d n : ℤ) (hc : 1≤c) (hd : 4*c<d) (hn : 1≤n) :
    (4*n+1)*c-1-n*d < c-1 ∧ 3-d+c-1<0 := by
  constructor
  · nlinarith [mul_pos (show 0<n by omega) (show 0<d-4*c by omega)]
  · omega

theorem five (c d n : ℤ) (hs : 5*c<2*d) (hn : 1≤n) :
    5*n*c-2-2*n*d < -2 := by
  nlinarith [mul_pos (show 0<n by omega) (show 0<2*d-5*c by omega)]

theorem tail (k n : ℤ) (hk : 2*k≤5*n-3) : n/2 ≤ 3*n-2-k := by omega

theorem constantFive (z : ℚ) :
    (216*3^2-120*3+16)*(z+15)/1120=10*(z+15)/7 := by ring

#print axioms seriesTerm
#print axioms affine53
#print axioms leadingAtThree
#print axioms derivativeAtThree
#print axioms precision
#print axioms recurrence
#print axioms positiveDegree
#print axioms four
#print axioms five
#print axioms tail
#print axioms constantFive

end UniversalRows
