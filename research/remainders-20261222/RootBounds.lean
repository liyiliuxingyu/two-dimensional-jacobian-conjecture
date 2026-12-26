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
namespace RootBounds

section Triple
variable {K : Type*} [Field K]

theorem triple_forced (k d e v : K) (hk : k ≠ 0) (h : d*k = 0) (m : d*e+v = 0) :
    d = 0 ∧ v = 0 := by
  have x := (mul_eq_zero.mp h).resolve_right hk
  exact ⟨x, by simpa [x] using m⟩

theorem triple_form (w a k l : K) (hk : k ≠ 0) (hl : l ≠ 0) :
    ((l*w*(k*(w^2+a)))^2 + k*(w^2+a)) / (l*k)^2 =
    w^2*(w^2+a)^2 + (1/(l^2*k))*(w^2+a) := by
  field_simp

theorem two_coeffs (a d : K) :
    16*a*(5*a^3-a*d) - (20*a^2+d)*(4*a^2-d) = d^2 := by ring

theorem triple_impossible (a d : K) (hd : d ≠ 0)
    (f : 5*a^3-a*d = 0) (g : 4*a^2-d = 0) : False := by
  have h := two_coeffs a d
  rw [f, g, mul_zero, mul_zero, sub_zero] at h
  exact pow_ne_zero 2 hd h.symm

theorem triple_obstruction [CharZero K] (a d : K) (hd : d ≠ 0)
    (f : 7*d^4*(5*a^3-a*d) = 0) (g : -7*d^5*(4*a^2-d) = 0) : False := by
  apply triple_impossible a d hd
  · exact (mul_eq_zero.mp f).resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero 4 hd))
  · exact (mul_eq_zero.mp g).resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero 5 hd))

theorem six_only (d j : ℤ) (hd : 1 ≤ d) (h7 : d ≤ 7)
    (bound : 2*d - 5*j ≤ 2) (size : 2+2*j ≤ d) : d = 6 := by
  omega

theorem terminal_binomial [CharZero K] (a d : K) :
    (35/128*d^4*a^3 - 7/256*d^5*(2*a) = 7*d^4*(5*a^3-a*d)/128) ∧
    (-7/256*d^5*a^2+7/1024*d^6 = -7*d^5*(4*a^2-d)/1024) := by
  constructor <;> ring

end Triple


section Square
variable {K : Type*} [Field K] [CharZero K]

theorem degree_identity (W R G u A I : K) (_hA : A ≠ 0)
    (h : W*G = u + 3*R^2/8 - (2*A*I)^3/(16*A^2)) (hG : G = 0) :
    R^2 = 4*A*I^3/3 - 8*u/3 := by
  rw [hG, mul_zero] at h
  field_simp at h
  linear_combination -h / 48

theorem square_coeffs (a b : K) (h1 : 2*a = -4/5) (h2 : a^2+2*b = -18/25)
    (h3 : 2*a*b=108/125) : False := by
  have ha : a = -2/5 := by linear_combination h1 / 2
  rw [ha] at h2 h3
  have hb : b = -11/25 := by linear_combination h2 / 2
  rw [hb] at h3
  norm_num at h3

theorem obstructed_quotient (h l : K) (hl : l ≠ 0) (hc : h/l = 9*h/l) :
    h = 0 := by
  field_simp at hc
  linear_combination -hc / 8

theorem square_identity (w r g h m f : K)
    (e : w*g = r^2*3/8+h) (a : f = 3*r*m/4) :
    w*(w*f-g*m) = 3*w^2*r*m/4-(3*r^2/8+h)*m := by
  rw [a]
  linear_combination -m * e

end Square

section Deform
variable {K : Type*} [Field K]

theorem weighted_difference (D H D₁ H₁ u v : K) :
    2*D*(28*D*u+D₁*v)-7*H^6*(8*H*u+H₁*v)
      = 56*u*(D^2-H^7)+v*(2*D*D₁-7*H^6*H₁) := by
  ring

theorem four_exception [CharZero K] (b r : K) (hr : 36-r ≠ 0)
    (h : 8-8*b/(36-r) = 0) :
    b = 36-r ∧ 21-56*b/(36-r) = -35 := by
  field_simp at h
  have t : b = 36-r := by linear_combination -h / 8
  exact ⟨t, by rw [t]; field_simp; ring⟩

theorem four_degree (i j r : ℤ) (a : 7*j-6*i=56-r) (b : i+j ≤ 96)
    (c : r ≤ 5) : i ≤ 47 := by omega

