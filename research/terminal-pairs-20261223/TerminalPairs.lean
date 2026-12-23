import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Finset
namespace TerminalPairs

section Ends

theorem endpoint_layer (c i j L r d t b ell : ℤ)
    (hj : 0 ≤ j) (hr : 0 ≤ r) (ht : 0 < t)
    (hL : t=L+c*r) (hd : d=2*t-r) (he : 1 ≤ ell)
    (hb : (2*c-1)*i+2*j+ell+1 ≤ b) :
    (c*i+j)*d-t*b < i*L := by
  rw [hd]
  have h1 := mul_le_mul_of_nonneg_left hb ht.le
  have h2 := mul_nonneg hj hr
  have h3 := mul_pos ht (show 0 < ell+1 by omega)
  have h4 := congrArg (fun x : ℤ => i*x) hL
  nlinarith

theorem no_resonance (S k i h b a L : ℤ)
    (hk : 0 < k) (hL : 0 < L) (hh : h < i*L) (hb : k*i < b)
    (ha : a ≤ k*S-b) : L*a < k*(S*L-h) := by
  have h1 := mul_lt_mul_of_pos_left hh hk
  have h2 := mul_lt_mul_of_pos_left hb hL
  have h3 := mul_le_mul_of_nonneg_left ha hL.le
  nlinarith

theorem linearized {K : Type*} [CommRing K] (p q a b c d u v f g x y h L : K) :
    p*L*(u*f+a*x+q*L*a*g+q*L*b*y)*d+(p*L-h)*a*(c*f+p*L*d*g)
    -(q*L-h)*(a*f+q*L*b*g)*c-q*L*b*(v*f+c*x+p*L*c*g+p*L*d*y) =
    (p*L*u*d+(p-q)*L*a*c-q*L*b*v)*f+
    (p*L*a*d-q*L*b*c)*(x+((p+q)*L-h)*g) := by ring

theorem paired_degrees (A C c k : ℤ) (hc : c=A+C+1) (hk : k=2*c-1) :
    k*C+(k*A-c)=2*(c-1)^2-1 ∧ 2*(k*C+(k*A-c))=k^2-2*k-1 := by
  rw [hk, hc]
  constructor <;> ring

theorem half_a (c A L m s : ℤ) (hl : 0 < L) (hc : L < c)
    (ha : 0 ≤ A) (hm : L*m ≤ (2*c-1)*A-c)
    (hs : c*A ≤ L*(s+1)) : m ≤ 2*s := by
  by_contra! h0
  nlinarith [mul_le_mul_of_nonneg_left (show 2*s+1 ≤ m by omega) hl.le]

theorem half_c (c w m s : ℤ) (hw : 2 ≤ w) (hm : m ≤ (2*c-1)*w)
    (hs : c*w ≤ s+1) : m ≤ 2*s := by nlinarith

theorem total_degree (c C : ℤ) (hc : 6 ≤ c) (hs : C < c-1) :
    c*C < 2*(c-1)^2-1 := by
  nlinarith [mul_pos (show 0 < c by omega) (sub_pos.mpr hs)]

end Ends


section Regular

theorem positive_kernel (t v u : ℚ) :
   (1-t*u)*(1-2*t*v+t^2)-(1-t*v)*(1-2*t*u+t^2)
      = t*(1-t^2)*(u-v) := by ring

theorem strict_kernel (t v u : ℚ) (ht : 0 < t) (hb : t < 1) (hu : v < u) :
   (1-t*v)*(1-2*t*u+t^2)<(1-t*u)*(1-2*t*v+t^2) := by
  apply sub_pos.mp
  rw [positive_kernel]
  exact mul_pos (mul_pos ht (by nlinarith)) (sub_pos.mpr hu)

theorem rotated_real (x y t : ℚ) (h : x^2+y^2=1) :
    x*(1-t*(x^2-y^2))-2*t*x*y^2 = (1-t)*x := by
  linear_combination -t*x*h

theorem width (m g s R v : ℤ) (hs : m ≤ 2*s) (hg : s < g)
    (hr : R=m-g) (hv : 2*v ≤ R) : 2*v<g ∧ g+2*v ≤ 2*s := by omega

theorem scaled_denominator (d h v n p b : ℤ) (he : p*b=v*d+n) :
    h*d+n-d*(h-v)=p*b := by nlinarith

theorem gain (d b a r p : ℤ) (ha : 0 < a) (hr : r < a*d)
    (hp : d ≤ b*p) : r < (a*b)*p := by
  nlinarith [mul_le_mul_of_nonneg_left hp ha.le]

end Regular


section Interval

theorem strict_window (x p v : ℚ) (hx : 0 < x)
    (hl : 2*(p-1) < (2*v+1)*x) (hu : v*x < p) :
    0 < p/x-v ∧ p/x-v < 1/2+1/x := by
  constructor
  · apply sub_pos.mpr
    exact (lt_div_iff₀ hx).mpr hu
  · field_simp
    nlinarith

theorem at_most_one_divisor (p q x h b : ℚ)
    (hh : 0 < h) (hx : 0 < x) (hb : b ≤ h) (hp : h < p) (hq : x < q) :
    b*x < p*q := by
  nlinarith [mul_pos (sub_pos.mpr (lt_of_le_of_lt hb hp)) hx,
    mul_pos (lt_trans hh hp) (sub_pos.mpr hq)]

theorem high_interval (p x : ℚ) (hx : 0 < x) (hp : x < p) (hu : 25*p ≤ 36*x) :
    1 < p/x ∧ p/x < 3/2 := by
  constructor
  · exact (lt_div_iff₀ hx).mpr (by linarith)
  · exact (div_lt_iff₀ hx).mpr (by linarith)

end Interval


