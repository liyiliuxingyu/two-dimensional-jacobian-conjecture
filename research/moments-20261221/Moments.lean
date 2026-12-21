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
namespace Moments

section Heights

theorem strict_height (n k ρ e : ℚ) (hk : 0 < k) (hn : k < n) (hp : 0 < ρ)
    (h : n*ρ ≤ (e-ρ)*k) : 2*ρ < e := by
  by_contra! hh
  linarith only [h, mul_lt_mul_of_pos_right hn hp, mul_le_mul_of_nonneg_right hh hk.le]

theorem pole_numerator_orbit (b D e n k : ℚ) (hb : 0 < b)
    (hk : 0 < k) (hd : 0 < D) (h : D*k ≤ n)
    (ord : b*n ≤ (e*D-b)*k) : b < e := by
  by_contra! hh
  linarith only [ord, mul_le_mul_of_nonneg_left h hb.le, mul_pos hb hk,
    mul_le_mul_of_nonneg_right hh (mul_pos hd hk).le]

theorem pole_numerator_center (b D e n k : ℚ)
    (hk : 0 < k) (hd : 1 ≤ D) (h : k < n)
    (ord : b*n*(D-1) ≤ (e*D-b)*k) (ho : 0 < e*D-b) : b < e := by
  by_contra! hh
  linarith only [ord, mul_lt_mul_of_pos_left h ho,
    mul_le_mul_of_nonneg_right hh (mul_pos (show 0 < D by linarith)
      (show 0 < n by linarith)).le]

theorem fixed_D_two (e b h : ℤ) (he : 2*e=b*(2*h+1)) :
    2 ∣ b := by
  exact ⟨e-b*h, by linarith⟩

theorem two_orbit_order (b e k h : ℚ) (hk : k ≠ 0)
    (ha : (e-b)*k = h*b*(2*k)) : e=(2*h+1)*b := by
  apply mul_right_cancel₀ hk
  linarith

theorem bound_examples (a E ρ : ℚ) (he : E=2*a+1) (hr : ρ=a) :
    E-2*ρ=1 := by linarith

theorem approach_bound (a ε : ℚ) (ha : 0 < a) (h : 1 < 2*a*ε) :
    1/2-ε < a/(2*a+1) := by
  rw [lt_div_iff₀ (by linarith : 0 < 2*a+1)]
  have : 0 < ε := by
    by_contra! h'
    nlinarith
  linarith

theorem f_critical_congruence (b : ℚ) :
    (b/2-b^3/6)-1/3 = -(b-1)^2*(b+2)/6 := by ring

theorem first_variation (b u : ℚ) :
    ((b+u)/2-(b+u)^3/6)-(b/2-b^3/6) =
       (1-b^2)*u/2 - b*u^2/2-u^3/6 := by ring

theorem kill_variation (u w p d : ℚ) (hd : 0 < d) (hp : p ≠ 0)
    (eq1 : d*w=0) (eq2 : -2*u*p=0) : w=0 ∧ u=0 := by
  constructor
  · exact (mul_eq_zero.mp eq1).resolve_left hd.ne'
  · have hu := (mul_eq_zero.mp eq2).resolve_right hp
    linarith

theorem term_budget (r d k l : ℚ) :
    (d-1)*(r+k+l)/2 - d*l =
    (d-1)*(r+k)/2 - (d+1)*l/2 := by ring

theorem highest_is_strict (d a k j l : ℚ) (h : a < d) (hl : 1 < l) :
    -a*(k+1+j) < d*(l-1)-a*(k+l+j) := by
  linarith only [mul_pos (sub_pos.mpr h) (sub_pos.mpr hl)]

end Heights

section Clusters

theorem centers (x a b : ℚ) (h : 0 < a+b) :
    a*(b*x/(a+b))+b*(-a*x/(a+b))=0 ∧
    b*x/(a+b)-(-a*x/(a+b))=x := by
  constructor <;> field_simp <;> ring

theorem center_square (x a b : ℚ) (h : 0 < a+b) :
    a*(b*x/(a+b))^2+b*(-a*x/(a+b))^2=a*b*x^2/(a+b) := by
  field_simp
  ring

theorem first_force (x a b v : ℚ) (ha : 0 < a) (hb : 0 < b)
    (hv : v= -(a^2/(a+b))*x^2) :
    -(b/a)*(v/x) - (a*b/(a+b))*x=0 := by
  rw [hv]
  have hs : 0 < a+b := by linarith
  field_simp
  ring

theorem second_force (x a b v : ℚ) (ha : 0 < a) (hb : 0 < b) (hx : x ≠ 0)
    (hv : v= -(a^2/(a+b))*x^2) :
    b/a*(1+b/a)*v/x^2-a*b/(a+b) = -(a*b/(a+b))*(2+b/a) := by
  rw [hv]
  have hs : 0 < a+b := by linarith
  field_simp
  ring