theorem three_character (d r : ℤ) (u : 1 ≤ r) (v : r ≤ 5)
    (l : 0 ≤ d) (m : d ≤ 1) (e : 7 ∣ d+r-1) : d=0 ∧ r=1 := by
  omega

theorem ordinary_vector (D H D₁ H₁ u v : K) :
    3*D*(2*H*u+H₁*v)-2*H*(3*D*u+D₁*v) =
    (3*D*H₁-2*H*D₁)*v := by ring

theorem lost_constant [CharZero K] (m n M₀ M₁ M₂ y : K)
    (h : (9*y-5*m)*M₁ - n*M₀ = 0)
    (g : M₀*((10*y-8*m/3)*M₂ - 4/3*n*M₁) = 9*y*M₁^2) :
    (8*M₀*M₂-20*M₁^2)*m = (30*M₀*M₂-63*M₁^2)*y := by
  linear_combination -3*g + 4*M₁*h

end Deform


section Differential
variable {K : Type*} [Field K]

theorem primitive_expansion (PX PY QX QY QXY u v P k : K)
    (det : PX*QY - PY*QX = k) :
    (PX*u*QY + P*v*QX*QY + P*u*QXY)
        - (PY*u*QX + P*v*QY*QX + P*u*QXY) = k*u := by
  linear_combination u*det

theorem graded_jacobian (D H d h s : K) :
    (7*s^6*D)*(s^2*h) - (s^7*d)*(2*s*H) =
    -(2*H*d-7*h*D)*s^8 := by ring

theorem pole_count_bounds (j d a : ℤ) (l : 5 ≤ j) (r : 2*j+d ≤ 16)
    (t : 11*j+7*a ≥ 84) (size : d ≥ 2+a) : False := by omega

theorem fourth_count_bounds (d a : ℤ) (l : 1 ≤ d) (r : d ≤ 6)
    (t : 13*a ≥ 7*d-8) (size : d ≥ 4+a) : False := by omega

theorem reverse_cut (k i : ℤ) (lo : -1-2*k ≤ i)
    (hi : i ≤ k-8) (hk : k ≤ 2) : False := by omega

theorem forced_low_degree (i j n : ℤ) (a : i+j ≤ 8*n) (b : 2*j-i ≤ n) :
    j ≤ 3*n ∧ (j = 3*n → i = 5*n) := by omega

end Differential


section Moving
variable {K : Type*} [Field K] [CharZero K]

theorem split_residual (W r g x y a b p q : K) :
    ((3*W^2+3*r/2)*x+3*W*a/2+p)*(2*W*y+b)
    - ((3*W^2+3*r/2)*y+3*W*b/2+q)*(2*W*x+a)
    = (3/4)*(x*(2*r*b-8/3*(y*g+W*q))-y*(2*r*a-8/3*(x*g+W*p))) +
      (p*b-q*a) := by ring

omit [CharZero K] in
theorem quadratic_quotient (A B C u : K) :
    ((A*u+B)*(A*u^2+B*u+2*C))*u =
    (A*u^2+B*u+C)^2-C^2 := by ring

omit [CharZero K] in
theorem subleading_ratio (A B C x : K) :
    A*(A*x^2+B*x+2*C)+(A*x+B)*(2*A*x+B) =
    3*A^2*x^2+4*A*B*x+2*A*C+B^2 := by ring

omit [CharZero K] in
theorem eighth_coefficient (v : K) :
    4*v*(4+3*v)-(4+4*v)^2 = -4*(v+2)^2 := by ring

theorem eighth_resonance (v : K) (e : 4*v*(4+3*v)-(4+4*v)^2=0) :
    v = -2 := by
  rw [eighth_coefficient] at e
  have h := (mul_eq_zero.mp e).resolve_left (by norm_num)
  have k : v+2=0 := by
    by_contra h'
    exact pow_ne_zero 2 h' h
  linear_combination k

theorem bottom_contradiction (a b c d u : K) (hd : d ≠ 0) (hu : u ≠ 0)
    (q : -33*a^2+u = 0)
    (r : -52*a*b = 0)
    (s : -38*a*c -20*b^2 = 0)
    (t : -24*a*d -28*b*c = 0) : False := by
  have ha : a ≠ 0 := by
    intro h
    apply hu
    simpa [h] using q
  have hb := (mul_eq_zero.mp r).resolve_left (mul_ne_zero (by norm_num) ha)
  have hc : c = 0 := by
    have x : -38*a*c = 0 := by simpa [hb] using s
    exact (mul_eq_zero.mp x).resolve_left (mul_ne_zero (by norm_num) ha)
  have y : -24*a*d = 0 := by simpa [hc] using t
  exact hd ((mul_eq_zero.mp y).resolve_left (mul_ne_zero (by norm_num) ha))

