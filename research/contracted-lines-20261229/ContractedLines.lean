import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.GroupWithZero.Units.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace ContractedLines

section Identities
variable {K : Type*} [CommRing K]

theorem chart_elimination (a b c da db dc X Y : K) :
    (da + X*db + Y*dc)*c =
    (da*c - a*dc) + X*(db*c-b*dc) + (a+X*b+Y*c)*dc := by
  ring

theorem three_leading_terms (r s t m n : K)
    (h : r+s+t=0) (d : m*s+n*t=0) :
    n*r = (m-n)*s ∧ m*r = (n-m)*t := by
  constructor
  · linear_combination n*h - d
  · linear_combination m*h - d

theorem no_stationary_triple {F : Type*} [Field F]
    (r s t m n : F) (hs : s ≠ 0) (hm : m ≠ n)
    (h : r+s+t=0) (d : m*s+n*t=0) : r ≠ 0 := by
  intro hr
  have eq := (three_leading_terms r s t m n h d).1
  rw [hr, mul_zero] at eq
  exact mul_ne_zero (sub_ne_zero.mpr hm) hs eq.symm

theorem order_determinant (a b c e m n t : K)
    (u : a + m*t = 0) (v : c + n*t = 0) :
    a*e-b*c = t*(b*n-e*m) := by
  linear_combination e*u - b*v

theorem translated_order (a b c e x y i j k t : K)
    (u : a+i*t=x+k*t) (v : c+j*t=x+k*t) :
    (a-x)*(e-y)-(b-y)*(c-x) =
      t*((b-y)*(j-k)-(e-y)*(i-k)) := by
  linear_combination (e-y)*u - (b-y)*v

theorem recenter_column (a b c e X Y P Q : K) :
    (a*P+b*Q)*Y-(c*P+e*Q)*X =
    P*(a*Y-c*X)+Q*(b*Y-e*X) := by
  ring

theorem integer_orientation (a b c e p q i j t : K)
    (x : a*p+b*q=i*t) (y : c*p+e*q=j*t) :
    (j*a-i*c)*t=(a*e-b*c)*q ∧ (j*b-i*e)*t= -(a*e-b*c)*p := by
  constructor
  · linear_combination c*x - a*y
  · linear_combination e*x - b*y

theorem wedge_coefficients (s u v n xu xv uv : K) :
    s*(v*xu - u*xv + (n-2)*s*uv) =
      s*v*xu - s*u*xv + (n-2)*s^2*uv := by
  ring

theorem euler_insertion (s u v n k xu xv uv : K)
    (e : v*xu-u*xv = -k*s*uv) :
    (n-2)*s*uv + v*xu-u*xv = (n-2-k)*s*uv := by
  linear_combination e

theorem enveloped_terms (A X Y n b D : K)
    (ex : b*D*X=(1-n*D)*A)
    (ey : b*D*Y=((n-b)*D-1)*A) :
    b*D*(A+X+Y)=0 ∧ D*(n*A+b*X)=A := by
  constructor
  · linear_combination ex + ey
  · linear_combination ex

theorem shifted_envelope (x z n b t l : K)
    (hx : b*x = -n*z*(t-l)) :
    b*(z*t+x)+z*((n-b)*t-n*l)=0 := by
  linear_combination hx

end Identities

section Orders

theorem single_column_cost (m t j : ℤ) (ht : 1 ≤ t) (hj : j < m)
    (tie : m*t ≤ 1+j*t) : t=1 ∧ m=j+1 := by
  have H := mul_le_mul_of_nonneg_right (show j+1 ≤ m by omega) (show 0 ≤ t by omega)
  have : t = 1 := by nlinarith
  subst t
  simp only [mul_one] at tie
  omega

theorem local_product (a m t H : ℤ) (ht : 1 ≤ t) (u : H ≤ a+m*t) :
    H-t ≤ a+(m-1)*t ∧ H-t ≤ a+m*t-1 := by
  constructor <;> nlinarith

theorem pure_root_cost (m n t a H : ℤ) (tpos : 1 ≤ t)
    (lower : m < n) (u : H ≤ m*t) :
    a+(n-1)*t-(H-t) ≥ a+t := by
  have z := mul_le_mul_of_nonneg_right (show m+1 ≤ n by omega) (show 0 ≤ t by omega)
  nlinarith

