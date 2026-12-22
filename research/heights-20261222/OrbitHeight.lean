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
namespace OrbitHeight
section Projection

theorem pole_sum {I : Type*} (s : Finset I) (v : I → ℤ) (M n : ℤ)
    (h : ∀ i ∈ s, v i * M ≤ 2*n) :
    (∑ i ∈ s, v i)*M ≤ (s.card : ℤ)*(2*n) := by
  rw [Finset.sum_mul]
  simpa using (Finset.sum_le_sum h)

theorem projection_bound (n N M g : ℤ) (hg : 1 ≤ g) (hM : 3*g ≤ M)
    (hN : 0 < N) (hd : n ≤ N)
    (h : (N-n)*M ≤ (g-1)*(2*n)) :
    3*N < 5*n := by
  have hp : 0 ≤ (N-n)*(M-3*g) :=
    mul_nonneg (by omega) (by omega)
  have hn : 0 < n := by
    by_contra! h1
    have h2 := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ g-1 by omega)
      (show 2*n ≤ 0 by omega)
    have h3 := mul_pos (show 0 < N-n by omega) (show 0 < M by omega)
    linarith
  have h4 : 0 < g*(5*n-3*N) := by linarith
  exact sub_pos.mp (pos_of_mul_pos_right h4 (by omega : 0 ≤ g))

theorem rectangle_cost (h b r L g : ℤ) (hb : h = b+L) :
    b*r+L-g + (g-1) = b*r+h-b-1 := by rw [hb]; ring

theorem residue_mass (u b h j : ℤ) (H : h = u+b+j)
    (hu : 1 ≤ u) (hj : 1 ≤ j) :
    2 ≤ h-b ∧ (h-b=2 → u=1 ∧ j=1) := by omega

theorem lone_axis (R k : ℤ) (hr : 0 < R) (h : R*(k+1) ≤ 1+R*k) :
    R=1 := by nlinarith

theorem lone_index (k e : ℤ) (hk : 0 < k)
    (h : (1+e)*(k+1)-(1+3*k)=e) : e=2 := by
  have hh : (e-2)*k=0 := by linarith
  rcases mul_eq_zero.mp hh with hh|hh
  · omega
  · omega

theorem lone_contact (k : ℤ) : (1+3*k)-2*(k+1)=k-1 := by ring

theorem roots_square (A p q h : ℤ) :
    h*(1-p*A)+(p*A-A)*(q*A)+(A-h)*(h-p*A) =
      (p*q-p-q)*A^2+h*(A-h+1) := by ring

theorem normalized_square (h t w : ℤ) :
    w*(h*t)^2+h*(h*t-h+1)=h+h^2*(w*t^2+t-1) := by ring

theorem square_vs_linear (p q t : ℤ) :
    (p*q-p-q)*t^2+t-1-((p*t-1)*(q-1)-1) =
      (t-1)*((p*q-p-q)*t-(q-1)) := by ring

theorem odd_step (C e s : ℤ) :
    e*(C+1)+(e-1)*(s-1)=e*C+1+(e-1)*s := by ring

theorem cost_saving (A h : ℤ) (hh : 1 ≤ h) (ha : h ≤ A) :
    A ≤ h*(A-h+1) := by nlinarith

theorem delete_graphs (A B g n N : ℤ)
    (ha : 0 < A) (hb : 0 < B) (hg : g < B)
    (bound : (N-n)*B ≤ 2*(g-1)*A) :
    N-n < 2*A := by
  have hi : (N-n)*B < (2*A)*B := by nlinarith
  exact (mul_lt_mul_iff_of_pos_right hb).mp hi

theorem integral_rounding (w A n j l : ℤ)
    (h1 : w*A^2-A < n) (h2 : n=2*j)
    (h3 : w*A^2-A=2*l) : w*A^2-A+2 ≤ n := by omega

theorem forced_layer (h t d j : ℤ) :
    (h*t-h*d)*(h*j-h)=h^2*((t-d)*(j-1)) := by ring

theorem gaps_condition (p q t k h : ℤ) (hh : 0 < h)
    (hb : (p*q-p-q)*(h*t)^2+h*(h*t-h+1) ≤ h+h^2*k) :
    (p*q-p-q)*t^2+t-1 ≤ k := by
  rw [normalized_square] at hb
  have hp : 0 < h^2 := by positivity
  exact (mul_le_mul_iff_of_pos_left hp).mp (by linarith)

