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
namespace OddMoments

section Cancel
variable {K : Type*} [Field K]

theorem cancel_last (i c d : K) :
    (2*i+1)*(c-d)-(i-(2*i+1)*d)=(2*i+1)*c-i := by ring

theorem combine_moment (c z : K) :
    -(2*c-1)*(1-z)^2+3*(1+z)^2=2*(-(c-2)*(1-z)^2+6*z) := by ring

theorem third_root (c z : K) (h : z^2+z+1=0) :
    -(c-2)*(1-z)^2+6*z=3*z*c := by
  linear_combination -(c-2)*h

theorem cube_gain (x y d : ℤ) (b : ℕ) (h : x-y=3^(b+1)*d) :
    (3:ℤ)^(b+2) ∣ x^3-y^3 := by
  have he : x = y+3^(b+1)*d := by rw [←h]; ring
  rw [he]
  refine ⟨y^2*d+3^(b+1)*y*d^2+3^b*3^(b+1)*d^3, ?_⟩
  ring

theorem bound_first (e i k : ℚ) (he : 5≤e) (hi : 2≤ i) (hk : k≤e-4) :
    4≤(i-1)*e-k := by nlinarith

theorem bound_odd (e i k : ℚ) (he : 8≤e) (hi : 5≤ i) (hk : k≤e-4) :
    3≤(i/2-1)*e-i-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hi)]

theorem bound_even (e i k : ℚ) (he : 8≤e) (hi : 6≤ i) (hk : k≤e-4) :
    6≤(i/2-1)*e-i-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hi)]

theorem skip_positive (e i k : ℚ) (he : 6≤e) (hi : 5≤ i)
    (hk : k≤(i-2)/2) : 0<(i/2-1)*e-i-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hi)]

theorem diff_shift (k d h : ℕ) (hd : 23*d ≤ 27*k)
    (hh : h ≤ d) : 46*h < 27*(2*(k+1)) := by omega

theorem greater_even (c L A : ℕ) (he : 22≤c)
    (ha : 2≤A) (hl : L+A+1≤c) (hb : L ∣ 2*A^2-1) :
    c+L < 2*c-4 := by
  by_cases h : 4 ≤ A
  · omega
  have h' : A=2 ∨ A=3 := by omega
  rcases h' with h'|h' <;> subst A <;> norm_num at hb <;>
    have := Nat.le_of_dvd (by decide) hb <;> omega

end Cancel


section Jets
variable {T K : Type*} [Field K]

theorem commute_iter (d g : T → T) (h : Function.Commute d g)
    (n : ℕ) (x : T) : g (d^[n] x) = d^[n] (g x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ←h, ih]

theorem lower_order (d : T → T) (ord : ℕ → T → Prop)
    (h : ∀ a y, ord (a+1) y → ord a (d y))
    (j b : ℕ) (v : T) (hv : ord (j+b) v) :
    ord b (d^[j] v) := by
  induction j generalizing v with
  | zero => simpa using hv
  | succ j ih =>
    rw [Function.iterate_succ_apply]
    apply ih
    apply h
    simpa [Nat.succ_add] using hv