theorem first_class (i n e h c a : ℤ)
    (hb : i < n) (hh : 0 < h)
    (u : c = i*e-h) (v : a=n*e-h) :
    n*c < i*a ∧ i*a-n*c=(n-i)*h := by
  rw [u,v]
  constructor
  · nlinarith [mul_pos (sub_pos.mpr hb) hh]
  · ring

theorem last_factor (b t d : ℤ) (hb : 2 ≤ b) (ht : 1 ≤ t) (hd : 0 ≤ d) :
    1 < b*t+d := by
  nlinarith

theorem corrected_chart (d h x j p q : ℤ)
    (wedge : 2*(d-(h-x))+h-d-2 ≥ -(j-1)*(d-h)+x+(x+j*(d-h))-p-q) :
    2 ≤ p+q := by
  nlinarith

theorem leading_comparison (l E d h n z : ℤ) (hE : l ≤ E)
    (hd : 0 < d) (hz : 1 ≤ z)
    (upper : E+(n-1)*d-h ≤ l+(n-z)*d-h) :
    E=l ∧ z=1 := by
  have hn := mul_nonneg (sub_nonneg.mpr hz) hd.le
  have h1 : E=l := by nlinarith
  have h2 : z=1 := by
    by_contra neq
    have hz' : 0 < z-1 := by omega
    nlinarith [mul_pos hz' hd]
  exact ⟨h1,h2⟩

theorem local_rational_degree (l n d h r R : ℤ) :
    (l+(n-r)*d-h-R)+(2-n)*h-l =
    (n-1)*(d-h)-(R+(r-1)*d) := by
  ring

theorem residual_bound (n i j t L p q : ℤ)
    (wedge : 2*((n-1)*t-L)+t-2 ≥
             (2*n-i-j-1)*t+(i+j)*t-p-q) :
    2*L ≤ p+q-2 := by
  nlinarith

theorem at_most_two (L p q d h r : ℤ)
    (hpos : 0 < d) (hlt : h < d)
    (a : 2*L ≤ p+q-2) (b : p+q ≤ d+h+L)
    (c : (r-1)*d ≤ L) : L ≤ d+h-2 ∧ r ≤ 2 := by
  constructor
  · omega
  · by_contra! gt
    have H := mul_le_mul_of_nonneg_right (show 2 ≤ r-1 by omega) hpos.le
    nlinarith

theorem axis_budget (L p q d h g : ℤ)
    (low : d ≤ L) (a : 2*L ≤ p+q-2) (b : p+q ≤ d+h+L)
    (c : g=d+h+L-p-q) :
    0 ≤ g ∧ g ≤ h-(L-d)-2 ∧ g < h ∧ 2*L+2 ≤ p+q := by
  omega

theorem column_order_P (a c i j t : ℤ)
    (hi : 0 < i) (hij : i < j) (side : 0 < j*a-i*c)
    (tie : (a+i*t=0 ∧ 0 ≤ c+j*t) ∨ (c+j*t=0 ∧ 0 ≤ a+i*t) ∨
           (a+i*t=c+j*t ∧ a+i*t ≤ 0)) :
    c+j*t=0 ∧ 0 < a+i*t := by
  have H : i*(c+j*t) < j*(a+i*t) := by nlinarith
  rcases tie with h|h|h
  · have k := mul_nonneg hi.le h.2
    rw [h.1,mul_zero] at H
    omega
  · refine ⟨h.1,?_⟩
    rw [h.1,mul_zero] at H
    by_contra! bad
    have k := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ j by omega) bad
    omega
  · rw [← h.1] at H
    have k := mul_le_mul_of_nonpos_right hij.le h.2
    omega

theorem column_order_Q (b e i j t : ℤ)
    (hi : 0 < i) (hij : i < j) (ht : 0 < t)
    (side : j*b-i*e < 0)
    (tie : (b+i*t=0 ∧ 0 ≤ e+j*t) ∨ (e+j*t=0 ∧ 0 ≤ b+i*t) ∨
           (b+i*t=e+j*t ∧ b+i*t ≤ 0)) :
    (b+i*t=0 ∧ 0 < e+j*t) ∨ (b+i*t=e+j*t ∧ b+i*t<0 ∧ e<b) := by
  have H : j*(b+i*t) < i*(e+j*t) := by nlinarith
  rcases tie with h|h|h
  · left
    refine ⟨h.1,?_⟩
    rw [h.1,mul_zero] at H
    by_contra! bad
    have k := mul_nonpos_of_nonneg_of_nonpos hi.le bad
    omega
  · rw [h.1,mul_zero] at H
    have k := mul_nonneg (show 0 ≤ j by omega) h.2
    omega
  · right
    have v := mul_lt_mul_of_pos_right hij ht
    have hn : b+i*t ≠ 0 := by
      intro z
      rw [← h.1,z,mul_zero,mul_zero] at H
      omega
    exact ⟨h.1,by omega,by omega⟩