end Projection

section Edges

theorem slope_equation (a D K R l W : ℤ)
    (hw : W=R*D-K*a) (hl : l*W=D*(R-K)) :
    K*(a*l-D)=R*D*(l-1) := by
  rw [hw] at hl
  linear_combination -hl

theorem horizontal_difference (a D K R l W : ℤ)
    (hw : W=R*D-K*a) (hl : l*W=D*(R-K)) :
    K*(a-D)=(l-1)*W := by
  rw [hw] at hl ⊢
  linear_combination -hl

theorem incoming_difference (a D K R W : ℤ)
    (hw : W=R*D-K*a) :
    D*(R-K)=W+K*(a-D) := by rw [hw]; ring

theorem next_difference (a D K R z : ℤ) :
    (a-R*z)-(D-K*z)=a-D-(R-K)*z := by ring

theorem no_last_tie (a D C : ℤ) (ha : 0 < a) (hc : 1 ≤ C)
    (hd : D-a=1) (h : a=0 ∨ C+1 ≤ D-a) : False := by omega

theorem simple_pole (W R K : ℤ) (h : R ≤ W) :
    K ≤ W-(R-K) := by omega

theorem remaining_width (S W R K d : ℤ) (hs : 2 ≤ S)
    (h : R ≤ W) (hk : 0 < K) (hd : d < W) :
    R-K-d < S*(W-d) := by nlinarith

theorem terminal_check (S m J s v : ℤ)
    (h : s*J=(S*m-1)*v) :
    S*(m*v)-v=s*J := by rw [h]; ring

theorem axis_bound (p b a e R : ℤ) (hp : 0 < p)
    (h : p*b*(R+e)-R*(p*a) ≥ 0) :
    R*(a-b) ≤ b*e := by
  apply (mul_le_mul_iff_of_pos_left hp).mp
  linarith

theorem difference_seven (d i f : ℤ)
    (hd : d=4) (hx : 2 ≤ i) (hy : 2 ≤ f)
    (he : i+f ≤ d-1) : False := by omega

theorem difference_six (d i j : ℤ) (hd : d ≤ 9)
    (hi : 4 ≤ i) (hj : 4 ≤ j) (he : i+j+1 ≤ d-1) :
    False := by omega

theorem triple_pole (e R : ℤ) (hr : R=1 ∨ R=3)
    (h : R*10 ≤ 3*e) (he : R=1 → R*10=3*e) :
    10 ≤ e := by omega

theorem axis_nine (e R : ℤ) (hr : R=1 ∨ R=3)
    (h : R*5 ≤ 3*e) (he : R=1 → R*5=3*e) :
    5 ≤ e := by omega

theorem second_cutoff (n j : ℤ) (he : n=2*j)
    (h : 840*9-8*24 ≤ n*9) : 820 ≤ n := by omega

theorem weight_shift (i n : ℤ) (hi : 2 ≤ i) (hn : 2 ≤ n) :
    12*n < (2*n+i)^2 := by nlinarith

theorem no_final_pivot (v l : ℚ) (hv : 0 < v)
    (h : v*l^2+3*l/2-3/16=0) (hl : v*l+3/4=0) : False := by
  have he : 3*l/4-3/16=0 := by linear_combination h - l*hl
  have ht : 0 < l := by linarith
  nlinarith

theorem zero_width_orbit (f j W : ℤ) (hf : 1 ≤ f) (hff : f ≤ 3)
    (hc : f=2 → j≠2) (hw : W=5*f-3*j) (h : 0 < W) (hh : W < 5) :
    (f=1 ∧ j=1 ∧ W=2) ∨ (f=2 ∧ j=3 ∧ W=1) ∨
    (f=3 ∧ j=4 ∧ W=3) := by
  have hf' : f=1 ∨ f=2 ∨ f=3 := by omega
  rcases hf' with h1|h1|h1 <;> subst f <;> omega

theorem second_orbit (f j W : ℤ) (hf : 1 ≤ f) (hff : f ≤ 2)
    (hw : W=4*f-2*j) (h : 0 < W) (hh : W < 4) (hwid : f < j) :
    f=2 ∧ j=3 ∧ W=2 := by omega

