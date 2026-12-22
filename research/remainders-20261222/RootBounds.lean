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

end RootBounds