end Orders

section Exclusions

theorem pole_two_ways (b e i j t s : ℤ)
    (hi : 0 < i) (_hs : b+i*s=e+j*s) (hl : b+i*s < 0)
    (ht : b+i*t=0) :
    s<t ∧ -b-i*s=i*(t-s) := by
  have h : s<t := by
    by_contra! bad
    have h' := mul_le_mul_of_nonneg_left bad hi.le
    omega
  exact ⟨h,by nlinarith⟩

theorem two_axes (t i a : ℤ)
    (ht : 1 ≤ t) (hi : 1 ≤ i) (ha : 1 ≤ a) :
    2*t ≤ t-1+(a+i*t) := by
  nlinarith

theorem loss_of_second_piece (d L h g q₂ H : ℤ)
    (lower : h-q₂ ≤ g) (upper : g ≤ h-(L-d)-2)
    (cost : q₂ ≤ H) : L < d+H := by
  omega

theorem finite_axis (q₁ q₂ f h t s H : ℤ)
    (positive : 0 ≤ q₁) (nonneg : 0 ≤ q₂)
    (first : 2 ≤ t) (second : 1 ≤ s)
    (degree : h=t*q₁+s*q₂) (large : h<q₁+q₂+f)
    (cost : 2*f+q₂ ≤ H) : q₁+q₂+f < H := by
  nlinarith [mul_le_mul_of_nonneg_right first positive,
    mul_le_mul_of_nonneg_right second nonneg]

theorem shared_zero (a l t p q s g h : ℤ)
    (ha : 1 ≤ a) (hl : 1 ≤ l) (ht : 1 ≤ t)
    (hp : 0 < p) (hs : 1 ≤ s) (hg : g < h)
    (one : h-p+(s-1)*q ≤ g) (two : h+(a+l*t-1)*p-q ≤ g) :
    p < q ∧ s=1 := by
  have h1 : 1 ≤ a+l*t-1 := by nlinarith
  have hpq : p<q := by nlinarith [mul_le_mul_of_nonneg_right h1 hp.le]
  refine ⟨hpq,?_⟩
  by_contra! ne
  have hh : 1 ≤ s-1 := by omega
  have hq : 0 ≤ q := by omega
  nlinarith [mul_le_mul_of_nonneg_right hh hq]

theorem no_second_logarithm (k t r p q n L : ℤ)
    (rel : q=k*t+r*p) (size : p<q) (upper : 2*L ≤ p+q-2) :
    -r*p+(n-k)*t-((n-1)*t-L)-t < 0 := by
  nlinarith

theorem shared_degree (n L d h r p : ℤ)
    (hn : 3 ≤ n) (hd : 0 < d) (small : h<d) (upper : L ≤ d+h-2)
    (cost : r*p+(n-1)*d-h-L ≤ r*p-h) : False := by
  nlinarith

theorem opposite_power (k t x y g h r H q : ℤ)
    (kbig : 2 ≤ k*t) (xp : 0 < x) (small : g<h)
    (cost : h+(k*t-1)*x-y ≤ g)
    (degree : q=x+y) (req : r*y ≤ H) (large : H<q) (hr : 1 ≤ r) :
    r=1 := by
  have hh : 1 ≤ k*t-1 := by omega
  have xy : x < y := by nlinarith [mul_le_mul_of_nonneg_right hh xp.le]
  by_contra! bad
  have rbig : 2 ≤ r := by omega
  nlinarith [mul_le_mul_of_nonneg_right rbig (show 0 ≤ y by omega)]

theorem opposite_linear_gap (p q H d h : ℤ)
    (lower : d ≤ H) (weight : p ≤ d-h)
    (upper : 2*H ≤ p+q-2) (cost : q-h ≤ H) : False := by
  omega

