import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShortInterval

theorem averageId (j c d r : ℝ)
    (h : (j+c-d)*r=j+d) : (j+c-d)*(r-1)=2*d-c := by
  linear_combination h

theorem twoIntervals (j k c d r : ℝ) (hlt : j<k) (hp : c<2*d)
    (h : (j+c-d)*r=j+d) (g : (k+c-d)*r=k+d) : False := by
  have h₁ := averageId j c d r h
  have h₂ := averageId k c d r g
  have hz : (k-j)*(r-1)=0 := by linear_combination h₂-h₁
  have he := (mul_eq_zero.mp hz).resolve_left (sub_ne_zero.mpr (ne_of_gt hlt))
  rw [he,mul_zero] at h₁
  linarith

theorem diagonal (A D x : ℝ) (ha : 0<A) (hd : D<A) (hp : 0<D) :
    2*x*D^2 ≥ A*(2*x*A-((A-D)*x^2+(A+D))) := by
  apply le_of_mul_le_mul_left _ ha
  nlinarith [mul_nonneg (sub_nonneg.mpr hd.le) (sq_nonneg (A*x-(A+D))),
             mul_nonneg (add_pos ha hp).le (sq_nonneg D)]

theorem crossBound (K L x y : ℝ) (hk : K^2≤L^2) (hl : 0≤L) :
    2*K*x*y≤L*(x^2+y^2) := by
  have hm : 0≤L-K := by nlinarith
  have hp : 0≤L+K := by nlinarith
  nlinarith [mul_nonneg hm (sq_nonneg (x+y)), mul_nonneg hp (sq_nonneg (x-y))]

theorem endpointSquare (r i s x A B : ℝ) (hi : 0≤i) (hu : i≤r)
    (hr : 0<r) (hs : 0≤s) (ha : x^2≤i*A) (hb : x^2≤(r-i)*B)
    (hy : s=A+B) : 4*x^2 ≤ r*s := by
  have he : r*x^2 ≤ i*(r-i)*s := by
    rw [hy]
    nlinarith [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hu),
               mul_le_mul_of_nonneg_left hb hi]
  apply le_of_mul_le_mul_left _ hr
  nlinarith [mul_nonneg hs (sq_nonneg (r-2*i))]

theorem strictCost (r D A U : ℝ) (hr : 0<r) (hd : 0<D)
    (ha : r*D<A) (hu : r*D<4*U) :
    r^2*D^2<4*U*A := by
  have h := mul_lt_mul hu ha.le (mul_pos hr hd) (by linarith [mul_pos hr hd])
  nlinarith

theorem energy (E S r D A U : ℝ) (he : 0<E) (hs : 4*S≤r^2*E)
    (ha : A*U*E≤D^2*S) (hc : r^2*D^2<4*U*A) : False := by
  nlinarith [mul_lt_mul_of_pos_right hc he, mul_le_mul_of_nonneg_left hs (sq_nonneg D)]

theorem arithmetic (a h r M : ℝ) (ha : 2≤a) (hh : 2≤h)
    (hu : r≤a) (hm : a*h≤M) :
    r*(h/3+1/2)<2*(M-r+1) ∧ r*(h/3+1/2)<4*(M-r+1/2) := by
  constructor <;> nlinarith

#print axioms averageId
#print axioms twoIntervals
#print axioms diagonal
#print axioms crossBound
#print axioms endpointSquare
#print axioms strictCost
#print axioms energy
#print axioms arithmetic

end ShortInterval
