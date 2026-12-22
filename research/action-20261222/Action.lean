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
namespace HorizontalAction

section Axes

theorem mixed_differential {K : Type*} [Field K] (p q r s P Q X S j : K)
    (h₁ : r*X+s*S=P) (h₂ : p*X+q*S=Q) (hj : r*q-s*p=j) :
    j*S=r*Q-p*P := by
  rw [← hj, ← h₁, ← h₂]
  ring

theorem nonzero_factor {K : Type*} [Field K] (X Z U : K)
    (h : X*Z=U) (hu : U ≠ 0) : X ≠ 0 ∧ Z ≠ 0 := by
  exact mul_ne_zero_iff.mp (h.symm ▸ hu : X*Z ≠ 0)

theorem ray_range (a b i j : ℤ) (h₁ : i ≤ a) (_h₂ : j ≤ b)
    (h₃ : i-j < a-b) (s t : ℤ) (hs : t < s) (ht : 0 ≤ t) :
    s*i-t*j ≤ s*a-t*b := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr hs.le) (sub_nonneg.mpr h₁),
    mul_nonneg ht (sub_nonneg.mpr h₃.le)]

theorem degree_columns (d m e : ℤ) (_he : 0 ≤ e)
    (hd : d ≤ m+e) (halt : d=m+e → m=0) (hm : e < d) :
    d < m+e ∧ 1 ≤ m := by omega

theorem coprime_steps (l : ℤ) (hl : 3 ≤ l) : 6 ≤ l*(l-1) := by nlinarith

theorem action_shifts {K : Type*} [Field K] (z v c d w ε : K)
    (h : c+d*w=z*(c*v+d*w*v^2)) (hv : z*v^2=ε) :
    c*(1-z*v)+d*(1-ε)*w=0 := by
  rw [← hv]
  linear_combination h

theorem affine_poles {K : Type*} [Field K] (x r y z a b : K)
    (h : r=a*x+b) (hz : z=a*y) :
    r*z-a*b*y=a^2*x*y := by
  rw [h,hz]
  ring

