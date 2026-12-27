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
namespace Relations

section LocalDegree

theorem ratio_logarithm (q p F G D E L : ℚ)
    (he : L*(q*F*E-p*G*D) = -1) (hf : F ≠ 0) (hg : G ≠ 0) (hl : L ≠ 0) :
    q*(E/G)-p*(D/F) = -1/(L*F*G) := by
  field_simp
  linarith

theorem determinant_unit (q p F G D E L : ℚ)
    (he : L*(q*F*E-p*G*D) = -1) :
    q*F*E-p*G*D ≠ 0 := by
  intro h
  rw [h,mul_zero] at he
  norm_num at he

theorem intermediate_coprime (s m δ : ℕ) (hd : δ ∣ s*m-1)
    (hs : 0 < s*m) : Nat.Coprime δ m := by
  have h : Nat.gcd δ m ∣ s*m-1 := dvd_trans (Nat.gcd_dvd_left ..) hd
  have h' : Nat.gcd δ m ∣ s*m := dvd_mul_of_dvd_right (Nat.gcd_dvd_right ..) s
  have h'' := Nat.dvd_sub h' h
  have hs' : s*m-(s*m-1) = 1 := by omega
  rw [hs'] at h''
  exact Nat.eq_one_of_dvd_one h''

theorem intermediate_product (s m δ p q : ℕ) (hd : δ ∣ s*m-1)
    (hs : 0 < s*m) (hn : δ ∣ p*q*m) : δ ∣ p*q :=
  (intermediate_coprime s m δ hd hs).dvd_of_dvd_mul_right hn

theorem shared_congruence (s m δ x y a b : ℤ)
    (ha : δ*(a+b)=s*m-x-y) (hd : δ ∣ s*m-1) :
    δ ∣ x+y-1 := by
  obtain ⟨k,hk⟩ := hd
  exact ⟨k-a-b, by linarith⟩

theorem unique_shared_root (x y m δ : ℤ) (hx : 1 ≤ x+y)
    (hm : x+y ≤ m) (hd : m ≤ δ) (hv : δ ∣ x+y-1) :
    x+y = 1 := by
  by_contra h
  have hpos : 0 < x+y-1 := by omega
  have := Int.le_of_dvd hpos hv
  omega

theorem local_bound (q m δ a x : ℤ)
    (hq : 1 < q) (hm : x ≤ m) (he : δ*a=q*m-x)
    (ha : a < q) (hd : 0 < δ) : m ≤ δ := by
  have h := mul_le_mul_of_nonneg_left (show a ≤ q-1 by omega) hd.le
  by_contra hm'
  nlinarith [mul_pos (sub_pos.mpr hq) (sub_pos.mpr (show δ < m by omega))]

theorem cyclic_difference (q p m δ a b e : ℤ)
    (ha : δ*a=q*m-e) (hb : δ*b=p*m-(1-e)) :
    δ*(q*b-p*a) = p*e-q*(1-e) := by
  linear_combination q*hb-p*ha

theorem cyclic_order (q p m δ a b e : ℤ)
    (ha : δ*a=q*m-e) (hb : δ*b=p*m-(1-e)) :
    δ*(a+b) = (p+q)*m-1 := by linarith

theorem short_second_degree (q m δ : ℤ)
    (hq : 3 ≤ q) (hm : 1 ≤ m) (he : 2*δ=q*m-1) (hd : δ ≤ m) :
    q=3 ∧ m=1 ∧ δ=1 := by
  have h₁ : m ≤ 1 := by nlinarith
  have h₂ : m=1 := by omega
  rw [h₂] at he
  omega

theorem contamination_excluded (q m k a : ℤ)
    (hq : 0 < q) (hm : k ≤ m) (hk : 0 < k)
    (ha : a < q) (he : q*m ≤ k*a) : False := by
  nlinarith

end LocalDegree

section ScaledRoots

theorem weighted_exponent_unique (a b i j c : ℚ)
    (h : 0 < c) (he : a+b+c*i=a+b+c*j) : i=j := by
  apply mul_left_cancel₀ h.ne'
  linarith

theorem quadratic_formula_factor {R : Type*} [CommRing R] (A B C v : R) :
    (2*B*v+A)^2 - (A^2-4*B*C) = 4*B*(B*v^2+A*v+C) := by ring

theorem two_local_graphs {R : Type*} [CommRing R] (v w z : R) :
    (v+w)^2-4*(v*w)=(v-w)^2 ∧
    z^2-(v+w)*z+v*w=(z-v)*(z-w) := by
  constructor <;> ring

theorem quadratic_branch {R : Type*} [CommRing R] (c z : R) :
    4*c*(1+z+c*z^2)-(4*c-1) = (1+2*c*z)^2 := by ring

theorem symmetric_product (a b c d : ℚ) (hc : c ≠ 0) :
    (a+b*d)/(2*c)*(a-b*d)/(2*c)=(a^2-b^2*d^2)/(4*c^2) := by
  field_simp
  ring

theorem contact_point (p q F G D E c : ℚ) (hd : D=0)
    (he : q*F*E-p*D*G=c) (hc : c ≠ 0) : E ≠ 0 := by
  intro h
  rw [hd,h] at he
  apply hc
  linarith

theorem leading_coefficient_recurrence (p q c i a b d : ℚ)
    (he : q*(i*d+(i-1)*b+c*(i-2)*a)=p*(b+2*c*a)) :
    q*i*d=(p-q*i+q)*b+(2*p-q*i+2*q)*c*a := by linarith

theorem class_root_count (h R c δ N m p q w : ℚ)
    (hd : δ*N=p*q*m) (hc : h*c=δ*w) :
    R*h*c*N=R*(p*q*m)*w := by
  linear_combination R*N*hc + R*w*hd

theorem class_loss (h c δ w a m q x : ℚ)
    (ha : δ*a=q*m-x) (he : h*c=δ*w) :
    h*c*a=(q*m-x)*w := by
  linear_combination a*he + w*ha

end ScaledRoots

section Degrees

theorem simple_low_bound (q X a : ℚ) (hq : 1 < q)
    (hl : (q-1)*X ≤ a) (ha : a ≤ q-1) : X ≤ 1 := by
  by_contra! h
  nlinarith [mul_pos (sub_pos.mpr hq) (sub_pos.mpr h)]

theorem lost_degree_sum (p q X a b x y : ℚ)
    (hx : x ≤ q*X) (hy : y ≤ p*X)
    (ht : q*X-a+(p*X-b) ≤ X) :
    x-a+(y-b) ≤ X := by linarith

theorem degree_saturation (p q n a b x y : ℤ)
    (hp : 0 < p) (hq : 0 < q)
    (ha : a ≤ x) (hb : b ≤ y)
    (hx : p*x ≤ n) (hy : q*y ≤ n)
    (hlow : x < q ∨ y < p)
    (hn : n ≤ p*q) (hl : q*(n-p*a)+p*(n-q*b) ≤ n) :
    a=x ∧ b=y := by
  have h₁ := mul_le_mul_of_nonneg_left hx hq.le
  have h₂ := mul_le_mul_of_nonneg_left hy hp.le
  have hd : x-a+(y-b) < 1 := by
    by_contra! h
    have he := mul_le_mul_of_nonneg_left h (mul_pos hp hq).le
    have heq : n=p*q := by nlinarith
    rcases hlow with hx'|hy'
    · have hm := mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left hx' hp) hq
      nlinarith
    · have hm := mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left hy' hq) hp
      nlinarith
  omega

theorem local_weight_difference (p q m n δ a b e : ℤ)
    (hn : δ*n=p*q*m)
    (ha : δ*a=q*m-e) (hb : δ*b=p*m-(1-e)) :
    δ*(n-p*a)=p*e ∧ δ*(n-q*b)=q*(1-e) := by
  constructor
  · linear_combination hn - p*ha
  · linear_combination hn - q*hb

theorem scaled_zero_test (x y m : ℤ)
    (hy : 0 ≤ y) (hl : x+y ≤ m) (he : m ≤ x) :
    x=m ∧ y=0 := by omega

theorem quadratic_classes (a b i j : ℤ)
    (ha : 0 < a) (hb : 0 < b) (hi : 0 < i) (hj : 0 < j)
    (he : i*a+j*b ≤ 2) : i=1 ∧ a=1 ∧ j=1 ∧ b=1 := by
  have h₁ : 1 ≤ i*a := mul_pos hi ha
  have h₂ : 1 ≤ j*b := mul_pos hj hb
  have h₃ : i ≤ i*a := by nlinarith
  have h₄ : a ≤ i*a := by nlinarith
  have h₅ : j ≤ j*b := by nlinarith
  have h₆ : b ≤ j*b := by nlinarith
  omega

end Degrees

section Branching

theorem eliminate_poles (g d r l q b n : ℤ)
    (hd : 2*g=d-r)
    (hv : 2*g-2 = -2*n+q*(b+1)+n-r-l) :
    d=q*(b+1)-n+2-l := by linarith

theorem quadratic_discriminant_cost (q n b l j e : ℤ)
    (hd : q+e=q*(b+1)-n+2-l) (hn : n=q*b+j) :
    e=2-j-l := by linarith

theorem linear_cost_interval (l j e : ℤ)
    (hl : 0 ≤ l) (hj : 0 ≤ j) (he : 0 ≤ e)
    (hpos : 0 < j ∨ 0 < l) (ht : e=2-j-l) :
    e ≤ 1 ∧ l ≤ 2 ∧ (e=1 → j+l=1) := by omega

theorem weight_is_linear (q e i j : ℤ)
    (hq : 1 < q) (he : e ≤ 1) (hj : 0 ≤ j)
    (ht : q*i+j ≤ q+e) : i ≤ 1 := by nlinarith

theorem surviving_case (e l : ℤ)
    (he : 0 < e) (hl : 0 < l) (ht : e=2-l) :
    e=1 ∧ l=1 := by omega

end Branching

section Differentiation

theorem derivative_of_relation {R : Type*} [CommRing R]
    (z a b e v da db de dv dz dd : R)
    (h₁ : 2*z*dz=dd)
    (h₂ : 2*b*dv+2*db*v=de*z+e*dz-da)
    (h₃ : 2*b*v=e*z-a) :
    4*b^2*(z*dv)=2*z^2*(b*de-e*db)+b*e*dd-2*z*(b*da-a*db) := by
  linear_combination 2*b*z*h₂ + b*e*h₁ - 2*z*db*h₃

theorem paired_bracket {R : Type*} [CommRing R]
    (z a b c : R) (hz : 2*z*a=b*c) (r : R) (hr : c=z*r) :
    z*(2*a-b*r)=0 := by
  linear_combination hz + b*hr

theorem pole_rate (e p q L : ℚ) (he : e+(p+q)*L=1) :
    1-e-(q+1)*L=(p-1)*L := by linarith

theorem bracket_rate (p q L d : ℚ)
    (hp : 1 < p) (hq : 1 < q) (hd : q ≤ 2*d) (hl : 0 < L) :
    0 < (p-1+d)*L := mul_pos (by linarith) hl

theorem contracted_no_zero (k j : ℤ) (hj : 0 ≤ j)
    (hr : j+k-1 ≤ k-j) : j=0 := by omega

theorem noncontracted_zero (k j : ℤ) (hj : 0 < j)
    (hk : k=2*j) (h : k-1-j ≤ 0) : k-1-j=0 := by omega

theorem vanishing_order (k j : ℤ)
    (he : j+k-1 ≤ 2*k-j) (hd : k ≤ 2*j) :
    (2*j=k ∨ 2*j=k+1) ∧ k-j=k/2 := by omega

theorem odd_order (k j : ℤ)
    (he : j+k-1 ≤ 2*k-j) (hd : k ≤ 2*j) (ho : k%2=1) :
    2*j=k+1 ∧ 2*(k-j)=k-1 := by omega

theorem mixed_degree (m t q δ d : ℤ)
    (hm : m=2*t+1) (hv : 2*δ=q*m-1) (hd : 2*d=q+1) :
    (q+1)*m-δ-1-m*d=t ∧ m*d-δ=t+1 := by
  constructor <;> nlinarith [congrArg (fun a => a*m) hd]

theorem square_zero_odd (m q δ : ℤ)
    (he : 2*δ=q*m-1) : m%2=1 ∧ q%2=1 := by
  have hp : (q*m)%2=1 := by omega
  rw [Int.mul_emod] at hp
  by_cases h : m%2=0
  · rw [h,mul_zero] at hp
    omega
  · have hm : m%2=1 := by omega
    rw [hm,mul_one] at hp
    exact ⟨hm,by omega⟩

end Differentiation

section Extension

theorem two_sign_chart {R : Type*} [CommRing R] (x t c : R) :
    (t*x-c)^2-c^2 = t*(t*x^2-2*c*x) := by ring

theorem rational_chart {R : Type*} [CommRing R]
    (y u c s f w z : R) (hz : z=w*y-c)
    (he : z^2=w*(s*u+f)+c^2) :
    w*(w*y^2-2*c*y-s*u-f)=0 := by
  rw [hz] at he
  linear_combination he

theorem two_sign_pullback {R : Type*} [CommRing R]
    (g s z c t n : R)
    (hs : s*g=z+c) (ht : t*n=z-c) :
    s*g-t*n=2*c := by linear_combination hs-ht

theorem contracted_signs (k l r m d : ℤ)
    (hm : m=2*l+1) (he : k+l=m) (hd : d=m*r-l*r) :
    k=l+1 ∧ d=k*r := by
  have hk : k=l+1 := by omega
  constructor
  · exact hk
  · linear_combination hd - r*he

theorem pole_relation_limit (p m q δ b : ℤ)
    (hd : 2*δ=q*m-1) (hb : b*δ=p*m) :
    δ*(b+2)=(p+q)*m-1 := by linarith

theorem parity_loss (m t : ℤ) (ht : m=2*t+1) :
    m-2*t=1 ∧ m-t=t+1 := by omega

theorem odd_single_class (m k : ℤ)
    (hm : m%2=1) (hk : m=k) : k%2=1 := by omega

theorem relative_poles (q p A B d : ℚ)
    (hd : 2*d=q+1) (ha : A=p-1+d) (hb : B=1+2*A) :
    B=2*p+q := by linarith

end Extension

section Normalization

theorem reduce_even {R : Type*} [CommRing R] (m w u f g l : R)
    (he : w*m^2=g^2*(l*u+w*f)) :
    w*(m^2-f*g^2)=l*(u*g^2) := by
  linear_combination he

theorem recover_parameter {R : Type*} [CommRing R]
    (s t x m y c : R)
    (ha : m=s*y) (hb : x=t*y^2-2*c*y) :
    t*m^2-2*c*s*m=s^2*x := by
  rw [ha,hb]
  ring

theorem even_congruence (a i : ℕ) :
    (2*a+1) ∣ i+a*(2*i) := by
  exact ⟨i,by ring⟩

theorem odd_congruence (a i : ℕ) :
    (2*a+1) ∣ a+1+i+a*(2*i+1) := by
  exact ⟨i+1,by ring⟩

theorem minimal_representative (x y m n : ℕ)
    (hm : m∣x+n) (hm' : m∣y+n) (hy : y<m) : y ≤ x := by
  by_contra! h
  have he := Nat.dvd_sub hm' hm
  have he' : y+n-(x+n)=y-x := by omega
  rw [he'] at he
  have := Nat.le_of_dvd (show 0<y-x by omega) he
  omega

theorem even_generator {R : Type*} [CommRing R] (x y : R) (i : ℕ) :
    x^i*y^(2*i)=(x*y^2)^i := by rw [pow_mul,mul_pow]

theorem odd_generator {R : Type*} [CommRing R] (x y : R) (a i : ℕ) :
    x^(a+1+i)*y^(2*i+1)=x^(a+1)*y*(x*y^2)^i := by
  rw [pow_add,pow_add y,pow_mul,mul_pow]
  ring

theorem branch_pair_count (d q j l k b n : ℤ)
    (hd : d=q*(b+j)-n+2-l) (hn : n=q*b+k) :
    d=q*j+2-k-l := by linarith

theorem derivative_collision (x : ℚ) (h : x=0 ∨ x= -5) :
    1+x+x^2/5=1 ∧ 1+7*x/5+14*x^2/25+7*x^3/125=1 := by
  rcases h with h | h <;> rw [h] <;> norm_num

theorem collision_identity (x : ℚ) :
    5*(1+x+x^2/5)*(7/5+28*x/25+21*x^2/125)
    -7*(1+2*x/5)*(1+7*x/5+14*x^2/25+7*x^3/125)=7*x^4/625 := by
  ring

end Normalization

#print axioms ratio_logarithm
#print axioms determinant_unit
#print axioms intermediate_coprime
#print axioms intermediate_product
#print axioms shared_congruence
#print axioms unique_shared_root
#print axioms local_bound
#print axioms cyclic_difference
#print axioms cyclic_order
#print axioms short_second_degree
#print axioms contamination_excluded
#print axioms weighted_exponent_unique
#print axioms quadratic_formula_factor
#print axioms two_local_graphs
#print axioms quadratic_branch
#print axioms symmetric_product
#print axioms contact_point
#print axioms leading_coefficient_recurrence
#print axioms class_root_count
#print axioms class_loss
#print axioms simple_low_bound
#print axioms lost_degree_sum
#print axioms degree_saturation
#print axioms local_weight_difference
#print axioms scaled_zero_test
#print axioms quadratic_classes
#print axioms eliminate_poles
#print axioms quadratic_discriminant_cost
#print axioms linear_cost_interval
#print axioms weight_is_linear
#print axioms surviving_case
#print axioms derivative_of_relation
#print axioms paired_bracket
#print axioms pole_rate
#print axioms bracket_rate
#print axioms contracted_no_zero
#print axioms noncontracted_zero
#print axioms vanishing_order
#print axioms odd_order
#print axioms mixed_degree
#print axioms square_zero_odd
#print axioms two_sign_chart
#print axioms rational_chart
#print axioms two_sign_pullback
#print axioms contracted_signs
#print axioms pole_relation_limit
#print axioms parity_loss
#print axioms odd_single_class
#print axioms relative_poles
#print axioms reduce_even
#print axioms recover_parameter
#print axioms even_congruence
#print axioms odd_congruence
#print axioms minimal_representative
#print axioms even_generator
#print axioms odd_generator
#print axioms branch_pair_count
#print axioms derivative_collision
#print axioms collision_identity

end Relations