theorem jet_identity (d g : T → T) (ev : T → K) (ord : ℕ → T → Prop)
    (D : K → K) (p : K) (hp : p≠0) (v : T)
    (comm : Function.Commute d g)
    (step : ∀ a y, ord (a+1) y → ord a (d y))
    (van : ∀ a y, ord (a+1) y → ev y = 0)
    (split : ∀ y, ev (g y)=D (ev y)-p*ev (d y))
    (j b : ℕ) (jac : ord (j+(b+1)) (g v)) :
    ev (d^[j+1] v) = D (ev (d^[j] v))/p := by
  have hz := van b _ (lower_order d ord step j (b+1) (g v) jac)
  rw [←commute_iter d g comm, split] at hz
  rw [Function.iterate_succ_apply', eq_div_iff hp]
  linear_combination -hz

theorem normalized_commutator (p r b c d w m : K) (hp : p≠0) :
    (c*p-b*w)/p^2-r*((d*p-b*m)/p^2)/p =
    (c-((w*b+r*d)*p-r*b*m)/p^2)/p := by
  field_simp
  ring

theorem next_denominator (a b f g j : K) (hf : f≠0) (m : ℕ) :
    (b*f^ (m+1)-a*j*f^m*g)/(f^(m+1))^2/f =
       (f*b-j*g*a)/f^(m+3) := by
  simp only [pow_succ]
  field_simp

end Jets


section Endpoint

theorem gap_deduct (j N M a b : ℚ)
    (hj : 1≤j) (h : j*N-M≤(2*j-1)*b) (hb : b≤N-a-2) :
    (2*j-1)*(a+2) ≤ (j-1)*N+M := by
  nlinarith [mul_nonneg (show 0≤2*j-1 by linarith) (sub_nonneg.mpr hb)]

theorem gap_scale (j q p B t L a : ℚ)
    (hj : 1≤j) (hB : 0<B) (hL : 0<L)
    (ha : 2*B*t≤a*L)
    (h : (2*j-1)*(a+2) ≤ (j-1)*(B*q)+B*p) :
    2*(2*j-1)*t < (j-2)*(q*L)+(p+q)*L := by
  apply lt_of_mul_lt_mul_left _ hB.le
  have hr : 0<2*j-1 := by linarith
  have hs : 2*B*t < (a+2)*L := by linarith
  linarith [mul_lt_mul_of_pos_left hs hr,mul_le_mul_of_nonneg_right h hL.le]

theorem three_tau (c t x y : ℚ)
    (hc : 4≤c) (ht : 0<t) (hy : y≤(2*c-3)*t)
    (h : 2*(2*(2*c-3)-1)*t < ((2*c-3)-2)*x+y) :
    3*t < x := by
  by_contra! hn
  linarith [mul_le_mul_of_nonneg_left hn (show 0≤2*c-5 by linarith)]

theorem force_large_A (A t d x : ℚ)
    (hd : 0<d) (hd' : d≤2*t)
    (hx : 3*t<x) (h : x≤A*d-t) : 2<A := by
  by_contra! hn
  nlinarith

theorem force_one (l : ℕ) (ho : Odd l) (x y : ℚ)
    (hy : 0<y) (h : (l+1:ℚ)*y≤x) (k : x<4*y) : l=1 := by
  have hl : (l:ℚ)<3 := by
    by_contra! hn
    nlinarith
  have ht : l<3 := by exact_mod_cast hl
  obtain ⟨j,hj⟩:=ho
  omega

end Endpoint


section Split
theorem shift_general (a g j : ℚ) (hg : 2≤g) (hj : 0≤j) :
    j*(a+1)-1 ≤ j*(a-g)+3*j*(g-1) := by
  nlinarith

theorem low_revert (a g : ℚ) (hh : 2*(g+1)≤a+1) :
    a+1≤2*(a-g) := by linarith

theorem split_bound (a g e k j t u : ℚ)
    (hh : 1≤a) (hk : 1<k) (he : k≤e) (hj : 0<j)
    (hu : (e-1)*(a-g)≤u) (ha : a+1≤2*(a-g))
    (ht : t≤j*(a+1)-1) :
    t≤2*j*u/(k-1) := by
  have hk' : 0<k-1 := by linarith
  have hn : (k-1)*(a+1)≤2*u := by
    nlinarith [mul_nonneg (sub_nonneg.mpr he) (show 0≤a-g by linarith),
      mul_le_mul_of_nonneg_left ha hk'.le]
  apply (le_div_iff₀ hk').mpr
  linarith [mul_le_mul_of_nonneg_left hn hj.le,mul_le_mul_of_nonneg_right ht hk'.le]

theorem split_fraction (N S M j P k : ℚ)
    (hN : 0<N) (hj : 0<j) (hk : 23≤k)
    (hp : P<j*N/2) (hm : M<5*N)
    (h : j*N-P≤3*j*S+2*j*M/(k-1)) :
    N/66<S := by
  have hb : 2*j*M/(k-1) < 10*j*N/22 := by
    rw [div_lt_div_iff₀ (by linarith : 0<k-1) (by norm_num : (0:ℚ)<22)]
    linarith [mul_lt_mul_of_pos_left hm hj,
      mul_nonneg (show 0≤k-23 by linarith) (mul_pos hj hN).le]
  apply lt_of_mul_lt_mul_left _ hj.le
  linarith

theorem exact_mass (c r d t : ℚ) (hd : d=2*t-r) (ht : t=1+c*r) :
    (2*c-3)*(4*c*d)-4*(2*c-1)*((c-3)*d-t)+2 =
      20*c*d-12*d-2 := by
  rw [hd,ht]
  ring

theorem force_exception (N P H e mass : ℚ) (he : 0<e)
    (hh : H≤N/2) (hu : mass≤5*N) (hp : P<(e/4-1)*N)
    (h : (e-1)*N-P≤e*(H+mass/20)) : False := by
  linarith [mul_le_mul_of_nonneg_left hh he.le,
    mul_le_mul_of_nonneg_left hu he.le]

end Split


section Tree

theorem weights (L v δ γ ν k : ℚ) (hL : 0<L) (hd : 0<δ)
    (h : (L+v*δ)*k=(γ*L+ν)*v) (hv : 0<v)
    (hv' : ν≤γ*v*δ) (hk : k*δ≤ν) :
    ν=γ*v*δ := by
  by_contra! hn
  have hh := mul_lt_mul_of_pos_left (lt_of_le_of_ne hv' hn) hL
  have hg := mul_le_mul_of_nonneg_left hk (show 0≤L+v*δ by positivity)
  linarith [congrArg (fun a => a*δ) h]

theorem tree_lower (x m t l : ℚ)
    (hx : 1<x) (ht : 1≤t) (hl : 1≤l) (hm : 2*t≤m) :
    m/2*(x-1)≤(m-t)*(x-1)+(t-1)*(l-1) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hl)]

theorem triple_lower (x m t l : ℚ)
    (hx : 3<x) (ht : 1≤t) (hl : 3≤l) (hm : 3*t≤m) (hn : 6≤m) :
    m*(2*x-1)/3≤(m-t)*(x-1)+(t-1)*(l-1) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hl),
    mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr hx.le)]

theorem compact_four (x : ℚ) (hx : 0<x) :
    1/4-1/x < (x-1)/40 := by
  field_simp
  nlinarith [sq_nonneg (2*x-11)]

theorem compact_three (x : ℚ) (hx : 0<x) :
    1/3-1/x < (2*x-1)/60 := by
  field_simp
  nlinarith [sq_nonneg (4*x-21)]

theorem twenty_min (x : ℚ) (hx : 0<x) :
    265/21<x+40/x := by
  field_simp
  nlinarith [sq_nonneg (42*x-265)]

theorem defect_six (x n : ℚ) (hx : 0<x) (hn : 4*x<n)
    (hm : 2*x+240/x+n<76) : 24<n ∧ n<80/3 := by
  have h43 : 43<2*x+240/x := by
    field_simp
    nlinarith [sq_nonneg (4*x-43)]
  have hl : 0<n := by linarith
  have hb : x*n<480 := by
    nlinarith [mul_lt_mul_of_pos_right (show n<33 by linarith) hx,
      show x<33/4 by linarith]
  have hi : n/2+960/n<2*x+240/x := by
    field_simp
    nlinarith [mul_pos (sub_pos.mpr hn) (sub_pos.mpr hb)]
  have hv : (n-24)*(3*n-80)<0 := by
    have h : n/2+960/n+n<76 := by linarith
    field_simp at h
    nlinarith
  constructor <;> nlinarith

end Tree


section Rotation

theorem degree_rotation (p q N M D E e : ℤ)
    (h1 : q ∣ M-p*N) (h2 : q ∣ D-p*(E-N))
    (h3 : M+D=q*e+p) : q ∣ p*(E-1) := by
  obtain ⟨a,ha⟩:=h1
  obtain ⟨b,hb⟩:=h2
  refine ⟨e-a-b,?_⟩
  linear_combination h3-ha-hb

theorem center_contradiction (p q E e v d : ℤ) (hq : q≠0) (h : q ∣ E-1)
    (hc : (E-1)*(q+v*p)=q*(e*v-1))
    (hd : d ∣ v) (hne : ¬ d ∣ E) : False := by
  obtain ⟨a,ha⟩:=h
  rw [ha,mul_assoc] at hc
  have hh := mul_left_cancel₀ hq hc
  have he : E=v*(e-a*p) := by linear_combination ha+hh
  exact hne (hd.trans ⟨e-a*p,he⟩)

theorem center_ratio (r v d w : ℚ)
    (hr : r≠0) (hd : d=r+v) :
    2*d/r+2*v*(w-1/r)=2+2*v*w := by
  rw [hd]
  field_simp
  ring

theorem terminal_slope (v beta e w : ℚ)
    (h : (1+beta/2)*(2+2*v*w)=e+w) :
    (v*(beta+2)-1)*w=e-beta-2 := by
  linear_combination h

theorem forced_width (v r n w : ℚ) (hr : r≠0) :
    r*(2*(r+v)/r-1)+r*(n/r-1)+(2*v-1)*(2+2*v*w-1) =
      2*v+n+(2*v-1)*(1+2*v*w) := by
  field_simp
  ring

theorem coordinate_elementary (a d n K : ℤ)
    (ha : a*n=d*K+1) :
    d*(K-1)+1-d*(2*a-1)=a*(n-2*d) := by
  linear_combination -ha

theorem not_zero_monomial (m d n : ℚ) (hm : 1≤m)
    (hn : 2*d<n) : d*(2*m-1)<(m*n-1)-d+1 := by nlinarith

theorem remaining_exponent (d K k j n : ℤ) :
    d*(K-2*k)+j*(n-2*d)+k*n=d*K+(j+k)*(n-2*d) := by ring

theorem volume_unit (h fy fw gy gw dy : ℚ) (hu : h ≠ 0) :
    fw*((gy+gw*dy)/h) - ((fy+fw*dy)/h)*gw = (fw*gy-fy*gw)/h := by
  field_simp
  ring

end Rotation


section Projection

theorem projected_monomial (m n a b z : ℚ) (hm : m≠0) (hb : b≠0) :
    m*b*(n*a/(m*b)*z)-n*a*z=0 := by
  field_simp
  ring

theorem unique_low_exponent (K j d m n l : ℤ) (hl : 0<l) (hn : m*d<n) :
    d*(K-j)-l*n < d*(K-j-l*m) := by
  linarith [mul_lt_mul_of_pos_left hn hl]

theorem incompatible (n d K : ℤ) (hd : 0<d) (hn : d<n)
    (h : n ∣ d*K+1) (h' : n ∣ d*(K-1)+1) : False := by
  have h1 := dvd_sub h h'
  rw [show d*K+1-(d*(K-1)+1)=d by ring] at h1
  exact (not_le.mpr hn) (Int.le_of_dvd hd h1)

theorem unit_cutoff (x : ℚ) (hx : x≤1+x/2) : x≤2 := by linarith

theorem all_ordinary_degrees (r v n x : ℚ) (hr : r≠0) :
    r*(2*(r+v)/r-1)+r*(n/r-1)+(2*v-1)*(x-1)
    = 2*v+n+(2*v-1)*(x-1) := by
  field_simp
  ring

end Projection

#print axioms cancel_last
#print axioms combine_moment
#print axioms third_root
#print axioms cube_gain
#print axioms bound_first
#print axioms bound_odd
#print axioms bound_even
#print axioms skip_positive
#print axioms diff_shift
#print axioms greater_even
#print axioms commute_iter
#print axioms lower_order
#print axioms jet_identity
#print axioms normalized_commutator
#print axioms next_denominator
#print axioms gap_deduct
#print axioms gap_scale
#print axioms three_tau
#print axioms force_large_A
#print axioms force_one
#print axioms shift_general
#print axioms low_revert
#print axioms split_bound
#print axioms split_fraction
#print axioms exact_mass
#print axioms force_exception
#print axioms weights
#print axioms tree_lower
#print axioms triple_lower
#print axioms compact_four
#print axioms compact_three
#print axioms twenty_min
#print axioms defect_six
#print axioms degree_rotation
#print axioms center_contradiction
#print axioms center_ratio
#print axioms terminal_slope
#print axioms forced_width
#print axioms coordinate_elementary
#print axioms not_zero_monomial
#print axioms remaining_exponent
#print axioms volume_unit
#print axioms projected_monomial
#print axioms unique_low_exponent
#print axioms incompatible
#print axioms unit_cutoff
#print axioms all_ordinary_degrees

end OddMoments
