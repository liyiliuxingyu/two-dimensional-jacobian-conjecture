import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.Field.Basic

namespace AxisCubic

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def B (x t : K) : K :=
  4*t^3-2*t+(3-9*t^2)*x+6*t*x^2+(t^2-3)*x^3

def F (l h t : K) : K :=
  6*l*(t^2-1)*(2*t*h^3-3*h^2+1)+(4*t^3-2*t)*h^3+
    (3-9*t^2)*h^2+6*t*h+t^2-3

theorem small_product {a b : K} (ha : 0<a) (ha1 : a<1) (hb : b<1) :
    a*b<1 := by
  exact (mul_lt_mul_of_pos_left hb ha).trans_le (by simpa using ha1.le)

theorem ratio_interval (x t y z : K)
    (ht : 0<t) (ht1 : t<1) (hy : 0<y) (hy1 : y<1)
    (hz : 0<z) (hzt : z<t) (hzU : (2-y^2)*z<y)
    (triple : 2*t=3*y-y^3) (ratio : (1-t*z)*x=t-z) :
    y<x ∧ x<t := by
  have coeff : 0<1-t*z := sub_pos.mpr (small_product ht ht1 (hzt.trans ht1))
  have yc : 0<1-y^2 := by
    rw [pow_two]
    exact sub_pos.mpr (small_product hy hy1 hy1)
  have tc : 0<1-t^2 := by
    rw [pow_two]
    exact sub_pos.mpr (small_product ht ht1 ht1)
  have left : 2*(1-t*z)*(x-y)=(1-y^2)*(y-(2-y^2)*z) := by
    linear_combination 2*ratio+(1+y*z)*triple
  have right : (1-t*z)*(t-x)=z*(1-t^2) := by
    linear_combination -ratio
  constructor
  · apply sub_pos.mp
    apply pos_of_mul_pos_right _ (show 0≤2*(1-t*z) by positivity)
    rw [left]
    exact mul_pos yc (sub_pos.mpr hzU)
  · apply sub_pos.mp
    apply pos_of_mul_pos_right _ coeff.le
    rw [right]
    exact mul_pos hz tc

theorem triple_gap (x y t : K) (hy : 0<y) (hyx : y<x)
    (hx : x<1) (triple : 2*t=3*y-y^3) : 0<3*x-x^3-2*t := by
  have hx0 := hy.trans hyx
  have hy1 := hyx.trans hx
  have pos : 0<3-x^2-x*y-y^2 := by
    nlinarith [small_product hx0 hx hx,small_product hx0 hx hy1,small_product hy hy1 hy1]
  rw [triple]
  convert mul_pos (sub_pos.mpr hyx) pos using 1
  ring

theorem b_split (x t T : K) (he : 2*T=3*x-x^3) :
    4*B x t=x^3*(1-x^2)^3+
      4*(T-t)*(2*(1-x^2)^3+(T-t)*(8*T+4*t+x^3-9*x)) := by
  have ht : T=(3*x-x^3)/2 := by linarith
  rw [ht]
  unfold B
  ring

theorem b_pos (x t : K) (hx : 0<x) (hxt : x<t) (ht : t<1)
    (gap : 0<3*x-x^3-2*t) : 0<B x t := by
  let T := (3*x-x^3)/2
  have he : 2*T=3*x-x^3 := by unfold T; ring
  have hg : 0<T-t := by linarith
  have ho : 0<8*T+4*t+x^3-9*x := by linarith [show 0<x^3 by positivity]
  have hc : 0<1-x^2 := by nlinarith [small_product hx (hxt.trans ht) (hxt.trans ht)]
  have b : 0<4*B x t := by
    rw [b_split x t T he]
    positivity
  linarith

theorem f_scale (x l h t : K) (hinv : x*h=1) :
    x^3*F l h t=6*l*(1-t^2)*(3*x-x^3-2*t)+B x t := by
  unfold F B
  rw [show 1-t^2= -(t^2-1) by ring]
  have p1 : x^3*h=x^2 := by linear_combination (x^2)*hinv
  have p2 : x^3*h^2=x := by linear_combination (x^2*h+x)*hinv
  have p3 : x^3*h^3=1 := by linear_combination (x^2*h^2+x*h+1)*hinv
  linear_combination
    (12*l*t*(t^2-1)+4*t^3-2*t)*p3+
    (3-9*t^2-18*l*(t^2-1))*p2+(6*t)*p1

theorem obstruction (x l h t y z : K)
    (hl : 0<l) (ht : 0<t) (ht1 : t<1) (hy : 0<y) (hy1 : y<1)
    (hz : 0<z) (hzt : z<t) (hzU : (2-y^2)*z<y)
    (triple : 2*t=3*y-y^3) (ratio : (1-t*z)*x=t-z)
    (hinv : x*h=1) : F l h t ≠ 0 := by
  obtain ⟨hyx,hxt⟩ := ratio_interval x t y z ht ht1 hy hy1 hz hzt hzU triple ratio
  have gap := triple_gap x y t hy hyx (hxt.trans ht1) triple
  have b := b_pos x t (hy.trans hyx) hxt ht1 gap
  have tc : 0<1-t^2 := by nlinarith [small_product ht ht1 ht1]
  have p : 0<x^3*F l h t := by
    rw [f_scale x l h t hinv]
    positivity
  intro e
  rw [e, mul_zero] at p
  exact lt_irrefl 0 p

theorem two_marks (r m R p : ℤ) (hr : 0<r) (hm : m+2=3*R)
    (eq : r*m=3*p-1) : r=2 ∨ 3<r := by
  have h : r=3*(r*R-p)-r+1 := by
    linear_combination r*hm-eq
  omega

theorem old_quadratic (x h t : K) (hx : 0<x) (hx1 : x<1)
    (hinv : x*h=1) (gap : 0<3*x-x^3-2*t) : t*(h^2+1)-2*h<0 := by
  have hc : 0<1-x^2 := by nlinarith [small_product hx hx1 hx1]
  have e : -(2*x^2)*(t*(h^2+1)-2*h) =
      (3*x-x^3-2*t)*(1+x^2)+x*(1-x^2)^2 := by
    linear_combination (4*x-2*t*(x*h+1))*hinv
  have g : 0< -(2*x^2)*(t*(h^2+1)-2*h) := by
    rw [e]
    positivity
  by_contra! hn
  exact (not_lt_of_ge (mul_nonpos_of_nonpos_of_nonneg
    (show -(2*x^2)≤0 by nlinarith [sq_nonneg x]) hn)) g

#print axioms small_product
#print axioms ratio_interval
#print axioms triple_gap
#print axioms b_split
#print axioms b_pos
#print axioms f_scale
#print axioms obstruction
#print axioms two_marks
#print axioms old_quadratic

end AxisCubic
