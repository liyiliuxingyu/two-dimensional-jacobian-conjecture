import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace PoweredRectangle

section Algebra
variable {K : Type*} [CommRing K]

theorem incidence (a b c x y : K) :
    (x+c)*(y+b) - (b*c-a) = a+b*x+c*y+x*y := by ring

theorem rational_shifts (c dc h dh l x y : K)
    (e : (x+c)*(y+l)=h) (der : dc*(y+l)=dh) :
    dh*x=dc*h-c*dh := by
  linear_combination dc*e - (x+c)*der

theorem denominator_polynomial (a b d da db dd x : K) :
    (da+x*db)*(1+x*d)-(a+x*b)*x*dd =
      (db*d-b*dd)*x^2+(db+da*d-a*dd)*x+da := by ring

theorem denominator_lead (b d db dd : K) :
    (db*d+b*dd)*d-b*d*dd = db*d^2 := by ring

theorem double_root (l m b c h dh : K)
    (e : l*m=h) (s : b*l+c*m=dh) :
    b*l^2-dh*l+c*h=0 := by
  linear_combination l*s - c*e

theorem derivative_identity (b c da db dc x y : K) :
    db*(x+c)+dc*(y+b)-(db*c+b*dc-da) = da+x*db+y*dc := by ring

theorem skew_pair (l m b c h j h' : K)
    (e : l*m=h) (s : b*l+c*m=j+h') :
    (c*m-b*l)^2=j^2+2*h'*j+(h'^2-4*b*c*h) := by
  linear_combination (b*l+c*m+j+h')*s - 4*b*c*e

theorem bracket_pair (j p q l m x y z : K)
    (u : j*x= -l*z) (v : j*y=m*z) :
    j*(p*x+q*y)=(q*m-p*l)*z := by
  linear_combination p*u+q*v

theorem linear_limits (i j k r s : K)
    (a : r+s= -1) (b : i*r+j*s= -k) :
    (i-j)*r=j-k ∧ (i-j)*s=k-i := by
  constructor
  · linear_combination b-j*a
  · linear_combination i*a-b

theorem unequal_centres (i j x y z : K) :
    ((i+j)*z-i*y-j*x)^2-(i+j)^2*(z-x)*(z-y) =
      (i+j)*(i-j)*(x-y)*z+(i*y+j*x)^2-(i+j)^2*x*y := by ring

theorem initial_disc (i j a b : K) :
    ((i+j)*a*b)^2-4*(i*a)*(j*b)*(a*b)=(i-j)^2*a^2*b^2 := by ring

theorem next_coeff (n e l m t : K) (top : t=n^2*l) :
    2*n*(n-e)*l*m-t*m=n*(n-2*e)*l*m := by
  rw [top]
  ring
end Algebra

theorem lift_conflict {F : Type*} [Field F] (z l : F)
    (hz : z ≠ 1) (hl : l ≠ 0) (same : l=z*l) : False := by
  have e : (z-1)*l=0 := by rw [sub_mul,one_mul,← same,sub_self]
  exact mul_ne_zero (sub_ne_zero.mpr hz) hl e

section Degrees

theorem removable (k d u : ℤ) (hk : 0<k)
    (deriv : u-1=d-1) (high : 2*k+d≤k+u) : False := by omega

theorem above_sum (i j k : ℤ) (hi : 0<i) (hj : 0<j) (hk : i+j<k)
    (eq : (k-i)*(k-j)=i*j) : False := by
  have e : k*(k-(i+j))=0 := by nlinarith
  exact (mul_pos (show 0<k by omega) (show 0<k-(i+j) by omega)).ne' e

theorem inside_sum (i j k : ℤ) (hj : j<i) (hk : k<i+j)
    (eq : i*(k-i)=j*(k-j)) : False := by
  have e : (i-j)*(i+j-k)=0 := by nlinarith
  exact (mul_pos (show 0<i-j by omega) (show 0<i+j-k by omega)).ne' e

theorem pole_loss (i j d r s : ℤ) (hj : 1≤j) (hd : 0≤d)
    (loss : s+(i-2)*d≤(i+j-2)*r+(i-j-1)*d) :
    s≤(i+j-2)*r := by
  nlinarith [mul_nonneg (show 0≤j-1 by omega) hd]

theorem exterior (s h n r p q : ℤ)
    (axis : s≤n*r-p-q) (diff : h+n*r-p-q≤2*s+r-2) :
    h-r+2≤s := by omega

theorem full_leading (s h n r : ℤ) (ub : s≤(n-2)*r)
    (deg : h=(n-1)*r) (lb : h-r+2≤s) : False := by nlinarith

theorem next_nonzero (i j e : ℤ) (h : j<i) (s : e≤j) :
    0<i+j-2*e := by omega

theorem same_centre (s h i j r : ℤ) (hj : 2≤j) (hr : 0<r)
    (ub : s<(i-1)*r) (deg : (2*(i+j)-2-j)*r≤2*h)
    (lb : h-r+2≤s) : False := by
  nlinarith [mul_nonneg (show 0≤j-2 by omega) hr.le]

theorem zero_same_centre (s h i j r : ℤ) (hj : 2≤j) (hr : 0<r)
    (ub : s<(i-1)*r) (deg : 2*h=(i+j-1)*r+s)
    (lb : h-r+2≤s) : False := by
  nlinarith [mul_nonneg (show 0≤j-2 by omega) hr.le]

theorem next_leading (s h n r p q : ℤ)
    (deg : 2*h=(2*n-3)*r) (ub : s≤(n-2)*r)
    (diff : h+n*r-p-q≤2*s+r-2) :
    3*r+4≤2*(p+q) := by nlinarith

theorem zero_discriminant (s h n r p q : ℤ)
    (deg : 2*h=(n-1)*r+s) (ub : s≤(n-2)*r)
    (diff : h+n*r-p-q≤2*s+r-2) :
    3*r+4≤2*(p+q) := by nlinarith

theorem both_axes (s h i j r : ℤ) (hj : 2≤j) (hr : 0<r)
    (deg : 2*h=(2*(i+j)-3)*r) (lb : h-r+2≤s) :
    (i-1)*r<s := by
  nlinarith [mul_nonneg (show 0≤j-2 by omega) hr.le]

theorem integer_ratios (a b p q r : ℤ) (ha : 0<a) (hb : 0<b)
    (hp : 0<p) (hq : 0<q) (ep : a*p=r) (eq : b*q=r)
    (lower : 3*r<2*(p+q)) : a=1 ∧ b=1 := by
  have h₁ : p≤r := by nlinarith [mul_nonneg (show 0≤a-1 by omega) hp.le]
  have h₂ : q≤r := by nlinarith [mul_nonneg (show 0≤b-1 by omega) hq.le]
  constructor
  · by_contra h
    nlinarith [mul_nonneg (show 0≤a-2 by omega) hp.le]
  · by_contra h
    nlinarith [mul_nonneg (show 0≤b-2 by omega) hq.le]

theorem three_fibres (d z o p : ℤ)
    (a : 3*z≤d) (b : 3*o≤d) (c : 3*p≤d)
    (budget : 3*d-z-o-p≤2*d-2) : False := by omega
end Degrees

#print axioms incidence
#print axioms rational_shifts
#print axioms denominator_polynomial
#print axioms denominator_lead
#print axioms double_root
#print axioms derivative_identity
#print axioms skew_pair
#print axioms bracket_pair
#print axioms linear_limits
#print axioms unequal_centres
#print axioms initial_disc
#print axioms next_coeff
#print axioms lift_conflict
#print axioms removable
#print axioms above_sum
#print axioms inside_sum
#print axioms pole_loss
#print axioms exterior
#print axioms full_leading
#print axioms next_nonzero
#print axioms same_centre
#print axioms zero_same_centre
#print axioms next_leading
#print axioms zero_discriminant
#print axioms both_axes
#print axioms integer_ratios
#print axioms three_fibres

end PoweredRectangle