theorem upper_corner (i j n : ℤ) (a : i+j ≤ 8*n) (b : 2*i-j ≤ n) :
    i ≤ 3*n ∧ (i=3*n → j=5*n) := by omega

end Moving

section OddDerivative
variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem odd_product (a b c w : K) :
    (a*w+b)*(a*w^2+b*w+2*c)*w =
       (a*w^2+b*w+c)^2 - c^2 := by ring

theorem constant_jacobian (a b c : K) (h : c ≠ 0)
    (r : 6*c^2 = a^3) (e : b*(a^3-32*c^2) = 0) : b = 0 := by
  apply (mul_eq_zero.mp e).resolve_right
  intro t
  have z : c^2 = 0 := by linear_combination -(r+t)/26
  exact pow_ne_zero 2 h z

theorem vertical_three (i j n : ℤ) (a : i+2*j ≤ 7*n) (b : 4*i-j ≤ n) :
    i ≤ n ∧ (i=n → j=3*n) := by omega

theorem fold_root (H F E T U v : K) (_h : H ≠ 0)
    (r : F= -H*(T+U)) (e : E-v = H*T*U) :
    E-F^2/(4*H)=v-H*(T-U)^2/4 := by
  rw [r, show E = H*T*U+v by linear_combination e]
  field_simp
  ring

theorem five_coefficients (s t r L k m n : K)
    (hs : s ≠ 0) (ht : t ≠ 0) (hn : n ≠ 0)
    (a : r+3*L+3*m^2=0) (b : 3*k+6*m*n=0) (c : s*(r+L)+3*n^2=0)
    (d : s*k=0) (e : t*(r-L+m^2)=0) : False := by
  have hk := (mul_eq_zero.mp d).resolve_left hs
  have hm : m=0 := by
    have x : m*n=0 := by linear_combination (b-3*hk)/6
    exact (mul_eq_zero.mp x).resolve_right hn
  have y := (mul_eq_zero.mp e).resolve_left ht
  have z : r+L = 0 := by
    rw [hm] at a y
    linear_combination (a+y)/2
  rw [z] at c
  have u : n^2=0 := by linear_combination c/3
  exact pow_ne_zero 2 hn u

end OddDerivative


section Weights
variable {K : Type*} [Field K]

theorem homogeneous_minor (m d g f G F u : K) :
    F*(m*g-u*G)-G*(d*f-u*F) = m*F*g-d*G*f := by ring

theorem weighted_support (a b n : ℤ)
    (nonneg : 0 ≤ b) (h : 4*a-b = n) : n ≤ 4*a := by omega

theorem layer_count (n m k g : ℤ) (b : 10 ≤ n) (c : n+2 ≤ m)
    (d : m ≤ 17) (e : m < 2*n) (h : g = 2*n-m)
    (f : k ≤ n) : n ≤ 15 ∧ 3 ≤ g ∧ k ≤ 15 := by omega

theorem no_small_child (j s : ℤ) (r : 3 ≤ j) (u : j ≤ 9)
    (l : 1 ≤ s) (v : s ≤ 3) : ¬ (5*j-1 ∣ s*(2*j-4)) := by
  intro h
  have h1 : 0 < s*(2*j-4) := mul_pos (show 0 < s by omega) (by omega)
  have h2 := Int.le_of_dvd h1 h
  have h3 := mul_le_mul_of_nonneg_right v (show 0 ≤ 2*j-4 by omega)
  omega

theorem critical_point (p q a b : K) (ha : a=0) (hb : b=0)
    (h : p*a - q*b ≠ 0) : False := by simp [ha, hb] at h

theorem quadratic_slope (a d b g r y x t z : K)
    (h : d = 4*a+3*r*a^2) (k : b = 2*g*t)
    (l : g^2 = d*y) (f : z = x+y*t^2) :
    4*a*(4+3*r*a)*(z-x) = b^2 := by
  rw [k, f, add_sub_cancel_left, mul_pow, mul_pow, l, h]
  ring

end Weights


section Consecutive
variable {K : Type*} [Field K]

theorem lifted_quotient (x d m h N : K) :
    (-N*h + N*(N+1)*m*d)+x*h-2*N*x*m*d+x*(x-1)*m*d =
       (x-N)*(h+m*d*(x-N-1)) := by ring