end Edges

section Cubic
variable {K : Type*} [Field K]

theorem single_chart (w d H d' H' : K) :
    3*d*(H+3*w^3*H') - 2*(3*w^2*d')*(w*H)
       = 3*(d*H+3*w^3*d*H'-2*w^3*d'*H) := by ring

theorem split_chart (w d H d' H' : K) :
    3*(w*d)*(H+w*H')-2*(d+w*d')*(w*H)
       = w*(d*H+3*w*d*H'-2*w*d'*H) := by ring

theorem split_jacobian (s w a b : K) :
    s*(a+b*s+w*s^2)*s=s^2*(a+b*s+w*s^2) := by ring

theorem trace_cubic (x y d e f g : K) :
    (d*x^3+e*x^2+f*x+g)+(d*y^3+e*y^2+f*y+g)
      =d*((x+y)^3-3*(x+y)*(x*y))+e*((x+y)^2-2*x*y)+f*(x+y)+2*g := by ring

theorem trace_slope (d e F G E v : K) (hG : G≠0) :
    d*((-F/G)^3-3*(-F/G)*((E-v)/G))+e*((-F/G)^2-2*((E-v)/G))
     =d*((-F/G)^3-3*(-F/G)*(E/G))+e*((-F/G)^2-2*(E/G))+
       v*(2*e/G-3*d*F/G^2) := by
  field_simp
  ring

theorem trace_difference (x y a b c : K) :
    (a*x^4+b*x^3+c*x^2)-(a*y^4+b*y^3+c*y^2)
      =(x-y)*(a*((x+y)^3-2*(x+y)*x*y)+b*((x+y)^2-x*y)+c*(x+y)) := by ring

theorem trace_reduction (a b c F G E v : K) (hG : G≠0) :
    -(a*((-F/G)^3-2*(-F/G)*((E-v)/G))+b*((-F/G)^2-(E-v)/G)+c*(-F/G))/G
      =a*F^3/G^4-2*a*F*E/G^3-b*F^2/G^3+b*E/G^2+c*F/G^2
       +v*(2*a*F/G^3-b/G^2) := by
  field_simp
  ring

