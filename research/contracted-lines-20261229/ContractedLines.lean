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

section Mixed

theorem common_contact (u a r k t : ℤ)
    (ht : 0 < t) (_hk : 0 < k) (hr : 0 < r) (ha : 0 < a)
    (bound : (u-a)*k ≤ u*r)
    (tie : (a+r*t=u ∧ u ≤ k*t) ∨ (u=k*t ∧ u ≤ a+r*t) ∨
           (a+r*t=k*t ∧ k*t ≤ u)) :
    u=k*t ∧ 0 ≤ a-(k-r)*t := by
  rcases tie with h|h|h
  · have e := congrArg (fun x : ℤ => k*x) h.1
    have e₁ : r*(k*t) ≤ r*u := by nlinarith
    have eq : u=k*t := by
      by_contra! no
      have gt : u<k*t := by omega
      nlinarith [mul_lt_mul_of_pos_left gt hr]
    exact ⟨eq,by nlinarith⟩
  · exact ⟨h.1,by nlinarith⟩
  · have eq : k*t=u := by
      by_contra! no
      have gt : k*t<u := by omega
      have e := congrArg (fun x : ℤ => k*x) h.1
      have z : (k-r)*t=a := by nlinarith
      have kgt : r<k := by
        by_contra! weak
        nlinarith [mul_le_mul_of_nonneg_right weak ht.le]
      have hlt := mul_lt_mul_of_pos_left gt (sub_pos.mpr kgt)
      nlinarith
    exact ⟨eq.symm, by nlinarith⟩

theorem cost_per_root (a t p k r : ℤ) :
    a*p-(k-1)*(t*p)=(1-r)*(t*p)+(a-(k-r)*t)*p := by
  ring

theorem outside_loss (n z r c d x k t : ℤ)
    (_hn : 2 ≤ n) (hd : 0 < d) (ht : 0 < t) (hs : t<d)
    (hz : 0 ≤ z) (hc : 0 ≤ c) (hx : 0 < x)
    (hr : 2 ≤ r) (hk : k ≤ r)
    (cost : (z+2*r-4)*d+c+x+2 ≤ (k-2)*t) : False := by
  have h₁ := mul_le_mul_of_nonneg_right hk ht.le
  have h₂ := mul_le_mul_of_nonneg_left hs.le (show 0 ≤ r-2 by omega)
  nlinarith [mul_nonneg hz hd.le, mul_nonneg (show 0 ≤ r-2 by omega) hd.le]

theorem repeated_bound (p q d z r K c e : ℤ)
    (low : (z+r-2)*d+c ≤ K) (high : p+q ≤ c+z*d)
    (cost : 2*K+e+2 ≤ p+q) (hd : 0<d) (hc : 0 ≤ c) (he : 0<e)
    (hz : 2 ≤ z) (hr : 0 ≤ r) :
    z ≤ 3 ∧ r=0 := by
  have h : (z+2*r-4)*d<0 := by nlinarith
  have cut : z+2*r<4 := by
    by_contra! bad
    nlinarith [mul_nonneg (show 0 ≤ z+2*r-4 by omega) hd.le]
  omega

theorem two_residual (d h c a K e : ℤ)
    (extra : c+a ≤ K) (size : h ≤ K) (drop : d-h<e)
    (cost : 2*K+e+2 ≤ d+c+a) : False := by
  omega

theorem gap_of_resonance (i j d h t x : ℤ)
    (hi : 1 ≤ i) (hh : 0 ≤ h) (ht : t=d-h)
    (xj : x=j*t) (lower : i*d ≤ x) :
    d+t ≤ (j-i+2)*t := by
  nlinarith [mul_nonneg (show 0 ≤ i-1 by omega) hh,
    congrArg (fun z : ℤ => i*z) ht]

theorem last_full_cost (v b q n k d t : ℤ)
    (weight : v*q=(n-k)*d) (cut : k<n)
    (hd : 0 < d) (ht : 0 < t) (hb : 1 ≤ b) (hq : 0 ≤ q)
    (loss : (v+b-1)*q+t+2 ≤ d) : False := by
  nlinarith [mul_nonneg (show 0 ≤ b-1 by omega) hq,
    mul_nonneg (show 0 ≤ n-k-1 by omega) hd.le]

