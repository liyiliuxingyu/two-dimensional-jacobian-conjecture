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

section Early

theorem below_translation (c L r i d t : ℤ) (ht : t=L+c*r)
    (hd : d=2*t-r) (hr : 0 < r) (hi : 2 ≤ i) :
    t-i*r<d-t ∧ d*i+t*(1-2*i)=t-i*r ∧ t-i*r=L+(c-i)*r := by
  rw [hd, ht]
  have h0 := mul_le_mul_of_nonneg_right hi hr.le
  constructor
  · nlinarith
  constructor <;> ring

theorem cannot_divide_two (L c : ℤ) (hl : 1 < L)
    (hd : L ∣ 2*(c-1)^2-1) : ¬ L ∣ c-2 := by
  intro hc
  have he : 2*(c-1)^2-1 - (c-2)*(2*c) = 1 := by ring
  have h : L ∣ 1 := he ▸ dvd_sub hd (dvd_mul_of_dvd_left hc (2*c))
  exact (not_le.mpr hl) (Int.le_of_dvd (by norm_num) h)

theorem k_invertible (c k L a : ℤ)
    (hk : k=2*c-1) (he : 2*(c-1)^2-1=L*a) :
    k*(k-2)-2*L*a=1 := by
  rw [hk]
  linear_combination 2*he

theorem no_early_resonance (k L x h y : ℤ)
    (hb : k*x-L*y=1) (hh : ¬ L ∣ h) : ¬ L ∣ k*h := by
  intro hk
  apply hh
  obtain ⟨v,hv⟩ := hk
  refine ⟨x*v-y*h, ?_⟩
  linear_combination -h*hb+x*hv

theorem transfer_shift (i l r t d : ℤ) (hd : d=2*t-r) :
    d*l+t*(1-2*i)=(t-i*r)+d*(l-i) := by rw [hd]; ring

def polyN (c x : ℚ) : ℚ :=
    45*(c-1)*(2*c-3)*x^2+30*(c-1)*(2*c-3)*(2*c-1)*x
       -8*c^4+12*c^3+42*c^2-53*c+15

theorem a_two (c x : ℚ) (hc : 4 ≤ c) :
    let u := 2/c
    let m := (2*c+3*x-1)/(2*c)
    let n := (4*c^2+20*c*x+15*x^2-10*x-1)/(4*c*(c+1))
    let a := (2-1/c)*m/6;
    -( (u-2)*a^2/2+(u-2)*(u-3)*m*a/6+(u-2)*(u-3)*(u-4)*n/120 ) =
      (c-1)*(2*c-1)*polyN c x/(720*c^5*(c+1)) := by
  dsimp [polyN]
  have hc0 : 0 < c := by linarith
  field_simp
  ring

theorem mu_three (c : ℚ) :
    polyN c (1/3) = -4*c*(2*c^3-13*c^2+17*c-8) := by
  unfold polyN
  ring

theorem monotone_N (c x y : ℚ) (hc : 4 ≤ c) (hx : 0 < x) (hy : x < y) :
    polyN c x < polyN c y := by
  apply sub_pos.mp
  have h0 : polyN c y-polyN c x =
      (c-1)*(2*c-3)*(y-x)*(45*(x+y)+30*(2*c-1)) := by unfold polyN; ring
  rw [h0]
  exact mul_pos (mul_pos (mul_pos (by linarith) (by linarith)) (by linarith)) (by linarith)

end Early

section Inverses

theorem multiples (P c w t : ℤ) (hp : P=c+w-1) (hl : c+1<t*w)
    (hu : t*w<P) : (t-1)*w<c ∧ c<t*w := by constructor <;> nlinarith

theorem second_case (c p w : ℤ) (hw : w=p-c+1)
    (hl : 3*c<2*p) (hh : p<2*c-3) :
    c+1<2*w ∧ 2*w+1<p ∧ c< p := by omega

