import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Ring.Basic

namespace EdgePowers

section FormalRows

variable {K : Type*} [CommRing K]

def area (a b c d : K) := a*d-b*c

def vol (a b c d e f g h i : K) := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

theorem critical_rows (a b c d e f g h i r x y : K) :
    vol (r*a+x*d+y*g) (r*b+x*e+y*h) (r*c+x*f+y*i) a b c g h i =
      -x * vol a b c d e f g h i := by
  unfold vol
  ring

theorem eliminate_w (s t j a b c g h i : K) :
    area (j*a-c*s) (j*b-c*t) (j*g-i*s) (j*h-i*t) =
      j * vol s t j a b c g h i := by
  unfold area vol
  ring

theorem differential_product (a b g h u v : K) :
    area a b (u*a+v*g) (u*b+v*h) = v * area a b g h := by
  unfold area
  ring

theorem cancel_one_variable (a b g h t j x y r : K)
    (first : j * area a b g h = -t*x) :
    j * area a b (r*a+y*g) (r*b+y*h) = -(y*t*x) := by
  rw [differential_product,← mul_assoc,mul_comm j y,mul_assoc,first]
  ring

theorem polar_values (f df h j r x y : K)
    (curve : f+x+y=0) (crit : r*df+h*x+j*y=0) :
    (h-j)*x=j*f-r*df ∧ (h-j)*y=r*df-h*f := by
  have xx : (h-j)*x-(j*f-r*df)=(r*df+h*x+j*y)-j*(f+x+y) := by ring
  have yy : (h-j)*y-(r*df-h*f)=h*(f+x+y)-(r*df+h*x+j*y) := by ring
  rw [curve,crit] at xx yy
  exact ⟨sub_eq_zero.mp (by simpa using xx), sub_eq_zero.mp (by simpa using yy)⟩

end FormalRows

theorem five_terms (M a b c L : ℤ) (a0 : 3*a≤M) (b0 : 3*b≤M) (c0 : 3*c≤M)
    (derivative : M+a≤2*L) (growth : 3*L≤2*(a+b+c-2)) : False := by
  omega

theorem larger_root (v r s l : ℕ) (hr : 1≤r) (hs : 1≤s)
    (diff : r≠s) (larger : s≤r) (degree : r+s≤v)
    (divides : r ∣ l) (pos : 0<l) : 2≤r ∧ r+1≤v ∧ r≤l := by
  have := Nat.le_of_dvd pos divides
  omega

theorem all_orders (M a b c l R J D : ℤ)
    (r : 2≤R) (la : l*a≤M-a)
    (ha : (R+1)*a≤M) (hb : (R+1)*b≤M) (hc : (R+1)*c≤M)
    (axis : R*J≤(R-1)*l*a) (gap : D≤M-l*a) :
    a+b+c≤2*(M-J)-D := by
  have hp : 0<R := by omega
  apply le_of_mul_le_mul_left _ hp
  have bd : R*b≤M-a := by
    apply le_of_mul_le_mul_left _ (show 0<R+1 by omega)
    linarith [mul_le_mul_of_nonneg_left hb hp.le]
  have cd : R*c≤M-a := by
    apply le_of_mul_le_mul_left _ (show 0<R+1 by omega)
    linarith [mul_le_mul_of_nonneg_left hc hp.le]
  linarith [mul_le_mul_of_nonneg_left gap hp.le,
    mul_le_mul_of_nonneg_left la (show 0≤R-2 by omega)]

theorem final_gap (p q L d : ℤ)
    (lower : p+q≤2*L-d) (logarithmic : 2*L-d≤p+q-2) : False := by
  omega

#print axioms critical_rows
#print axioms eliminate_w
#print axioms differential_product
#print axioms cancel_one_variable
#print axioms polar_values
#print axioms five_terms
#print axioms larger_root
#print axioms all_orders
#print axioms final_gap

end EdgePowers