theorem opposite_top (n d h p H : ℤ)
    (hn : 3 ≤ n) (hd : 0 < d) (small : h<d)
    (low : (n-2)*d+p ≤ H) (high : H ≤ p+h-2) : False := by
  nlinarith

theorem opposite_product (n j H h d p q : ℤ)
    (hj : 2 ≤ j) (hn : j ≤ n) (hd : 0 ≤ d) (hh : 0 ≤ h)
    (cost : 2*H ≤ p+q-2) :
    (H+h-q)+(H-(j-1)*h-(n-j)*d) < p := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hj) hh,
             mul_nonneg (sub_nonneg.mpr hn) hd]

theorem distinct_pair_support (n m l a c low : ℤ)
    (cond : n*a < m*c) (hn : 0 < n)
    (cost : low ≤ a+(n-m)*l) :
    n*l ≠ low ∨ c ≠ low := by
  by_contra! bad
  rcases bad with ⟨hx,hy⟩
  have bound : m*l ≤ a := by nlinarith
  rw [← hy] at hx
  rw [← hx] at cond
  nlinarith [mul_le_mul_of_nonneg_left bound hn.le]

theorem uniform_pair (n m l a c : ℤ)
    (cond : m*c ≤ n*a) (hm : 0 < m) (small : m<n)
    (tie : (n*l=a+(n-m)*l ∧ n*l ≤ c) ∨
           (n*l=c ∧ c ≤ a+(n-m)*l) ∨ (a+(n-m)*l=c ∧ c ≤ n*l)) :
    n*l=c := by
  rcases tie with h|h|h
  · have eq : m*l=a := by nlinarith
    have hx := mul_le_mul_of_nonneg_left h.2 hm.le
    have hl : m*c ≤ m*(n*l) := by rw [← eq] at cond; nlinarith
    nlinarith
  · exact h.1
  · by_contra bad
    have he : c<n*l := by omega
    have ht := mul_lt_mul_of_pos_left he (sub_pos.mpr small)
    have heq := congrArg (fun u : ℤ => n*u) h.1
    nlinarith

theorem cone_orientation (a B c D : ℤ)
    (d0 : 0 ≤ D) (db : D ≤ B) (c0 : 0 ≤ c) (ca : c ≤ a)
    (pos : 0 < B*c-a*D) :
    0<c ∧ D<B := by
  have ad := mul_le_mul_of_nonneg_right ca d0
  constructor
  · by_contra! neg
    have : c=0 := by omega
    rw [this] at ad pos
    simp at ad pos
    omega
  · by_contra! neg
    have : D=B := by omega
    rw [this] at ad pos
    nlinarith

theorem integral_endpoint (n b s D : ℤ)
    (hn : 3 ≤ n) (hb : 2 ≤ b) (hs : 1 ≤ s)
    (hd : D < (n-b)*s) : n < (n-1)*(n*s-D) := by
  have h1 : 2 ≤ b*s := by nlinarith
  have h2 : 3 ≤ n*s-D := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h2 (show 0 ≤ n-1 by omega)]

theorem endpoint_degrees (n s D v x y : ℤ) :
    (n-1)*(n*s*x-D*(x+y))+n*(D+v)*y =
    (n-1)*(n*s-D)*x+(n*v+D)*y := by
  ring

theorem final_cost (H p q : ℤ)
    (a : p ≤ H) (b : q ≤ H) (bound : 2*H ≤ p+q-2) : False := by
  omega

end Exclusions

section LowTie

theorem jacobian_solution {K : Type*} [CommRing K]
    (f g df dg A B : K) (h : 1+f*A+g*B=0) (eq : df*A+dg*B=0) :
    (f*dg-df*g)*A= -dg ∧ (f*dg-df*g)*B=df := by
  constructor
  · linear_combination dg*h - g*eq
  · linear_combination f*eq - df*h

theorem adjugate_second {K : Type*} [CommRing K]
    (r u b v X Y : K) :
    ((r+u)*X-b*Y)*(b-v)-(r*X+(v-b)*Y)*b =
       (u*(b-v)-r*v)*X ∧
    ((r+u)*X-b*Y)*r-(r*X+(v-b)*Y)*(r+u) =
       (u*(b-v)-r*v)*Y := by
  constructor <;> ring