theorem scalar_elimination (d j N a c f y z t L M : K) (hy : y ≠ 0)
    (h : d*(j-1-N)*z+a*y+f*(j+1)*t = 0)
    (g : L*y+c*(j+1)*t = 0)
    (q : M*z+c*j*y = 0) :
    M*(a*c-f*L)-d*c^2*j*(j-1-N)=0 := by
  apply mul_left_cancel₀ hy
  linear_combination M*c*h - M*f*g - d*c*(j-1-N)*q

theorem family_identity (N k : ℤ) :
    N*(k*N+1-k)-(k*N+1) = (k*(N-2)-1+2)*N-1 ∧
    k*N+1-(k*(N-2)-1+2) = 2*k := by constructor <;> ring

theorem last_corner (N k : ℤ) (hk : k≥2) (h : k*(N-2)-1≥3)
    (s : k ≤ 3) : N ≥ 4 := by
  have g : k = 2 ∨ k = 3 := by omega
  rcases g with e | e <;> rw [e] at h <;> omega

theorem linear_forcing (a b c x : K) (hc : c ≠ 0)
    (ha : a ≠ 0) (u : -b*x=c) (v : -a*x=0) : False := by
  have hx := (mul_eq_zero.mp v).resolve_left (neg_ne_zero.mpr ha)
  apply hc
  rw [← u, hx, mul_zero]

theorem nonzero_cubic [CharZero K] (m : K) (h : m ≠ 0) :
    m^3/6-m*(m^2/2) ≠ 0 := by
  rw [show m^3/6-m*(m^2/2)= -m^3/3 by ring]
  exact div_ne_zero (neg_ne_zero.mpr (pow_ne_zero 3 h)) (by norm_num)

open Polynomial

theorem too_many_integers [CharZero K] (q : Polynomial K) (N : ℕ)
    (hne : q ≠ 0) (bound : q.natDegree < N)
    (roots_on : ∀ i : ℕ, i < N → q.eval ((i : K) - 1) = 0) : False := by
  classical
  let g : ℕ → K := fun i => (i : K)-1
  have hi : Function.Injective g := by
    intro a b h
    exact Nat.cast_injective (sub_left_inj.mp h)
  have hle : (range N).image g ⊆ q.roots.toFinset := by
    intro x hx
    obtain ⟨i, h, rfl⟩ := mem_image.mp hx
    exact Multiset.mem_toFinset.mpr ((mem_roots hne).mpr (roots_on i (mem_range.mp h)))
  have h0 := card_le_card hle
  rw [card_image_of_injective _ hi, card_range] at h0
  have h1 := h0.trans (Multiset.toFinset_card_le _)
  exact (Nat.not_lt.mpr (h1.trans (card_roots' q))) bound

theorem seven_bound [CharZero K] (q : Polynomial K) (N : ℕ)
    (n : 4 ≤ N) (hne : q ≠ 0) (d : q.natDegree ≤ 6)
    (h : ∀ i : ℕ, i ≤ N+2 → q.eval ((i : K)-1) = 0) : False := by
  exact too_many_integers q (N+3) hne (by omega) (by intro i hi; exact h i (by omega))

end Consecutive

#print axioms triple_forced
#print axioms triple_form
#print axioms two_coeffs
#print axioms triple_impossible
#print axioms triple_obstruction
#print axioms six_only
#print axioms terminal_binomial
#print axioms degree_identity
#print axioms square_coeffs
#print axioms obstructed_quotient
#print axioms square_identity
#print axioms weighted_difference
#print axioms four_exception
#print axioms four_degree
#print axioms three_character
#print axioms ordinary_vector
#print axioms lost_constant
#print axioms primitive_expansion
#print axioms graded_jacobian
#print axioms pole_count_bounds
#print axioms fourth_count_bounds
#print axioms reverse_cut
#print axioms forced_low_degree
#print axioms split_residual
#print axioms quadratic_quotient
#print axioms subleading_ratio
#print axioms eighth_coefficient
#print axioms eighth_resonance
#print axioms bottom_contradiction
#print axioms upper_corner
#print axioms odd_product
#print axioms constant_jacobian
#print axioms vertical_three
#print axioms fold_root
#print axioms five_coefficients
#print axioms homogeneous_minor
#print axioms weighted_support
#print axioms layer_count
#print axioms no_small_child
#print axioms critical_point
#print axioms quadratic_slope
#print axioms lifted_quotient
#print axioms scalar_elimination
#print axioms family_identity
#print axioms last_corner
#print axioms linear_forcing
#print axioms nonzero_cubic
#print axioms too_many_integers
#print axioms seven_bound

end RootBounds
