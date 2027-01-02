import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

namespace ShiftSeparation

theorem oddFunctional (j k x y : ℤ) (h : (j-k)*x= -j*y) :
    2*(k-j)*x-2*j*y=0 := by linarith

theorem topPole (k t r : ℤ) (hk : 0<k) (ht : 0≤t) (hr : 0<r) :
    0<k*t+r := by have := mul_nonneg hk.le ht; omega

theorem firstCounter (s : ℚ) (hs : s≠0) :
    (1/s)*s=1 := one_div_mul_cancel hs

theorem shiftedSigns (h i q : ℤ) (hi : q+3≤2*i) (hh : 0<h) :
    q<h+2*i := by omega

theorem weightBalance (x t s : ℝ) :
    (1-x*t)*(1-x*s) - x*(1-t)*(1-s)=(1-x)*(1-x*s*t) := by ring

theorem gap (x c y a b : ℝ) (hx : 0<x) (hc : 0<c) (hy : 0<y)
    (he : x*(y+c)*a+y*b=0) (ha : a*b>0) : False := by
  have hp := mul_pos hx (add_pos hy hc)
  have ht := mul_pos hp ha
  have hu := mul_nonneg hy.le (sq_nonneg b)
  have hs : x*(y+c)*(a*b)+y*b^2=0 := by linear_combination b*he
  linarith

theorem criticalMaximum (x c y z : ℝ) (hx : x<0) (hy : y>0)
    (hc : 0<c) (hz : z≤0) (he : x*(1-x)*z+c*y=0) : False := by
  have h := mul_nonpos_of_nonpos_of_nonneg hx.le (show 0≤1-x by linarith)
  have := mul_nonneg_of_nonpos_of_nonpos h hz
  linarith [mul_pos hc hy]

theorem exampleOne :
    (1+5/24:ℚ)^2*(27/29)*(27/29+1)-3*(1+5/24)*(27/29)+3/4=0 := by norm_num

theorem exampleTwo :
    (1+5/24:ℚ)^2*(16/29)*(16/29+1)-3*(1+5/24)*(16/29)+3/4=0 := by norm_num

theorem firstBound (j k p : ℤ) (hj : 0<j) (hk : 0≤k)
    (hp : 5≤p) (h : (p-1)*k<2*j+1) : k<j := by nlinarith

theorem digits (a c k s v w f : ℤ) (ha : 1<a) (hv : s≤(a-1)*(c-v))
    (hf : (a-1)*f=k-s) (hw : c-v+f≤w) : k≤(a-1)*w := by
  have h1 := mul_le_mul_of_nonneg_left hw (show 0≤a-1 by omega)
  linarith

theorem strictEdge (a m d k w : ℤ) (ha : 1<a) (hm : 0<m)
    (hk : 0<k) (hd : (a-1)*d=m-1) (hw : k≤(a-1)*w) : k*d<m*w := by
  have h := mul_le_mul_of_nonneg_left hw hm.le
  have h1 : (a-1)*(k*d)<(a-1)*(m*w) := by
    nlinarith [congrArg (fun t : ℤ => k*t) hd]
  exact lt_of_mul_lt_mul_left h1 (show 0≤a-1 by omega)

theorem divisor (p m d k y : ℤ) (hd : (p-1)*d=m-1)
    (hy : m*y=k*d) : m ∣ k := by
  refine ⟨k-(p-1)*y, ?_⟩
  linear_combination (p-1)*hy + k*hd

theorem exampleFamily (h b : ℤ) (hn : 3*h+1=2*b) :
    3*(h+1)-2=2*b := by omega

#print axioms oddFunctional
#print axioms topPole
#print axioms firstCounter
#print axioms shiftedSigns
#print axioms weightBalance
#print axioms gap
#print axioms criticalMaximum
#print axioms exampleOne
#print axioms exampleTwo
#print axioms firstBound
#print axioms digits
#print axioms strictEdge
#print axioms divisor
#print axioms exampleFamily

end ShiftSeparation