theorem leading_second {K : Type*} [Field K] (z a b : K) (hz : 2*z ≠ 0)
    (hz1 : 2*z-1 ≠ 0) (haz : z-1 ≠ 0) (ha : a ≠ 0)
    (he : 2*z*((2*z-1)*b+(2*z-1)*(z-1)*a^2)=0) : b ≠ 0 := by
  intro hb
  rw [hb,mul_zero,zero_add] at he
  exact mul_ne_zero hz (mul_ne_zero (mul_ne_zero hz1 haz) (pow_ne_zero 2 ha)) he

theorem interval_bounds (P c U : ℤ)
    (hc : 100 ≤ c) (hl : 3*c < 2*P) (hu : 20*P < 31*c)
    (hx : 3*P-4 < 4*U) (hy : 5*U < 4*P) :
    2*(P-c+1)+1 < U ∧ 0 < 2*U-P ∧ 2*U-P < 2*(P-c+1)+1 := by
  omega

theorem inverse_exchange (c P R U : ℤ) (hc : 0 < c) (hp : c < P)
    (hr : 0 < R) (hb : R < c) (h : c*(U+1)=1+(c-R)*P) :
    0 ≤ U ∧ U < P := by
  have hx := mul_pos (sub_pos.mpr hb) (lt_trans hc hp)
  have hy := mul_pos hr (lt_trans hc hp)
  constructor
  · by_contra! hl
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hc.le (show U+1 ≤ 0 by omega)]
  · by_contra! hu
    nlinarith [mul_le_mul_of_nonneg_left hu hc.le]

theorem fourth_factor {K : Type*} [CommRing K] (s x z : K) :
    s*(x*(s-x)-z*(s-z))=s*(x-z)*(s-x-z) := by ring

theorem rational_lift {K : Type*} [CommRing K] (s x y t k q : K)
    (hk : t*x*y-s*(x+y)=k*q) : (t*x-s)*(t*y-s)=s^2+t*k*q := by
  linear_combination t*hk

end Inverses

section Projections

theorem short_residue (a b T : ℤ) (hlo : -T < a-b) (hhi : a-b < T)
    (hd : T ∣ a-b) : a=b := by
  obtain ⟨n,hn⟩ := hd
  have ht : 0 < T := by omega
  rcases lt_trichotomy n 0 with he | he | he
  · have h1 := mul_le_mul_of_nonneg_left (show n ≤ -1 by omega) ht.le
    nlinarith
  · rw [he, mul_zero] at hn
    omega
  · have h1 := mul_le_mul_of_nonneg_left (show 1 ≤ n by omega) ht.le
    nlinarith

theorem convolution_lift (a b r h T : ℤ)
    (ha : -r ≤ a ∧ a ≤ r) (hb : -r ≤ b ∧ b ≤ r)
    (hr : 2*r ≤ h) (ht : h < T) (he : T ∣ a-b) : a=b :=
   short_residue a b T (by omega) (by omega) he

theorem slice_projection (v w p : ℤ) (hv : 1 ≤ v ∧ v < p)
    (hw : 1 ≤ w ∧ w < p) (he : p ∣ v-w) : v=w :=
   short_residue v w p (by omega) (by omega) he

theorem matrix_binary (a b c d : ℤ) (ha : 0 ≤ a ∧ a ≤ 1)
    (hb : 0 ≤ b ∧ b ≤ 1) (hc : 0 ≤ c ∧ c ≤ 1) (hd : 0 ≤ d ∧ d ≤ 1)
    (he : a-b=c-d) (h : a ≠ b) : a=c ∧ b=d := by omega

theorem coprime_sizes (P Q u v : ℕ) (hg : P.Coprime Q)
    (he : u*Q+v*P=P*Q) (hu : 0<u) (hb : u<P) : False := by
  have hd : P ∣ u*Q := by
    have he1 : P ∣ u*Q+v*P := by rw [he]; exact dvd_mul_right P Q
    exact (Nat.dvd_add_left (dvd_mul_left P v)).mp he1
  exact (not_le.mpr hb) (Nat.le_of_dvd hu (hg.dvd_of_dvd_mul_right hd))