theorem force_nonzero (a b : ℚ) (ha : 0 < a) (hb : 0 < b) :
    -(a*b/(a+b))*(2+b/a) ≠ 0 := by
  apply mul_ne_zero
  · exact neg_ne_zero.mpr (by positivity)
  · positivity

theorem excess_terms (a b : ℚ) (ha : 0 < a) (hb : 0 < b) :
    a < b+2*a ∧ 0 < b+a := by constructor <;> linarith

theorem sum_rows {ι : Type*} (I : Finset ι) (c n : ι → ℚ) (N : ℚ)
    (sumN : ∑ i ∈ I, n i=N) (same : ∀ i ∈ I, c i*n i=N) :
    ∑ i ∈ I, ((n i-1)*(c i-1) - c i*(n i*(n i+1)-2)) =
      (∑ i ∈ I, c i) + I.card - (1+N)*N := by
  calc
    _ = ∑ i ∈ I, (c i + 1 - (1+N)*n i) := by
      apply Finset.sum_congr rfl
      intro i hi
      linear_combination -n i*(same i hi)
    _ = _ := by
      rw [Finset.sum_sub_distrib, Finset.sum_add_distrib,
          ← Finset.mul_sum, sumN, Finset.sum_const, nsmul_eq_mul]
      ring

theorem hessian_weight (l c n sum rows : ℚ)
    (h : rows = sum + l - (1+n)*n) :
    (l-1)*(c-1)+rows+(n*(n+1)-2)=sum - 1 + (l-1)*c := by linarith

theorem octic_index_total : (5:ℕ)+2*7=19 := by decide

theorem octic_zeros : (77:ℤ) - 27 - 2*17=16 := by decide

theorem affine_four (D : ℚ) : (4*D+1)*D*(D-1)/6-3*D*(D-1)/2 =
    4*D*(D-1)*(D-2)/6 := by ring

theorem rho_limit (a : ℚ) (ha : 0 < a) :
    1/2 - a/(2*a+1) = 1/(2*(2*a+1)) := by
  have h : 0 < 2*a+1 := by positivity
  field_simp
  ring

end Clusters

section Octic

variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem remainder_square (R W T S : K) (h : W*T = R^2-1-S) :
    R^4-W^2*T^2=(1+S)*(2*R^2-1-S) := by
  linear_combination -(W*T + (R^2-1-S))*h

theorem cubic_criterion (R T A W u : K) (h : T^2=A*R+u)
    (g : R^2 = W*T+1+A/6) :
    A^3+6*A^2-6*u^2=T*(6*T*(A*R+u)-12*u*T-6*A^2*W) := by
  rw [show u = T^2-A*R by linear_combination -h]
  linear_combination -6*A^2*g

omit [CharZero K] in
theorem cubic_factor (A a σ π u : K) (h : σ= -6-a) (k : π= -a*σ)
    (e : a*π=6*u^2) :
    (A^2-σ*A+π)*(A-a)=A^3+6*A^2-6*u^2 := by
  linear_combination -A^2*h+A*k-e

theorem remaining_root (a σ π u : K) (h : σ= -6-a) (k : π= -a*σ)
    (e : a*π=6*u^2) : u^2=a^2*(1+a/6) := by
  linear_combination -(1/6)*e+(a/6)*k-(a^2/6)*h

omit [CharZero K] in
theorem first_quotient (A σ π : K) :
    (A^2-σ*A+π)^2-π^2=A*(A-σ)*(A^2-σ*A+2*π) := by ring

theorem third_normalization (σ b : K) (hb : b ≠ 0) :
    (2*(3*σ/4)-σ)/b=2*b*(σ/(4*b^2)) := by
  field_simp
  ring

omit [CharZero K] in
theorem third_equality (a b u π : K) (h1 : b^8*u=π^2) (h2 : a*π=6*u^2)
    (hu : u ≠ 0) : b^8*a^2=36*u^3 := by
  apply mul_right_cancel₀ hu
  linear_combination a^2*h1+(a*π+6*u^2)*h2

omit [CharZero K] in
theorem octic_relation (a b u τ : K) (h1 : b^8*a^2=36*u^3)
    (h2 : u= -16*b*τ) (hu : u ≠ 0) : 36*(16*τ)^8=u^5*a^2 := by
  have eq : u^8=(16*τ)^8*b^8 := by rw [h2]; ring
  apply mul_right_cancel₀ (pow_ne_zero 3 hu)
  linear_combination -(16*τ)^8*h1 - a^2*eq

omit [CharZero K] in
theorem octic_variable (z : K) :
    (6*z*(z^2-1))^5*(6*(z^2-1))^2=36*(6:K)^5*z^5*(z^2-1)^7 := by ring

omit [CharZero K] in
theorem octic_first_chart (X p : K) :
    X*(X+2*p)^2+p^3=(X+p)*(X^2+3*p*X+p^2) := by ring

omit [CharZero K] in
theorem octic_derivative (z : K) :
    5*z^4*(z^2-1)^7 + z^5*7*(z^2-1)^6*(2*z) =
       z^4*(z^2-1)^6*(19*z^2-5) := by ring

