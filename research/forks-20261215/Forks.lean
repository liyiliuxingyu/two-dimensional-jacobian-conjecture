import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Forks

-- G203h. N = s*n, K = s*g + N - s - k + 1.
theorem scaled (s n K k g : ℚ) (hs : 0 < s)
    (hK : K = s*g+s*n-s-k+1) :
    2*g+n ≥ 2*k-2 ↔ 2*K+2-s*n ≥ (2*s-2)*(k-2) := by
  change 2*k-2 ≤ 2*g+n ↔ _
  rw [← mul_le_mul_iff_right₀ hs]
  constructor <;> intro h <;> linarith

theorem integral_fork (m a b : ℤ) (hm : 0 < m)
    (h : 2 ≤ 1+m*(a-b)) : 1+m ≤ 1+m*(a-b) := by
  have hb : 1 ≤ a-b := by
    by_contra hn
    have hd : a-b ≤ 0 := by omega
    linarith [mul_nonpos_of_nonneg_of_nonpos hm.le hd]
  linarith [mul_le_mul_of_nonneg_left hb hm.le]

-- G204f. Integral Bezout certificate, valid in every commutative ring.
variable {R : Type*} [CommRing R]
theorem bezout (r : R) :
    (-1602027520*r^2+3267667840*r-1609968004)*(143360*r^2-22976*r-1267)
    + (87610880*r-90072793)*(2621440*r^3-3072000*r^2+309888*r-56363)
    = 7116602292927 := by ring

theorem incompatible [CharZero R] (r : R)
    (h : 143360*r^2-22976*r-1267=0)
    (h' : 2621440*r^3-3072000*r^2+309888*r-56363=0) : False := by
  have e := bezout r
  rw [h, h'] at e
  norm_num at e

-- G206d. Cubic in ascending powers. No division by the leading coefficient.
def disc (A B C D : R) : R :=
  C^2*B^2-4*D*B^3-4*C^3*A-27*D^2*A^2+18*D*C*B*A

theorem multiple (A B C D p : R)
    (h : A+B*p+C*p^2+D*p^3=0) (hd : B+2*C*p+3*D*p^2=0) :
    disc A B C D = 0 := by
  have ha : A=p^2*(C+2*D*p) := by linear_combination h - p*hd
  have hb : B= -2*C*p-3*D*p^2 := by linear_combination hd
  rw [ha, hb]
  unfold disc
  ring

theorem split (A B C D : R) : disc A B C D =
    C*(C*(B^2-4*A*C)+2*A*B*D)-4*B*(D*(B^2-4*A*C))-27*A^2*D^2 := by
  unfold disc
  ring

theorem truncated (A B C D : R) (sq : D^2=0)
    (unit : IsUnit C) (h : disc A B C D = 0) :
    C*(B^2-4*A*C)+2*A*B*D = 0 := by
  rw [split, sq, mul_zero, sub_zero] at h
  have h1 : C*(C*(D*(B^2-4*A*C))) = 0 := by
    linear_combination D*h + (4*B*(B^2-4*A*C)-2*C*A*B)*sq
  have h2 := unit.mul_left_cancel (show C*(C*(D*(B^2-4*A*C))) = C*0 by rw [h1, mul_zero])
  rw [unit.mul_left_cancel (show C*(D*(B^2-4*A*C))=C*0 by rw [h2, mul_zero]),
      mul_zero, sub_zero] at h
  exact unit.mul_left_cancel (h.trans (mul_zero C).symm)

theorem small_slope (a d : ℤ) (ha : 2*a ≤ d) (hd : d ≤ 8) :
    d ≤ 5*d - 9*a + 1 ∨ (a ≥ 2 ∧ d = 2*a) := by omega

-- G207i. A square-zero correction to the midpoint can be omitted.
theorem midpoint (w t m q R₀ L : R) (u : IsUnit w)
    (h : w*(m*(w-t)^2 + R₀) + q*L = 0)
    (e : (w-t)^2=0) (d : (w-t)*q=0) :
    t*R₀ + q*L = 0 := by
  rw [e, mul_zero, zero_add] at h
  have aux : w*((w-t)*R₀) = 0 := by linear_combination (w-t)*h - L*d
  have ar := u.mul_left_cancel (show w*((w-t)*R₀) = w*0 by rw [aux,mul_zero])
  linear_combination h - ar

theorem quarter_order (δ : ℤ) (h : 14 ≤ δ) :
    8 ≤ (2*δ+1)-8 := by omega

-- G204b. Rechecking the cancellation identity without any geometric assumption.
theorem bridge_jump (a c n j : ℤ) (p : (a+c)*j ≤ c*n)
    (q : c*n ≤ (a+c)*(j+1)) :
    (a*(j+1) - min (a*(j+1)) (c*(n-j-1))) +
    (c*(n-j)-min (a*j) (c*(n-j))) = a+c := by
  rw [min_eq_right (by linarith : c*(n-j-1) ≤ a*(j+1)),
      min_eq_left (by linarith : a*j ≤ c*(n-j))]
  ring

end Forks
#print axioms Forks.scaled
#print axioms Forks.integral_fork
#print axioms Forks.bezout
#print axioms Forks.incompatible
#print axioms Forks.multiple
#print axioms Forks.split
#print axioms Forks.truncated
#print axioms Forks.small_slope
#print axioms Forks.midpoint
#print axioms Forks.quarter_order
#print axioms Forks.bridge_jump