theorem gcd_cutoff (m L k c i j : ℤ)
    (hm : L*m ≤ c-1) (hl : 0 < L) (hk : k=2*c-1)
    (hj : k < (i+1)*L) (hp : 0 < c)
    (h : j ≤ m) : j ≤ i := by
  by_contra! hc
  have h0 := mul_le_mul_of_nonneg_left (show i+1 ≤ m by omega) hl.le
  nlinarith

theorem cross_terms {K : Type*} [CommRing K] (a b c d : K) :
    (a+b)*(c+d)-a*c-b*d=a*d+b*c := by ring

theorem descent_scaling (a t D S T j : ℚ) (ha : a ≠ 0) :
    (a*t)/(a*D)*(a*S*(a*T)/(a*j))=a*(t/D*(S*T/j)) := by
  by_cases hD : D=0
  · simp [hD]
  by_cases hj : j=0
  · simp [hj]
  field_simp

end Projections
section HigherOrder

theorem root_move (D n a b e W : ℚ)
    (hb : D*b=D*(D+1)*a^2/2+a*e-W) :
    D*(b+(n-1)*a^2/2)=D*(D+n)*a^2/2+a*e-W := by
  linear_combination hb

theorem lower_pair_weight (D n r t : ℚ) (hr : 0 < r) (ht : 0 < t) :
    (D+n)/(2*r*t)+(1/r+1/t)/2-D*(1/r+1/t)/(2*(r+t))=
       (n+r+t)/(2*r*t) := by
  have hrt := add_pos hr ht
  field_simp
  ring

theorem upper_pair_weight (D n r t : ℚ) (hr : 0 < r) (ht : 0 < t) :
    (D+n)/(2*r*t)+(1/r+1/t)/2=(n+r+t+D)/(2*r*t) := by
  field_simp
  ring

theorem mixed_difference (a b c d r P T : ℤ)
    (ha : -r ≤ a ∧ a ≤ r) (hb : -r ≤ b ∧ b ≤ r)
    (hc : -r ≤ c ∧ c ≤ r) (hd : -r ≤ d ∧ d ≤ r)
    (hr : 2*r ≤ P-1) (ht : 2*(P-1) < T)
    (he : T ∣ a-b-c+d) : a-b-c+d=0 := by
  exact short_residue (a-b-c+d) 0 T (by omega) (by omega) (by simpa using he)

theorem pole_pair (a b r t : ℕ) (ha : 0 < a) (hb : 0 < b)
    (hr : r=0 ∨ r=a) (ht : t=0 ∨ t=b)
    (he : a+b ≤ r+t) : r=a ∧ t=b := by omega

theorem tensor_coeff (a b d : ℤ) (P : ℤ) (hp : Prime P)
    (ha : ¬ P ∣ a) (hb : ¬ P ∣ b) (hd : ¬ P ∣ d) :
    ¬ P ∣ a*b*d := by
  intro h0
  rcases hp.dvd_or_dvd h0 with h1 | h2
  · exact (hp.dvd_or_dvd h1).elim ha hb
  · exact hd h2

end HigherOrder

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
#print axioms below_translation
#print axioms cannot_divide_two
#print axioms k_invertible
#print axioms no_early_resonance
#print axioms transfer_shift
#print axioms a_two
#print axioms mu_three
#print axioms monotone_N
#print axioms multiples
#print axioms second_case
#print axioms leading_second
#print axioms interval_bounds
#print axioms inverse_exchange
#print axioms fourth_factor
#print axioms rational_lift
#print axioms short_residue
#print axioms convolution_lift
#print axioms slice_projection
#print axioms matrix_binary
#print axioms coprime_sizes
#print axioms gcd_cutoff
#print axioms cross_terms
#print axioms descent_scaling
#print axioms root_move
#print axioms lower_pair_weight
#print axioms upper_pair_weight
#print axioms mixed_difference
#print axioms pole_pair
#print axioms tensor_coeff

end TerminalPairs