end Mixed

section SharedPower

theorem contact_cut (k s r u t : ℤ)
    (hk : 0<k) (hs : 0<s) (bd : r*s≤u*k)
    (tie : ((k+s)*t=r+u ∧ r+u ≤ r+s*t) ∨
           ((k+s)*t=r+s*t ∧ (k+s)*t ≤ r+u) ∨
           (r+u=r+s*t ∧ r+s*t ≤ (k+s)*t)) :
    k*t=r ∨ s*t=u := by
  rcases tie with h|h|h
  · by_contra! no
    have gt : u<s*t := by omega
    have lt : k*t<r := by nlinarith
    nlinarith [mul_lt_mul_of_pos_left gt hk, mul_lt_mul_of_pos_right lt hs]
  · left; nlinarith
  · right; nlinarith

theorem nonzero_limit (H p q x e t : ℤ)
    (ht : 0<t)
    (one : 2*H ≤ p+q-2+(e-1)*t)
    (two : 2*H ≤ p+q-2+x-t)
    (parts : H=e*t ∨ x≤H) : H<p+q := by
  rcases parts with h|h <;> nlinarith

theorem split_two_lines (H p q a b c d : ℤ)
    (hp : p=a+b) (hq : q=c+d) (h₁ : b+d≤H) (h₂ : a+c≤H)
    (low : 2*H<p+q) : False := by
  omega

theorem equal_limit (H p d x b v k q f z : ℤ)
    (hd : p≤d) (hv : 1≤v) (hz : 0≤z)
    (hs : q=f+z) (h : b*z=k*d) (hx : x=k*d+(v-b)*q)
    (lo : d≤H) (hi : (1+b-v)*f≤H) : p+q≤2*H+x := by
  nlinarith [congrArg (fun m : ℤ => (v-b)*m) hs,
    mul_nonneg (show 0 ≤ v-1 by omega) hz]

theorem negative_limit (d h H e p q f z : ℤ)
    (hh : h<d) (hp : 0<p) (hd : p≤d) (hz : z≤h) (hs : q=f+z)
    (he : 1≤e) (lo : e*h≤H) (hi : f≤H)
    (loss : 2*H+e*(d-h)<p+q) : e=1 ∧ 0<h ∧ d<p+h := by
  have pos : 0<d := by omega
  have cut : e*d<p+h := by nlinarith
  have ee : e=1 := by
    by_contra! bad
    nlinarith [mul_nonneg (show 0≤e-2 by omega) pos.le]
  subst e
  omega

theorem last_multiplicity (d h H p q f z b v t : ℤ)
    (hp : 0<p) (ht : 1≤t) (hd : d=t*p)
    (hs : q=f+z) (hz : 0≤z) (hv : 1≤v)
    (balance : d-h+(b-v)*f=v*z)
    (lo : h≤H) (hi : (1+b-v)*f≤H)
    (loss : 2*H+(d-h)<p+q) (cut : d<p+h) : t=1 := by
  by_contra! bad
  have two : 2*p≤d := by
    nlinarith [mul_nonneg (show 0≤t-2 by omega) hp.le]
  nlinarith [mul_nonneg (show 0≤v-1 by omega) hz]

theorem cost_identity (k c v s b : ℤ) (hb : b=c+v) :
    c*(s*b+k*v*(s-1))-k*(s*c+v)=
    c*s*(b-k)+k*v*(c*(s-1)-1) := by
  subst b
  ring

