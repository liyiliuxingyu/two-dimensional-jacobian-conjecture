import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Pyramid

section Algebra
variable {K : Type*} [CommRing K]

theorem affine_kernel (u v : K) :
    (u+v-1)+(-u)+(-v)+1=0 ∧ -u+u=0 ∧ -v+v=0 := by
  constructor
  · ring
  · constructor <;> ring

theorem hessian (u v : K) :
    (u^2-u)*(v^2-v)-(u*v)^2=u*v*(1-u-v) := by ring

theorem hessian_injective (a b c x y : K) (hx : a*x+b*y=0) (hy : b*x+c*y=0) :
    (a*c-b^2)*x=0 ∧ (a*c-b^2)*y=0 := by
  constructor
  · linear_combination c*hx - b*hy
  · linear_combination a*hy - b*hx

theorem cubic_jet (b c u v : K) (e : 2*b*u+c*v^2=0) :
    6*(b*u*v)+c*v^3= -2*c*v^3 := by
  linear_combination 3*v*e

theorem convex_gap (a b c l m n : K) :
    (c-b)*(l*a^2+m*a+n)+(b-a)*(l*c^2+m*c+n)
      -(c-a)*(l*b^2+m*b+n) = l*(b-a)*(c-b)*(c-a) := by ring
end Algebra

theorem higher_bound (x : ℕ → ℤ) (M L S : ℤ) (h : L≤S)
    (start : x 1=M-L)
    (step : ∀ j : ℕ, 1≤j → x (j+1)+L≤max M (x j+S))
    (j : ℕ) (hj : 1≤j) :
    x j≤M+((j:ℤ)-1)*S-(j:ℤ)*L := by
  induction j, hj using Nat.le_induction with
  | base => simp [start]
  | succ n hn ih =>
    have hn' : 1≤(n:ℤ) := by omega
    have lb : 0≤(n:ℤ)*(S-L) := mul_nonneg (by omega) (by omega)
    have u := step n hn
    rw [max_def] at u
    push_cast
    split at u <;> linarith

theorem second_rank (L r D p q : ℤ)
    (d : 2*r≤D) (e : D≤L) (upper : 2*L-r≤p+q-2) :
    3*L<2*(p+q) := by omega

theorem third_rank (L r D p q : ℤ) (hr : 0<r)
    (d : 3*r≤D) (e : D≤L) (upper : 2*L-2*r≤p+q-2) :
    L<2*L-2*r ∧ 4*L<3*(p+q) ∧ 2*L-D<p+q := by omega

theorem two_axes (L p q : ℤ)
    (bound : 3*L<2*(p+q)) (big : 2*q≤p) :
    L<p := by omega

theorem column_costs (L p q : ℤ) (bound : 3*L<2*(p+q))
    (p2 : p<2*q) (q2 : q<2*p) :
    L<2*p ∧ L<2*q ∧ 2*L<p+2*q ∧ 2*(L-p)<q := by omega

theorem small_apex (L D p q : ℤ) (low : p≤L) (high : 4*L<3*(p+q))
    (together : 2*L-D<p+q) :
    L-D<q ∧ p<3*q ∧ L<3*q := by omega

theorem alternating_pairs (A B C D p q L t i j k m : ℤ)
    (hi : i<j) (hj : j<k) (hk : k<m)
    (hp : 0<p) (hq : 0<q)
    (hA : 1≤A) (hB : 1≤B) (hC : 1≤C) (hD : 1≤D)
    (lim : 4*L<3*(p+q))
    (lc : C*q≤L) (ld : D*q≤L)
    (left : A*p+i*t=C*q+j*t)
    (middle : C*q+j*t=D*q+k*t)
    (right : D*q+k*t=B*p+m*t) :
    C=D ∧ t=0 ∧ A=B := by
  have cc : q≤C*q := by nlinarith [mul_nonneg (show 0≤C-1 by omega) hq.le]
  have dd : q≤D*q := by nlinarith [mul_nonneg (show 0≤D-1 by omega) hq.le]
  have aa : p≤A*p := by nlinarith [mul_nonneg (show 0≤A-1 by omega) hp.le]
  have bb : p≤B*p := by nlinarith [mul_nonneg (show 0≤B-1 by omega) hp.le]
  have tz : t=0 := by
    rcases lt_trichotomy t 0 with neg|zero|pos
    · have lt := mul_lt_mul_of_neg_right hi neg
      have lt' := mul_lt_mul_of_neg_right hj neg
      have two : C+1≤D := by
        by_contra h
        have := mul_le_mul_of_nonneg_right (show D≤C by omega) hq.le
        linarith
      have := mul_le_mul_of_nonneg_right two hq.le
      linarith
    · exact zero
    · have lt := mul_lt_mul_of_pos_right hk pos
      have lt' := mul_lt_mul_of_pos_right hj pos
      have two : D+1≤C := by
        by_contra h
        have := mul_le_mul_of_nonneg_right (show C≤D by omega) hq.le
        linarith
      have := mul_le_mul_of_nonneg_right two hq.le
      linarith
  subst t
  simp only [mul_zero,add_zero] at left middle right
  exact ⟨mul_right_cancel₀ hq.ne' middle,rfl,
    mul_right_cancel₀ hp.ne' (left.trans (middle.trans right))⟩

#print axioms affine_kernel
#print axioms hessian
#print axioms hessian_injective
#print axioms cubic_jet
#print axioms convex_gap
#print axioms higher_bound
#print axioms second_rank
#print axioms third_rank
#print axioms two_axes
#print axioms column_costs
#print axioms small_apex
#print axioms alternating_pairs

end Pyramid