theorem exact_single [CharZero K] (G w F g g' C l : K)
    (hw : w≠0) (hg : g≠0) (hG : G=w*g)
    (h : -2*C*g'/g^3=l*(2*F/G^3)) :
    l*F= -C*w^3*g' := by
  rw [hG] at h
  field_simp at h
  linear_combination -h

theorem upper_ratio (u v A D L : K)
    (h : 5*L*u= -A) (h' : 5*L^2*v=A^2-2*D*L)
    (he : v= -2*u^2) :
    7*A^2-10*D*L=0 := by
  linear_combination 2*(A-5*L*u)*h -5*h' +25*L^2*he

theorem split_constant (g a b : K) (hg : g≠0)
    (h : b*g-2*b*g=2*(a*g)-a*g) : b= -a := by
  apply (mul_right_cancel₀ hg)
  linear_combination -h

theorem split_slope [CharZero K] (w A b G G' F : K) (hw : w≠0)
    (h : (2*A*w-b)*G-2*(A*w^2-b*w)*G'=2*w*F-b*G) :
    F=A*G+(b-A*w)*G' := by
  apply (mul_left_cancel₀ hw)
  linear_combination -h/2

theorem derivative_remainder (w A b H H' : K) :
    w*(A*(w*H)+(b-A*w)*(H+w*H'))-b*(w*H)=(b-A*w)*w^2*H' := by ring

theorem residue_fraction (w v H H' E' F : K) (hw : w≠0) (hh : H≠0) :
    (v*w^2*H')*F^2/(w*H)^4-w*v*E'/(w*H)^2
      = v*(H'*F^2-w*E'*H^2)/(w^2*H^4) := by
  field_simp

theorem primitive_denominator (w H H' M M' : K) (hw : w≠0) (hh : H≠0) :
    (M'*(w*H^3)-M*(H^3+3*w*H^2*H'))/(w*H^3)^2
      =(w*H*M'-(H+3*w*H')*M)/(w^2*H^4) := by
  field_simp

end Cubic

section Evaluation
variable {K : Type*} [Field K]

theorem lower_weight (j n : K) :
    1+3*j-2*(n-j) = 1+5*j-2*n := by ring

theorem recurrence_term (n d t : K) (h : (1-2*n)*d+t=0) :
    (2*n-1)*d=t := by linear_combination -h

theorem leading_cancellation :
    (1:ℤ)+3*5-2*8=0 := by norm_num

theorem primitive_pivot (i : ℤ) (h : i ≤ 12) : i-16 ≠ 0 := by omega

theorem power_eval (e : K) (he : e≠0) :
    e^97≠0 ∧ e^98=e^97*e := by
  exact ⟨pow_ne_zero _ he,pow_succ _ _⟩

theorem evaluation_square (x y a b c d u : K)
    (h : x*a+y*c=u*x) (g : x*b+y*d=u*y) :
    x*(a*a+b*c)+y*(c*a+d*c)=u^2*x := by
  linear_combination (a+u)*h+c*g

theorem evaluation_product (x y a b c d e f u v : K)
    (h : x*a+y*c=u*x) (g : x*b+y*d=u*y) (k : x*e+y*f=v*x) :
    x*(a*e+b*f)+y*(c*e+d*f)=(u*v)*x := by
  linear_combination e*h+f*g+u*k

theorem kernel_column (x y a b c d : K)
    (h : x*a+y*c=0) (g : x*b+y*d=0) (ht : a*d-b*c≠0) :
    x=0 ∧ y=0 := by
  constructor
  · apply (mul_right_cancel₀ ht)
    linear_combination d*h-c*g
  · apply (mul_right_cancel₀ ht)
    linear_combination a*g-b*h

theorem block_kernel (x a b c d u v w z : K)
    (h : a*u+b*v+c*w+d*z=0) :
    (a*x)*u+(b*x)*v+(c*x)*w+(d*x)*z=0 := by
  linear_combination x*h

theorem nonzero_block (a b : K) (ha : a≠0) (hb : b≠0) : a*b≠0 :=
  mul_ne_zero ha hb

end Evaluation

section Inversion

theorem gap_degree (d b a s n : ℤ) (h : b-a+n-1 ≤ d)
    (h' : d ≤ b-a-s) : n+s ≤ 1 := by omega

theorem double_zero (d b a i n s : ℤ) (h : b-i-a+n ≤ d)
    (h' : d ≤ b-a-s) : s+n ≤ i := by omega

theorem endpoint_transfer (a c i r n t L s : ℤ)
    (hr : 0 ≤ r) (ht : 0 < t) (he : t=L+c*r)
    (ha : 2*c*i ≤ a) (hn : a*r ≤ 2*t*n) (hs : s+n ≤ i) :
    s*t ≤ i*L := by
  have hu := mul_le_mul_of_nonneg_right ha hr
  have hv := mul_le_mul_of_nonneg_left hs ht.le
  nlinarith [congrArg (fun x : ℤ => i*x) he]

theorem endpoint_last (i q L t s : ℤ) (hl : 0 < L)
    (h : i ≤ q-1) (hs : s*t ≤ i*L) : s*t ≤ (q-1)*L :=
  hs.trans (mul_le_mul_of_nonneg_right h hl.le)

theorem first_gap (i L t : ℤ) (hl : 0 < L) (ht : L ≤ t)
    (h : 2*t ≤ i*L) : 2 ≤ i := by nlinarith

theorem symmetric_lower (q t L c r : ℤ) (he : t=L+c*r)
    (h : 2*t ≤ (q-1)*L) : 2*c*r ≤ (q-3)*L := by linarith

theorem endpoint_one (q t L d r : ℤ) (hr : 0 ≤ r) (hl : 0 < L)
    (he : 2*t=d+r) (hd : q*L ≤ d) (h : 2*t ≤ (q-1)*L) : False := by
  linarith

theorem endpoint_strict (q L c r : ℤ) (hr : 0 < r)
    (hl : 0 < L) (hc : L < c) (h : 2*c*r ≤ (q-3)*L) :
    3+2*r < q := by
  by_contra! hq
  nlinarith [mul_lt_mul_of_pos_right hc hr, mul_le_mul_of_nonneg_right hq hl.le]

theorem reflection_center {K : Type*} [Field K]
    (u v : K) (f : K → K) (h : f (-u)=f u) :
    f (-u)-(f u-v)=v := by rw [h]; ring

theorem reflection_scale {K : Type*} [Field K]
    (u v a : K) (f : K → K) :
    a*((f u+f (-u)-v)-f (-u))= -(a*(v-f u)) := by ring

theorem cross_term {K : Type*} [Field K] (B p q n H D A A' F F' R : K) :
    B*p*(A'*R*H+q*D*F)-B*q*(p*R*D*A+H*F')+
       n*(p*R*D*A-q*D*F)
     =-q*(B*H*F'-(B*p-n)*D*F)+p*R*(B*H*A'-(B*q-n)*D*A) := by ring

theorem degree_test {K : Type*} [Field K] (B p n m u : K)
    (h : B*m*u=(B*p-n)*(B*u)) (hb : B≠0) (hu : u≠0) :
    m=B*p-n := by
  apply (mul_right_cancel₀ hu)
  apply (mul_left_cancel₀ hb)
  linear_combination h

end Inversion

section Degree
theorem degree_accumulation (D p q C j H : ℤ)
    (h : (D-j*q)*C ≤ H + j*(p*C-1)) :
    (D-j*p*q)*C+j*((p*q-p-q)*C+1) ≤ H := by linarith

theorem lower_at_least_q (p q : ℤ) (h : 3 ≤ q) (hp : q<p) :
    q ≤ p*q-p-q := by nlinarith

theorem lower_at_two (p : ℤ) (h : 5 ≤ p) : 2 ≤ p*2-p-2 := by omega

theorem positive_loss (w q C j : ℤ)
    (hw : q ≤ w) (hc : 0 < C) (hq : 0 < q) (hj : 0 < j) :
    q*C < j*(w*C+1) := by
  have hg : 0 < w := by omega
  have hk : 0 < w*C+1 := by positivity
  nlinarith [mul_le_mul_of_nonneg_right hw hc.le,
      mul_le_mul_of_nonneg_right (show 1 ≤ j by omega) hk.le]

theorem exception_shape (j C t : ℤ)
    (ht : 0 ≤ t) (hj : 0 < j) (hc : 0 < C)
    (h : t*C+j*(C+1) ≤ 2*C) : j=1 ∧ t=0 := by
  have h1 : j=1 := by
    by_contra h'
    have hj' : 2 ≤ j := by omega
    nlinarith [mul_nonneg ht hc.le]
  subst j
  constructor
  · rfl
  · by_contra h'
    have ht' : 1 ≤ t := by omega
    nlinarith

theorem affine_min (B C m : ℤ) (hc : 0 < C) (hm : m < 2*B) :
    m*C < 2*C*B := by nlinarith

theorem gap_cap (B C m : ℤ) (hc : B ≤ C) (hb : 0 < B)
    (h : m*C ≤ 11*B) : m ≤ 11 := by
  by_contra! ht
  nlinarith

theorem edge_fraction (j B ell D : ℤ) (h : (j+3*B)*D=B*ell) :
    (4*B+j)*D=B*(D+ell) := by linarith

theorem conductor_bound (p q C : ℤ) :
    (p*C-C)*q*C+C*(1-p*C)=(p*q-p-q)*C^2+C := by ring

theorem endpoint_bound (e : ℤ) (h : 7*e ≤ 20) : e ≤ 2 := by omega

theorem affine_contradiction (u v : ℤ) (h : 2 ≤ u)
    (hk : u = 2*v+1) : 3 ≤ u := by omega

end Degree

section Persistence

theorem critical_rise (m J r s : ℚ) (hj : 0 < J) (hr : r < s) :
    (1-r)*(m*(1-s)-J) < (1-s)*(m*(1-r)-J) := by nlinarith [mul_lt_mul_of_pos_right hr hj]

theorem strict_interval (A B m J r s : ℚ)
    (hj : 0 < J) (hr : r < s)
    (hl : A=m*(1-r)-J) (hu : B=m*(1-s)-J)
    (h : A*(1-s) ≤ B*(1-r)) : False := by
  have h1 := critical_rise m J r s hj hr
  rw [hl,hu] at h
  linarith

theorem slope_frontier (l r j a : ℚ) (h : l<r)
    (h1 : a-r*j=1-r) (h2 : a-l*j ≤ 1-l) :
    j ≤ 1 := by nlinarith

theorem node_ode {K : Type*} [Field K] (p E J H F H' F' : K) :
    -p*E*H*F'+J*p*H'*F= -p*(E*H*F'-J*H'*F) := by ring

theorem distinct_node (l d : ℤ) (hd : 2 ≤ d) (h : l=d) : l≠1 := by omega

theorem slope_identity (W R K a L : ℤ) (hw : W=R*L-K*a) :
    a*(R-K)-W=R*(a-L) := by rw [hw]; ring

theorem coefficient_drop (B x y t : ℤ)
    (h : x ∣ y) (hv : B ∣ x*t) (hu : ¬ B ∣ y*t) : False := by
  obtain ⟨n,hn⟩ := h
  rw [hn, mul_right_comm] at hu
  exact hu (dvd_mul_of_dvd_left hv n)

theorem strict_gcd (B x y t g : ℤ)
    (h : g ∣ y) (hv : B ∣ x*t) (hu : ¬ B ∣ y*t)
    (hd : g≤x) : g<x := by
  have hn : g ≠ x := by
    intro he
    subst g
    exact coefficient_drop B x y t h hv hu
  omega

theorem low_orbit (v m e j f : ℤ)
    (hp : 0 ≤ m*(j+e)-f*v) :
    f*v-m*j ≤ m*e := by linarith

end Persistence

#print axioms pole_sum
#print axioms projection_bound
#print axioms rectangle_cost
#print axioms residue_mass
#print axioms lone_axis
#print axioms lone_index
#print axioms lone_contact
#print axioms roots_square
#print axioms normalized_square
#print axioms square_vs_linear
#print axioms odd_step
#print axioms cost_saving
#print axioms delete_graphs
#print axioms integral_rounding
#print axioms forced_layer
#print axioms gaps_condition
#print axioms slope_equation
#print axioms horizontal_difference
#print axioms incoming_difference
#print axioms next_difference
#print axioms no_last_tie
#print axioms simple_pole
#print axioms remaining_width
#print axioms terminal_check
#print axioms axis_bound
#print axioms difference_seven
#print axioms difference_six
#print axioms triple_pole
#print axioms axis_nine
#print axioms second_cutoff
#print axioms weight_shift
#print axioms no_final_pivot
#print axioms zero_width_orbit
#print axioms second_orbit
#print axioms single_chart
#print axioms split_chart
#print axioms split_jacobian
#print axioms trace_cubic
#print axioms trace_slope
#print axioms trace_difference
#print axioms trace_reduction
#print axioms exact_single
#print axioms upper_ratio
#print axioms split_constant
#print axioms split_slope
#print axioms derivative_remainder
#print axioms residue_fraction
#print axioms primitive_denominator
#print axioms lower_weight
#print axioms recurrence_term
#print axioms leading_cancellation
#print axioms primitive_pivot
#print axioms power_eval
#print axioms evaluation_square
#print axioms evaluation_product
#print axioms kernel_column
#print axioms block_kernel
#print axioms nonzero_block
#print axioms gap_degree
#print axioms double_zero
#print axioms endpoint_transfer
#print axioms endpoint_last
#print axioms first_gap
#print axioms symmetric_lower
#print axioms endpoint_one
#print axioms endpoint_strict
#print axioms reflection_center
#print axioms reflection_scale
#print axioms cross_term
#print axioms degree_test
#print axioms degree_accumulation
#print axioms lower_at_least_q
#print axioms lower_at_two
#print axioms positive_loss
#print axioms exception_shape
#print axioms affine_min
#print axioms gap_cap
#print axioms edge_fraction
#print axioms conductor_bound
#print axioms endpoint_bound
#print axioms affine_contradiction
#print axioms critical_rise
#print axioms strict_interval
#print axioms slope_frontier
#print axioms node_ode
#print axioms distinct_node
#print axioms slope_identity
#print axioms coefficient_drop
#print axioms strict_gcd
#print axioms low_orbit

end OrbitHeight