section Multiple

theorem jet_count (a b r h : ℤ) (ha : 0 < a) (hb : 3 ≤ b)
    (hx : a ≤ h - 2*r) (hc : (b-2)*a ≤ 2*r-2) :
    (b+1)*a ≤ 2*h-4 := by
  nlinarith [mul_nonneg (show 0 ≤ b-3 by omega) ha.le]

theorem phase_gap {K : Type*} [CommRing K] (h n a b : K) :
    (a*(n+h)^2+b)-(a*n^2+b)=h*(2*n+h)*a := by ring

theorem one_missing_phase {K : Type*} [Field K] (h n t : K)
    (hc : (2 : K) ≠ 0) (hn : 2*n+h = 0) (ht : 2*t+h=0) : n=t := by
  exact mul_left_cancel₀ hc (add_right_cancel (hn.trans ht.symm))

theorem reciprocal_primitive {K : Type*} [Field K] (h u d : K)
    (hu : u ≠ 0) (hh : h-u ≠ 0) :
    u*(d/u+d/(h-u))=h*(d/(h-u)) := by
  field_simp
  ring

theorem second_primitive {K : Type*} [Field K] (h u d : K)
    (hu : u ≠ 0) (hh : h-u ≠ 0) :
    (h-u)*(u*(d/u+d/(h-u)))=h*d := by
  rw [reciprocal_primitive h u d hu hh]
  field_simp

theorem order_at_distinct_point {K : Type*} [Field K] (n h a x : K)
    (hn : n ≠ 0) (ha : a ≠ 0) (hx : x ≠ 0) :
    h*0-x*(n*a) ≠ 0 := by
  simpa using neg_ne_zero.mpr (mul_ne_zero hx (mul_ne_zero hn ha))

theorem total_order {ι : Type*} (Y : Finset ι) (j : ι → ℕ) (b h : ℕ)
    (hp : ∀ y ∈ Y, b ≤ j y + 1)
    (hd : (∑ y ∈ Y, (j y + 2)) + 2 ≤ h) :
    Y.card*(b+1)+2 ≤ h := by
  have he : Y.card*(b+1) ≤ ∑ y ∈ Y, (j y+2) := by
    have h0 : (∑ _y ∈ Y, (b+1)) ≤ ∑ y ∈ Y, (j y+2) := by
      exact Finset.sum_le_sum (fun y hy => by have := hp y hy; omega)
    simpa using h0
  omega

end Multiple

section Force

theorem asymmetric_layer (c i j L r d t b : ℤ)
    (hj : 0 ≤ j) (hr : 0 ≤ r) (ht : 0 < t)
    (hL : t=L+c*r) (hd : d=2*t-r)
    (hb : (2*c-1)*i+2*j+1 ≤ b) :
    (c*i+j)*d-t*b ≤ i*L-t := by
  rw [hd]
  have h1 := mul_le_mul_of_nonneg_left hb ht.le
  have h2 := mul_nonneg hj hr
  have h3 := congrArg (fun x : ℤ => i*x) hL
  nlinarith

theorem radial {K : Type*} [CommRing K] (x f L q k z : K)
    (hc : L*z = -k*f) : x*f+q*L*z=f*(x-k*q) := by
  rw [mul_assoc q L z,hc]
  ring

theorem radial_coefficient {K : Type*} [Field K] (k q d v f a : K)
    (hd : d ≠ 0) (hv : v ≠ 0) (hf : f ≠ 0)
    (hc : f*((k*q-d*v)*a-k*q*a) = 0) : a=0 := by
  have he : -f*d*v*a = 0 := by linear_combination hc
  exact (mul_eq_zero.mp he).resolve_left
    (mul_ne_zero (mul_ne_zero (neg_ne_zero.mpr hf) hd) hv)

theorem prefix_after_force (k c i b L d t : ℤ)
    (hL : 0 < L) (ht : 0 < t) (hd : 0 < d) (hc : 0 < c)
    (hk : c ≤ k) (hi : d+t ≤ i*L) (hb : k*i < b) : c*d<L*b := by
  nlinarith [mul_lt_mul_of_pos_right hb hL,
    mul_lt_mul_of_pos_left (show d < i*L by omega) (show 0 < k by omega),
    mul_le_mul_of_nonneg_right hk hd.le]

theorem new_cut (c k D h P L : ℤ) (hc : 4 ≤ c) (hk : k=2*c-1)
    (hd : 2*D=k^2-2*k-1) (he : D=P*(h*L))
    (hh : 0 < h*L) (hp : k < P) : h*L<c ∧ D<P^2 := by
  have h0 := mul_lt_mul_of_pos_right hp hh
  have h1 := mul_pos (show 0 < k by omega) (sub_pos.mpr hp)
  constructor
  · by_contra! h
    nlinarith [mul_le_mul_of_nonneg_left h (show 0 ≤ k by omega)]
  · nlinarith [sq_nonneg (P-k)]

end Force

#print axioms endpoint_layer
#print axioms no_resonance
#print axioms linearized
#print axioms paired_degrees
#print axioms half_a
#print axioms half_c
#print axioms total_degree
#print axioms positive_kernel
#print axioms strict_kernel
#print axioms rotated_real
#print axioms width
#print axioms scaled_denominator
#print axioms gain
#print axioms strict_window
#print axioms at_most_one_divisor
#print axioms high_interval
#print axioms jet_count
#print axioms phase_gap
#print axioms one_missing_phase
#print axioms reciprocal_primitive
#print axioms second_primitive
#print axioms order_at_distinct_point
#print axioms total_order
#print axioms asymmetric_layer
#print axioms radial
#print axioms radial_coefficient
#print axioms prefix_after_force
#print axioms new_cut

end TerminalPairs