theorem lower_line {K : Type*} [CommRing K]
    (n t J X Y A B C : K) (h : 1+X*A+Y*B=0)
    (u : t*J=n*X*A+Y*C) :
    n+t*J=Y*(C-n*B) := by
  linear_combination n*h + u

theorem low_top_contradiction (n e t p q K x : ℤ)
    (ehi : e<n) (ht : 0<t) (side : p+q ≤ K) (large : t<K)
    (equal : x=e*t)
    (cost : 2*K+(n+e-2)*t-2*x+2 ≤ p+q) : False := by
  nlinarith [mul_nonneg (show 0 ≤ n-e-1 by omega) ht.le]

theorem low_bottom_contradiction (n e t p q K x : ℤ)
    (hn : 2 ≤ n) (elo : 1 ≤ e) (hK : 0 ≤ K) (side : p+q ≤ K)
    (small : K ≤ t) (gap : 2*x ≤ n*K)
    (cost : 2*K+(n+e-2)*t-2*x+2 ≤ p+q) : False := by
  have H := mul_le_mul_of_nonneg_left small (show 0 ≤ n+e-2 by omega)
  nlinarith [mul_le_mul_of_nonneg_right elo hK]

theorem balanced_axes (u v a b : ℤ)
    (hu : a ≤ u) (hv : b ≤ v) (tie : u=v) :
    2*(a+b-u) ≤ a+b := by
  omega

theorem middle_contact (n m l b v : ℤ)
    (hm : 0 < m) (small : m<n)
    (bound : (b-v)*n ≤ b*m)
    (tie : (n*l=v+m*l ∧ n*l ≤ b) ∨
           (n*l=b ∧ b ≤ v+m*l) ∨ (v+m*l=b ∧ b ≤ n*l)) :
    n*l=b := by
  rcases tie with h|h|h
  · by_contra ne
    have gt : n*l<b := by omega
    have C := mul_lt_mul_of_pos_left gt (sub_pos.mpr small)
    have eq := congrArg (fun x : ℤ => n*x) h.1
    nlinarith
  · exact h.1
  · by_contra ne
    have gt : b<n*l := by omega
    have C := mul_lt_mul_of_pos_left gt hm
    have eq := congrArg (fun x : ℤ => n*x) h.1
    nlinarith

theorem nonnegative_coefficient (n m b v k s : ℤ)
    (hn : 0<n) (hs : 0 ≤ s) (factor : b=n*s)
    (bound : (b-v)*n ≤ b*m) (term : m ≤ k) :
    0 ≤ v-b+k*s := by
  have H : 0 ≤ v-b+m*s := by
    rw [factor] at bound ⊢
    by_contra! neg
    have C := mul_neg_of_pos_of_neg hn neg
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_right term hs]

end LowTie

#print axioms chart_elimination
#print axioms three_leading_terms
#print axioms no_stationary_triple
#print axioms order_determinant
#print axioms translated_order
#print axioms recenter_column
#print axioms integer_orientation
#print axioms wedge_coefficients
#print axioms euler_insertion
#print axioms enveloped_terms
#print axioms shifted_envelope
#print axioms single_column_cost
#print axioms local_product
#print axioms pure_root_cost
#print axioms first_class
#print axioms last_factor
#print axioms corrected_chart
#print axioms leading_comparison
#print axioms local_rational_degree
#print axioms residual_bound
#print axioms at_most_two
#print axioms axis_budget
#print axioms column_order_P
#print axioms column_order_Q
#print axioms pole_two_ways
#print axioms two_axes
#print axioms loss_of_second_piece
#print axioms finite_axis
#print axioms shared_zero
#print axioms no_second_logarithm
#print axioms shared_degree
#print axioms opposite_power
#print axioms opposite_linear_gap
#print axioms opposite_top
#print axioms opposite_product
#print axioms distinct_pair_support
#print axioms uniform_pair
#print axioms cone_orientation
#print axioms integral_endpoint
#print axioms endpoint_degrees
#print axioms final_cost
#print axioms jacobian_solution
#print axioms adjugate_second
#print axioms lower_line
#print axioms low_top_contradiction
#print axioms low_bottom_contradiction
#print axioms balanced_axes
#print axioms middle_contact
#print axioms nonnegative_coefficient

end ContractedLines