theorem two_axis_count (d m r e : ℤ)
    (hm : d-e ≤ m) (hr : d-e ≤ r) (hd : 1 < d)
    (he : 0 ≤ e) (he' : e ≤ d) :
    2*d-e ≤ m+r+e ∧ (2 ≤ e ∨ (0 < m ∧ 0 < r)) := by omega

theorem axis_cost (e h : ℤ) (hh : 1 ≤ h) (he : h < e) :
    h ≤ (e-1)*(e-h) := by nlinarith

theorem ray_cost (e : ℤ) (he : 2 ≤ e) : 1 ≤ (e-1)^2 := by nlinarith

end Axes

section Kummer

theorem shift_integral (e h i r d : ℤ) (hd : 0 < d)
    (_hr : 0 < r) (hi : h*d+r < i*d) (he : i < e) :
    0 < (i-h)*d-r ∧ (i-h)*d-r < (e-h)*d-r := by
  constructor
  · linarith
  · nlinarith

theorem two_polynomial_degrees (a p r H δ d u v : ℤ)
    (h₁ : p*d=r*a+H*u)
    (h₂ : (p-δ)*d=r*(a-1)+H*v)
    (hl : 0 < δ*d-r) (hh : δ*d-r < H) : False := by
  have h : H*(u-v)=δ*d-r := by linear_combination h₂ - h₁
  have hp : 0 < H := by omega
  by_cases hle : u-v ≤ 0
  · have := mul_nonpos_of_nonneg_of_nonpos hp.le hle
    omega
  · have := mul_le_mul_of_nonneg_left (show 1 ≤ u-v by omega) hp.le
    linarith

theorem rho_independence (a b d j i : ℤ)
    (he : b=a+d) (hd : 0 < d) (hij : i ≠ j)
    (h : (i-j)*a=(i-j)*b) : False := by
  have ha := mul_left_cancel₀ (sub_ne_zero.mpr hij) h
  omega

theorem separation {K : Type*} [Field K] (z c c' t X Xz Xt : K)
    (h : (1-z*c)*Xz=z*c'*X-c*t*Xt) :
    (1-z*c)*(-(c+z*c')*t*X+t*(1-z*c)*Xz)
      = -c*t*((1-z*c)*X+t*(1-z*c)*Xt) := by
  linear_combination t*(1-z*c)*h

theorem logarithmic_identity {K : Type*} [Field K] (z c a b : K)
    (ha : a*(1-z*c)=1) (hb : b=z*c*a) : a-b=1 := by
  rw [hb]
  linear_combination ha

theorem scaled_addition {K : Type*} [Field K] (a b d : K) (hd : d≠0)
    (h : b=a+d) : b/d-a/d=1 := by
  rw [← sub_div,h]
  field_simp
  ring

end Kummer

section Genus

theorem branch_delta (m : ℤ) (hm : 2 ≤ m) : 3*(m-1) ≤ m^2-1 := by
  nlinarith

theorem branch_exact (m : ℤ) (he : 3*(m-1)=m^2-1) (hm : 2 ≤ m) :
    m=2 := by
  have : (m-1)*(m-2)=0 := by linear_combination -he
  rcases mul_eq_zero.mp this with h | h <;> omega

theorem branch_sum {ι : Type*} (T : Finset ι) (e : ι → ℤ)
    (he : ∀ i ∈ T, 2 ≤ e i) :
    3*(∑ i ∈ T, (e i-1)) ≤ ∑ i ∈ T, ((e i)^2-1) := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i hi => branch_delta (e i) (he i hi))

theorem genus_bound (a b d g r : ℤ)
    (hr : r=2*g-2+a+b) (h : 3*r+d-a ≤ (d-1)^2) :
    6*g+2*a+3*b ≤ d^2-3*d+7 := by linarith

theorem quartic_bounds (a b g : ℤ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hg : 0 ≤ g) (h : 6*g+2*a+3*b ≤ 11) :
    g=0 ∨ (g=1 ∧ a=1 ∧ b=1) := by omega

theorem quartic_gaps (a b g : ℤ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hg : g=0) (h : a+b ≤ 3) (hr : 0 < 2*g-2+a+b) :
    (a=1 ∧ b=2) ∨ (a=2 ∧ b=1) := by omega

theorem five_count (a b : ℤ)
    (ha : 2 ≤ a) (hb : 2 ≤ b) (h : a+b ≤ 4) : a=2 ∧ b=2 := by omega

theorem five_parts (a b : ℤ)
    (ha : 1 ≤ a) (hb : a ≤ b) (h : a+b=5) :
    (a=1 ∧ b=4) ∨ (a=2 ∧ b=3) := by omega

theorem quartic_weights (p q r : ℤ)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r)
    (h : 2*p+3*q+4*r=12) (hn : p+q+r ≤ 3) :
    p=0 ∧ q=0 ∧ r=3 := by omega

end Genus

section Quartic

variable {K : Type*} [Field K]

theorem sign_wedge (Xv Xz Yv Yz Sx Sy Sv Sz : K)
    (hv : Sv=Sx*Xv+Sy*Yv) (hz : Sz=Sx*Xz+Sy*Yz) :
    Yv*Sz-Yz*Sv=-(Xv*Yz-Xz*Yv)*Sx := by
  rw [hv,hz]
  ring

theorem quartic_J (v a b a' b' A A' : K) :
    (a*(v^2-1)-(a*v+b)*(2*v))*A'-(a'*v+b')*4*A*v =
    -A'*(a*(v^2+1)+2*b*v)-4*A*v*(a'*v+b') := by ring

theorem no_pair_zero (a b c d v : K) (h : a*d-b*c ≠ 0)
    (h₁ : a*v+b=0) (h₂ : c*v+d=0) : False := by
  apply h
  linear_combination a*h₂ - c*h₁

theorem endpoint_constants (a b c d A B A' B' : K)
    (h : A'*a=B'*c) (hj : A'*a+A*b-B'*c-B*d=0)
    (ha : A≠0) (hb : B≠0) : b=0 ↔ d=0 := by
  have hz : A*b=B*d := by linear_combination hj - h
  constructor
  · intro hh
    apply (mul_eq_zero.mp _).resolve_left hb
    rw [← hz,hh,mul_zero]
  · intro hh
    apply (mul_eq_zero.mp _).resolve_left ha
    rw [hz,hh,mul_zero]

theorem linear_denominator (a c A B z J : K)
    (hb : B=z*A) (hj : J=A*a-B*c) (hn : J≠0) :
    A=J/(a-z*c) ∧ B=z*J/(a-z*c) := by
  have he : A*(a-z*c)=J := by rw [hj,hb]; ring
  have hd : a-z*c≠0 := (nonzero_factor A (a-z*c) J he hn).2
  refine ⟨(eq_div_iff hd).mpr he, (eq_div_iff hd).mpr ?_⟩
  rw [hb,mul_assoc,he]

end Quartic

section Leading

theorem linear_pole (l h m : ℤ) (hl : m < l) (hh : 1 ≤ h)
    (hc : h*(l-m) ≤ 1) : h=1 ∧ m=l-1 := by
  have h₁ : 1 ≤ l-m := by omega
  have := mul_le_mul_of_nonneg_left h₁ (show 0 ≤ h by omega)
  have he : h=1 := by nlinarith
  rw [he,one_mul] at hc
  omega

theorem origin_sign (α β i M : ℤ) (ha : 0 < α) (hb : 0 < β)
    (hi : 0 < i) (hm : 0 < M) :
    0 < β*i ∧ -α*i-M < 0 := by
  constructor
  · exact mul_pos hb hi
  · linarith [mul_pos ha hi]

theorem shifted_sign (k j i M : ℤ) (hk : j < k)
    (hi : 0 < i) (hm : 0 < M) : (j-k)*i-M < 0 := by
  have := mul_neg_of_neg_of_pos (sub_neg.mpr hk) hi
  linarith

theorem reflection_range (a b i j m : ℤ) (hi : i < j)
    (h₁ : b*i=m-a*j) (h₂ : b*j=m-a*i) :
    a=b ∧ m=a*(i+j) := by
  have h : (a-b)*(j-i)=0 := by linear_combination h₁ - h₂
  have he := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right
    (sub_ne_zero.mpr hi.ne'))
  rw [← he] at h₁
  exact ⟨he, by linarith⟩

theorem face_degree (d i j : ℤ) (hi : 0 ≤ i) (hj : 0 < j)
    (hd : d*(i+j)=2*j) : d ≤ 2 := by
  have h := mul_le_mul_of_nonneg_left hi (show 0 ≤ 2 by omega)
  exact le_of_mul_le_mul_right (by linarith : d*(i+j) ≤ 2*(i+j)) (by omega)

theorem pole_exponents (m i N : ℤ)
    (h : (m+1)*i=N+m*i) : i=N := by linarith

end Leading

section Residue

variable {K : Type*} [Field K]

theorem critical_quadratic (p q u v : K) (h : p+q=5) :
    v*(p*(v-u)+q*(v-1))-2*(v-1)*(v-u)=
      3*v^2+((2-p)*u+2-q)*v-2*u := by
  linear_combination v^2*h

theorem fifth_differential (a b C u v : K) :
    (a*v+b)*(3*v^2+C*v-2*u)=
    3*a*v^3+(a*C+3*b)*v^2+(b*C-2*a*u)*v-2*b*u := by ring

theorem fifth_residue (a b A B C u : K)
    (ha : A ≠ 0) (hb : b ≠ 0) (h : B*b*C-2*A*a*u=0) :
    2*(a/b)*u=(B/A)*C := by
  field_simp
  linear_combination -h

theorem two_three [CharZero K] (s u ρ κ : K)
    (hs : s*u=κ) (he : 2*s*u=ρ*((2-2)*u+2-3))
    (hne : ρ ≠ -2*κ) : False := by
  apply hne
  linear_combination he - 2*hs

theorem one_four [CharZero K] (s u ρ κ : K)
    (hk : κ ≠ 0) (hs : s*u=κ)
    (he : 2*s*u=ρ*((2-1)*u+2-4)) :
    u-2 ≠ 0 ∧ ρ=(2*κ)/(u-2) := by
  have hh : ρ*(u-2)=2*κ := by linear_combination -he + 2*hs
  have hu : u-2 ≠ 0 := (nonzero_factor ρ (u-2) (2*κ) hh
    (mul_ne_zero (by norm_num) hk)).2
  exact ⟨hu, (eq_div_iff hu).mpr hh⟩

end Residue

section Binary

theorem odd_index (s : ℤ) (hs : Odd s) : Even (2*s+2) ∧ Odd (s+2) := by
  obtain ⟨a,ha⟩ := hs
  exact ⟨⟨s+1,by ring⟩,⟨a+1,by omega⟩⟩

theorem digit_lower (a b c d N wa wb wc wd wN : ℤ)
    (hn : a+2*b+3*c+4*d=N)
    (hc : wc ≤ c) (hd : 0 ≤ d)
    (hw : wN ≤ wa+wb+2*wc+wd) :
    -N+wN ≤ -2*(a+b+c+d)+a+wa+wb+wc+wd := by omega

theorem digit_equality (a b c d N wa wb wc wd wN : ℤ)
    (hn : a+2*b+3*c+4*d=N)
    (hc : wc ≤ c) (hd : 0 ≤ d)
    (hw : wN ≤ wa+wb+2*wc+wd)
    (he : -N+wN = -2*(a+b+c+d)+a+wa+wb+wc+wd) :
    d=0 ∧ c=wc ∧ wN=wa+wb+2*wc+wd := by omega

theorem one_digit (a b d j : ℤ) (he : a+2*b+3+4*d=2*j) :
    Odd a := by exact ⟨j-b-2*d-2,by omega⟩

theorem odd_sum (s k r : ℤ) (hs : Odd s) (hk : Odd k) :
    Odd (s-2*r) ∧ Even (k+s) := by
  obtain ⟨a,ha⟩ := hs
  obtain ⟨b,hb⟩ := hk
  exact ⟨⟨a-r,by omega⟩,⟨a+b+1,by omega⟩⟩

theorem scaled_quotient {K : Type*} [Field K] (A B C x y : K) :
    (4*x^3+3*A*x^2+2*B*x+C)-(4*y^3+3*A*y^2+2*B*y+C)=
     (x-y)*(4*(x^2+x*y+y^2)+3*A*(x+y)+2*B) := by ring

theorem pair_contradiction (s k r w : ℚ) (hs : 0 < s) (hk : 0 < k)
    (hr : 1 ≤ r) (hw : 0 ≤ w) (he : k*r+s*w=k) :
    r=1 ∧ w=0 := by
  have h₁ := mul_nonneg hs.le hw
  have h₂ := mul_nonneg hk.le (sub_nonneg.mpr hr)
  have h₃ : r=1 := by apply mul_left_cancel₀ hk.ne'; nlinarith
  exact ⟨h₃, (mul_eq_zero.mp (by nlinarith : s*w=0)).resolve_left hs.ne'⟩

theorem remote_distances (r d u : ℚ) (h : 1 < u) (he : r+d=1) :
    d < u-r := by linarith

theorem cubic_conflict (d : ℚ) (h : 1 ≤ d) (he : 3*d ≤ 2) : False := by
  linarith

end Binary

section OddRoots

variable {K : Type*} [Field K]

theorem cube_taylor (s k r : K) (h : k*r = -s) :
    s*(s-1)+2*s*k*r+k*r*(r-1)+k*(k-1)*r^2=0 := by
  linear_combination (s+k*r-1)*h

theorem quadratic_sums (a b c d : K) :
    a^2+b^2+c^2+d^2 =
      (a+b+c+d)^2-2*(a*b+a*c+a*d+b*c+b*d+c*d) := by ring

theorem pair_squares (a b c d : K) :
    a^2*b^2+a^2*c^2+a^2*d^2+b^2*c^2+b^2*d^2+c^2*d^2 =
      (a*b+a*c+a*d+b*c+b*d+c*d)^2
      -2*(a+b+c+d)*(a*b*c+a*b*d+a*c*d+b*c*d)+2*(a*b*c*d) := by ring

theorem pair_valuation (a b c e : ℚ)
    (ha : 1 < a) (hb : 1 ≤ b) (hc : 0 ≤ c) (he : e=0) :
    2 ≤ min (2*a) (1+b) ∧ 1+e < min (2*b) (1+a+c) := by
  rw [le_min_iff,lt_min_iff]
  constructor <;> constructor <;> linarith

theorem no_return (a b : ℕ → ℚ)
    (ha : 1 < a 0) (hb : 1 < b 0)
    (hs : ∀ i : ℕ, 1 < a i → 1 ≤ b i → 1 < a (i+1) ∧ b (i+1)=1)
    (n : ℕ) (h : b (n+1)=b 0) : False := by
  have h₁ : ∀ i : ℕ, 1 < a (i+1) ∧ b (i+1)=1 := by
    intro i
    induction i with
    | zero => exact hs 0 ha hb.le
    | succ i ih => exact hs (i+1) ih.1 ih.2.ge
  exact hb.ne ((h₁ n).2.symm.trans h)

end OddRoots

section MoreChecks

variable {K : Type*} [Field K]

theorem constancy_of_differences [CharZero K] (p q l c x y : K)
    (h : q=p+c) (he : x*(c+q)-l=y*(c+p)-l) :
    p*(x-y)=c*(y-2*x) := by
  rw [h] at he
  linear_combination he

theorem cubic_separation (p q u : K)
    (hp : p= -u^2) (hq : q=u^3) :
    p^3+q^2=0 ∧ 3*u^2+3*p=0 ∧ u^3+3*p*u+2*q=0 := by
  rw [hp,hq]
  constructor
  · ring
  constructor <;> ring

theorem double_line (l a b c d : K)
    (hb : 2*b= -3*l*a) (hd : 8*l*d=3*a^2-12*l^2*c) :
    4*(3*l^4*c-3*l^2*a^2+b^2+2*l^3*d)=0 := by
  linear_combination (2*b-3*l*a)*hb + l^2*hd

theorem cube_map (k x y R S : K) (hk : k≠0) (hx : x≠0) (hy : y≠0)
    (hr : R= -1/(k*x^2*y)) (hs : S=k*x^3*y^2) :
    R*S= -(x*y) ∧ k*R^3*S^2= -y ∧ -1/(k*R^2*S)= -x := by
  rw [hr,hs]
  constructor
  · field_simp
  constructor <;> field_simp

theorem moment_squared (x y z w : K) :
    (x+y+z+w)^3-3*(x+y+z+w)*(x*y+x*z+x*w+y*z+y*w+z*w)
       +3*(x*y*z+x*y*w+x*z*w+y*z*w)=x^3+y^3+z^3+w^3 := by ring

end MoreChecks

#print axioms mixed_differential
#print axioms nonzero_factor
#print axioms ray_range
#print axioms degree_columns
#print axioms coprime_steps
#print axioms action_shifts
#print axioms affine_poles
#print axioms two_axis_count
#print axioms axis_cost
#print axioms ray_cost
#print axioms shift_integral
#print axioms two_polynomial_degrees
#print axioms rho_independence
#print axioms separation
#print axioms logarithmic_identity
#print axioms scaled_addition
#print axioms branch_delta
#print axioms branch_exact
#print axioms branch_sum
#print axioms genus_bound
#print axioms quartic_bounds
#print axioms quartic_gaps
#print axioms five_count
#print axioms five_parts
#print axioms quartic_weights
#print axioms sign_wedge
#print axioms quartic_J
#print axioms no_pair_zero
#print axioms endpoint_constants
#print axioms linear_denominator
#print axioms linear_pole
#print axioms origin_sign
#print axioms shifted_sign
#print axioms reflection_range
#print axioms face_degree
#print axioms pole_exponents
#print axioms critical_quadratic
#print axioms fifth_differential
#print axioms fifth_residue
#print axioms two_three
#print axioms one_four
#print axioms odd_index
#print axioms digit_lower
#print axioms digit_equality
#print axioms one_digit
#print axioms odd_sum
#print axioms scaled_quotient
#print axioms pair_contradiction
#print axioms remote_distances
#print axioms cubic_conflict
#print axioms cube_taylor
#print axioms quadratic_sums
#print axioms pair_squares
#print axioms pair_valuation
#print axioms no_return
#print axioms constancy_of_differences
#print axioms cubic_separation
#print axioms double_line
#print axioms cube_map
#print axioms moment_squared

end HorizontalAction