theorem two_genus_counts : (-16:ℤ)+4*7= -2*19+18+4+6+6+16 := by decide

end Octic

section Axes

variable {K : Type*} [Field K]

-- c=A/(A+B), d=B/(A+B); f,g are the two leading scalars.
theorem flat_change (f g c d r : K) (h : f*g*r=1) (hc : c+d=1) :
    f*d*r*g - f*(-g*c*r)=1 := by
  linear_combination f*g*r*hc + h

theorem orientation (A B R δ u v w : K) (hd : δ=A-B)
    (h0 : R ≠ 0) :
    B*(v+B/R*u)+δ*B/R*u = R*v*(B/R)+(A*B/R)*u ∧
    -A*(w-A/R*u)-δ*A/R*u = -R*w*(A/R)+(A*B/R)*u := by
  rw [hd]
  constructor <;> field_simp <;> ring

theorem wedge (a b c d r p : K) :
    (r*a+p*b)*d-b*(r*c+p*d)=r*(a*d-b*c) := by ring

theorem extract_motion (a b c d t : K) (hd : a*d-b*c ≠ 0)
    (h1 : a*t=a) (h2 : c*t=c) : t=1 := by
  apply mul_right_cancel₀ hd
  linear_combination d*h1-b*h2

theorem velocity_kernel (a b c d v w : K) (h : a*d-b*c ≠ 0)
    (e : a*v+b*w=0) (f : c*v+d*w=0) : v=0 ∧ w=0 := by
  constructor
  · apply mul_left_cancel₀ h
    linear_combination d*e-b*f
  · apply mul_left_cancel₀ h
    linear_combination -c*e+a*f

theorem generated_left (a b c d v w : K) :
    d*(a*v+b*w)-b*(c*v+d*w)=(a*d-b*c)*v := by ring

theorem generated_right (a b c d v w : K) :
    -c*(a*v+b*w)+a*(c*v+d*w)=(a*d-b*c)*w := by ring

theorem ray_weight (A B g r t : ℚ) :
    g*A*(r+B*t)+g*B*(r-A*t) = g*(A+B)*r := by ring

theorem equal_degrees (p q i j k l : ℚ) (hp : p ≠ q)
    (h : p*i+q*j=p*k+q*l) (hs : i+j=k+l) : i=k ∧ j=l := by
  have hi : i=k := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr hp)
    linear_combination h-q*hs
  exact ⟨hi, by linarith⟩

theorem negative_weight (p q i j k l : ℚ) (hp : 0 < p) (hq : q < 0)
    (h : p*i+q*j=p*k+q*l) (hs : i < k) : j < l := by
  by_contra! hn
  linarith only [mul_lt_mul_of_pos_left hs hp, mul_le_mul_of_nonpos_left hn hq.le,h]

theorem smallest_order (D i j k l g : ℚ) (hd : 0 < D) (hg : 0 ≤ g)
    (h : i < k) (h' : j ≤ l) : D*i+g*j < D*k+g*l := by
  exact add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_left h hd)
    (mul_le_mul_of_nonneg_left h' hg)

theorem low_rank_bound (N D g : ℤ) (h : g ≤ 2*D) :
    N-2*D-2 < N-1-g := by linarith

theorem pure_power_test (D g : ℕ) (h : 0 < D) :
    D-1 + D*g < D ↔ g=0 := by
  constructor
  · intro ht
    by_contra hn
    have hg : 1 ≤ g := Nat.one_le_iff_ne_zero.mpr hn
    have hd := Nat.mul_le_mul_left D hg
    omega
  · intro hz
    rw [hz, mul_zero]
    omega

end Axes

#print axioms strict_height
#print axioms pole_numerator_orbit
#print axioms pole_numerator_center
#print axioms fixed_D_two
#print axioms two_orbit_order
#print axioms bound_examples
#print axioms approach_bound
#print axioms f_critical_congruence
#print axioms first_variation
#print axioms kill_variation
#print axioms term_budget
#print axioms highest_is_strict
#print axioms centers
#print axioms center_square
#print axioms first_force
#print axioms second_force
#print axioms force_nonzero
#print axioms excess_terms
#print axioms sum_rows
#print axioms hessian_weight
#print axioms octic_index_total
#print axioms octic_zeros
#print axioms affine_four
#print axioms rho_limit
#print axioms remainder_square
#print axioms cubic_criterion
#print axioms cubic_factor
#print axioms remaining_root
#print axioms first_quotient
#print axioms third_normalization
#print axioms third_equality
#print axioms octic_relation
#print axioms octic_variable
#print axioms octic_first_chart
#print axioms octic_derivative
#print axioms two_genus_counts
#print axioms flat_change
#print axioms orientation
#print axioms wedge
#print axioms extract_motion
#print axioms velocity_kernel
#print axioms generated_left
#print axioms generated_right
#print axioms ray_weight
#print axioms equal_degrees
#print axioms negative_weight
#print axioms smallest_order
#print axioms low_rank_bound
#print axioms pure_power_test

end Moments