theorem cost_sign (k c v s b : ℤ) (hb : b=c+v) (hb' : k≤b)
    (hk : 1≤k) (hv : 1≤v) (hs : 2≤s) (hc : 1≤c) :
    k*(s*c+v)≤c*(s*b+k*v*(s-1)) := by
  have e := cost_identity k c v s b hb
  have pos : 0≤c*(s-1)-1 := by nlinarith
  have p₁ : 0≤c*s*(b-k) := by
    have h' : 0 ≤ b-k := by omega
    positivity
  have p₂ : 0≤k*v*(c*(s-1)-1) := by positivity
  linarith

theorem final_small_root (s k b : ℤ)
    (hs : 2≤s) (hk : 0<k) (hb : b≤s) : 2*k+b≤s*(k+1) := by
  nlinarith

theorem final_three_cases (H h q f z : ℤ)
    (hs : q=f+z) (hh : h≤H) (hf : f≤H)
    (split : q≤H ∨ (2*z<q ∧ 2*f≤H) ∨ 2*z+h≤q) :
    q+h≤2*H := by omega

end SharedPower

section PurePower

theorem residual_rearrangement (T J r qf qz pv pp c e l z u d tau eps : ℤ) :
    ((J+z+r-2)*d+c+e+l)+(u*pv+(T+J-2)*d+eps*tau)
      -(qf+qz+pv+pp)-eps*tau =
    (T+J+r-4)*d+(c-qf+(z*d-qz+e)+l+(u-1)*pv+(J*d-pp)) := by
  ring

theorem root_count (T J r d t R a : ℤ)
    (hd : 0<d) (ht : 0<t) (hm : t<d) (hr : 0≤r)
    (hR : 0≤R) (ha : a≤max (r-1) 0)
    (cost : (T+J+r-4)*d+R+t+2 ≤ a*t) : T+J≤3 := by
  by_contra! no
  have h₁ := mul_nonneg (show 0≤T+J-4 by omega) hd.le
  have h₂ := mul_le_mul_of_nonneg_right (show a≤r by omega) ht.le
  have h₃ := mul_le_mul_of_nonneg_left hm.le hr
  nlinarith

theorem discard_empty (T r d t R a : ℤ)
    (hd : 0<d) (ht : 0<t) (hm : t<d) (hr : 2≤r)
    (hR : 0≤R) (ha : a≤r-1) (hT : 2≤T)
    (cost : (T+r-4)*d+R+t+2 ≤ a*t) : False := by
  have h₁ := mul_nonneg (show 0≤T-2 by omega) hd.le
  have h₂ := mul_le_mul_of_nonneg_right ha ht.le
  have h₃ := mul_le_mul_of_nonneg_left hm.le (show 0≤r-2 by omega)
  nlinarith

theorem three_roots (T J r d t R a : ℤ)
    (hd : 0<d) (ht : 0<t) (hm : t<d) (hr : 0≤r)
    (hR : 0≤R) (ha : a≤max (r-1) 0)
    (hT : 2≤T) (hJ : 1≤J)
    (cost : (T+J+r-4)*d+R+t+2 ≤ a*t) :
    T=2 ∧ J=1 ∧ r=0 ∧ R+t+2≤d := by
  have cut := root_count T J r d t R a hd ht hm hr hR ha cost
  have eT : T=2 := by omega
  have eJ : J=1 := by omega
  subst T J
  have er : r=0 := by
    by_contra! bad
    have h₁ := mul_le_mul_of_nonneg_right (show a≤r-1 by omega) ht.le
    have h₂ := mul_le_mul_of_nonneg_left hm.le (show 0≤r-1 by omega)
    nlinarith
  have h₃ := mul_nonpos_of_nonpos_of_nonneg (show a≤0 by omega) ht.le
  subst r
  exact ⟨rfl,rfl,rfl,by nlinarith⟩

theorem residual_zero (R d e q : ℤ)
    (hq : 0≤q) (he : 0≤e) (hl : d-q+e*q≤R) (hu : R<d) :
    e=0 := by
  by_contra! bad
  nlinarith [mul_nonneg (show 0≤e-1 by omega) hq]

theorem both_assigned (u pv n g d : ℤ)
    (hu : 2≤u) (h : u*pv=(n-g)*d)
    (hg : 2≤n-g) (hd : 0<d) : d≤(u-1)*pv := by
  have lo : 2*d≤u*pv := by
    nlinarith [mul_le_mul_of_nonneg_right hg hd.le]
  have pos : 0≤pv := by
    by_contra! no
    nlinarith [mul_neg_of_pos_of_neg (show 0<u by omega) no]
  nlinarith [mul_le_mul_of_nonneg_right hu pos]

theorem one_assigned (u g s K b v : ℤ) (hu : g≤u) (hg : g≤K)
    (hs : 1≤s) (hK : 0≤K) (hb : 0<b) (hv : 0<v)
    (h : b*K=(g-s)*v) : b*u≤(u-1)*v := by
  have h₁ : b*g≤(g-1)*v := by
    nlinarith [mul_le_mul_of_nonneg_left hg hb.le,
      mul_nonneg (show 0 ≤ s-1 by omega) hv.le]
  have pos : 0<g := by
    by_contra! bad
    have lo : b*K≥0 := by
      exact mul_nonneg hb.le hK
    nlinarith [mul_neg_of_neg_of_pos (show g-s<0 by omega) hv]
  have lt : b<v := by
    by_contra! bad
    nlinarith [mul_le_mul_of_nonneg_right bad pos.le]
  nlinarith [mul_nonneg (show 0≤u-g by omega) (sub_nonneg.mpr lt.le)]

theorem last_constraint (u pv b qf v d g K c : ℤ)
    (hu : 2≤u) (hq : 0≤qf) (hd : 0≤d)
    (hb : b*u≤(u-1)*v) (hg : g≤K)
    (h : u*pv=(K-g)*d+v*qf) (hc : c≤b*qf) :
    c≤(u-1)*pv := by
  have lo : v*qf≤u*pv := by nlinarith [mul_nonneg (sub_nonneg.mpr hg) hd]
  have h₁ := mul_le_mul_of_nonneg_right hb hq
  have h₂ := mul_le_mul_of_nonneg_left lo (show 0≤u-1 by omega)
  by_contra! bad
  have h₃ := mul_lt_mul_of_pos_left (lt_of_lt_of_le bad hc) (show 0<u by omega)
  nlinarith

end PurePower

section Rectangle
variable {R : Type*} [CommRing R]

theorem gradient_product (A B C D X Y : R) :
    (B+Y*D)*(C+X*D)-(B*C-A*D) = D*(A+X*B+Y*C+X*Y*D) := by
  ring

theorem mixed_elimination (A B C D a b c d X Y : R) :
    (a+X*b+Y*c+X*Y*d)*(C+X*D)-(A+X*B+Y*C+X*Y*D)*(c+X*d) =
    (a+X*b)*(C+X*D)-(A+X*B)*(c+X*d) := by
  ring

theorem normalized_conic (D d b c db dc H dh L : R) :
    (d*(b*c-H)+D*(db*c+b*dc-dh)+(L-c)*(db*D+b*d))*(c*D+(L-c)*D)
    -(D*(b*c-H)+(L-c)*b*D)*(dc*D+c*d+(L-c)*d) =
      D^2*(db*L^2-dh*L+dc*H) := by
  ring

theorem removable_pole (A a b db D d X : R) :
    (a+X*(db*D+b*d))*(1+X*D)-(A+X*b*D)*X*d =
    a+X*(db*D+(b-A)*d+a*D)+X^2*db*D^2 := by
  ring

theorem only_poles (m j : ℤ) (hm : 0<m) (hj : 0<j)
    (h : m-j=2*m-2) : m=1 ∧ j=1 := by
  omega

end Rectangle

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
#print axioms common_contact
#print axioms cost_per_root
#print axioms outside_loss
#print axioms repeated_bound
#print axioms two_residual
#print axioms gap_of_resonance
#print axioms last_full_cost
#print axioms contact_cut
#print axioms nonzero_limit
#print axioms split_two_lines
#print axioms equal_limit
#print axioms negative_limit
#print axioms last_multiplicity
#print axioms cost_identity
#print axioms cost_sign
#print axioms final_small_root
#print axioms final_three_cases
#print axioms residual_rearrangement
#print axioms root_count
#print axioms discard_empty
#print axioms three_roots
#print axioms residual_zero
#print axioms both_assigned
#print axioms one_assigned
#print axioms last_constraint
#print axioms gradient_product
#print axioms mixed_elimination
#print axioms normalized_conic
#print axioms removable_pole
#print axioms only_poles

end ContractedLines
