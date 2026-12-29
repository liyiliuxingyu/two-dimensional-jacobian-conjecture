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
namespace Six

section SplitArithmetic

-- G810: the error incurred by summing the lower bounds is strictly
-- below one.  This form separates arithmetic from the valuation argument.
theorem integer_gap (w b u j v : ℤ) (hb : 0 ≤ b) (hj : 0 ≤ j) (hv : v ≤ 2)
    (h : 3 * (w-u) ≤ v - b*j) :
    w ≤ u ∧ (w = u → b*j ≤ v) := by
  have hn := mul_nonneg hb hj
  omega

theorem nonzero_remainder (j b k c : ℤ)
    (hj : 1 ≤ j) (hk : k = 4 ∨ k = 5) (hc : 2 ≤ c)
    (hb : b = 3*c) (h : (b-k)*j ≤ k-3) :
    k = 5 ∧ c = 2 := by
  have h₁ : 0 ≤ b-k := by omega
  have h₂ := mul_nonneg h₁ (sub_nonneg.mpr hj)
  rcases hk with hk | hk <;> subst k <;> constructor <;> nlinarith

theorem interpolation_value (q a j l d t : ℚ)
    (hl : l = q-a) (hd : d = 6*q-2*(3*a+j)) :
    -l*(-5*t)-(d-l)*t = 2*j*t := by
  rw [hl,hd]
  ring

-- G816 and G842: bounds on the leading exponent at two centers.
theorem two_groups (r d a i : ℤ)
    (hd : d = 2*a+1) (hi : i ≤ (r+1)*a-d) :
    i ≤ (r-1)*a-1 := by
  nlinarith

theorem even_step (k a i n D m : ℚ)
    (hm : 2-k*D = m) (hi : 2*a-D*i ≤ n*m) (hu : i ≤ k*a) :
    0 ≤ k*a-i ∧ D*(k*a-i) ≤ (n-a)*m := by
  exact ⟨sub_nonneg.mpr hu, by linear_combination hi - a * hm⟩

theorem odd_step (k a i n D m : ℚ)
    (hp : 0 < D) (hm : 2-k*D = m)
    (hi : 2*a+1-D*i ≤ n*m) (hu : i ≤ k*a-1) :
    a*m+1+D ≤ n*m := by
  linear_combination hi + D * hu - a * hm

theorem odd_first (r a b : ℤ) (hr : 1 ≤ r) (ha : 0 ≤ a) (hb : 1 ≤ b)
    (h : 2*a+(4*r+1)+2*r*b ≤ 2*(3*r+1)) :
    a = 0 ∧ b = 1 := by
  have h₁ : 0 ≤ (r-1)*(b-1) :=
    mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr hb)
  constructor <;> nlinarith

theorem odd_second (r a b : ℤ) (hr : 1 ≤ r) (ha : 0 ≤ a) (hb : 1 ≤ b)
    (h : 2*a+(4*r+1)+2*r*b ≤ 2*(4*r+1)) :
    (b = 1 ∧ a ≤ r) ∨ (b = 2 ∧ a = 0) := by
  by_cases h₁ : b = 1
  · left
    rw [h₁] at h
    exact ⟨h₁, by omega⟩
  · have h₂ : 2 ≤ b := by omega
    have h₃ := mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr h₂)
    right
    constructor <;> nlinarith

end SplitArithmetic

section RationalSection

open Polynomial

variable {K : Type*} [Field K] [CharZero K]

-- A different proof of the last step in G812b.  A nonzero constant
-- Wronskian forces both polynomials to be at most linear.
theorem wronskian_degree (A B : K[X]) (c : K) (hc : c ≠ 0)
    (h : A * derivative B - derivative A * B = C c) :
    A.natDegree ≤ 1 := by
  have hab : IsCoprime A B := by
    refine ⟨C c⁻¹ * derivative B, -C c⁻¹ * derivative A, ?_⟩
    calc
      _ = C c⁻¹ * (A * derivative B - derivative A * B) := by ring
      _ = 1 := by rw [h, ← map_mul, inv_mul_cancel₀ hc, map_one]
  have h₁ := congrArg (derivative (R := K)) h
  rw [derivative_C,derivative_sub,derivative_mul,derivative_mul] at h₁
  have h₂ : A ∣ derivative (derivative A) := by
    apply hab.dvd_of_dvd_mul_right
    exact ⟨derivative (derivative B),by linear_combination -h₁⟩
  by_cases hz : derivative (derivative A) = 0
  · have h₃ := derivative_eq_zero.mp hz
    rw [natDegree_derivative] at h₃
    omega
  · have h₃ := natDegree_le_of_dvd h₂ hz
    rw [natDegree_derivative,natDegree_derivative] at h₃
    have h₄ : (derivative A).natDegree ≠ 0 := fun h₅ => hz (derivative_eq_zero.mpr h₅)
    rw [natDegree_derivative] at h₄
    omega

-- G827: use u for the variable s in the coefficient ring K[u],
-- and X for the translated ordinary variable.
omit [CharZero K] in
theorem square_section (E J : K[X][X]) (a c : K)
    (h : E^2 - J*(X-C (C a)) = C (C c)) :
    ∃ (e : K) (B : K[X][X]), e^2=c ∧
      E=C (C e)+(X-C (C a))*B ∧
      J=2*C (C e)*B+(X-C (C a))*B^2 := by
  have hk := congrArg (eval (C a)) h
  simp only [eval_sub,eval_mul,eval_pow,eval_X,eval_C,
    sub_self,mul_zero,sub_zero] at hk
  have hl := congrArg natDegree hk
  rw [natDegree_pow,natDegree_C] at hl
  let e := (eval (C a) E).coeff 0
  have he : eval (C a) E = C e :=
    eq_C_of_natDegree_eq_zero (by omega)
  have he' : e^2 = c := by
    rw [he, ← map_pow] at hk
    exact C_injective hk
  obtain ⟨B,hb⟩ := X_sub_C_dvd_sub_C_eval (a:=C a) (p:=E)
  rw [he] at hb
  have hB : E = C (C e)+(X-C (C a))*B := by linear_combination hb
  refine ⟨e,B,he',hB,?_⟩
  apply mul_left_cancel₀ (X_sub_C_ne_zero (C a))
  rw [hB,← he',map_pow,map_pow] at h
  linear_combination -h

end RationalSection

section Parity

variable {K : Type*} [Field K] [CharZero K]

-- G827: a linear divisor of a nonzero multiple of s^2 has
-- no constant or z coefficient. Evaluate on the two slices z=0,1.
omit [CharZero K] in
theorem linear_divisor (a b d c : K) (ha : a ≠ 0) (hc : c ≠ 0)
    (G : K → K → K)
    (h : ∀ s z : K, (a*s+b*z+d)*G s z = c*s^2) :
    b = 0 ∧ d = 0 := by
  have hz (z : K) : b*z+d = 0 := by
    let s := -(b*z+d)/a
    have he : a*s+b*z+d = 0 := by
      dsimp [s]
      field_simp
      ring
    have hq := h s z
    rw [he,zero_mul] at hq
    have hs : s = 0 :=
      (sq_eq_zero_iff.mp ((mul_eq_zero.mp hq.symm).resolve_left hc))
    rw [hs] at he
    simpa using he
  have hd : d = 0 := by simpa using hz 0
  exact ⟨by simpa [hd] using hz 1, hd⟩

theorem even_jacobian (u₁ u₂ v₁ v₂ c : K) (hc : c ≠ 0)
    (pos : u₁*v₂-u₂*v₁ = c)
    (neg : (-u₁)*v₂-u₂*(-v₁) = c) : False := by
  apply hc
  linear_combination -(pos + neg) / 2

-- G846: two polynomial identities in an indeterminate w cannot be
-- equal when one has a nonzero w^6 coefficient absent in the other.
theorem no_constant_slope (a c l : K) (hc : c ≠ 0)
    (h : ∀ w : K, 6*a*l*w^5=c*w^6) : False := by
  apply hc
  linear_combination (h 1) - (h 2) / 32

omit [CharZero K] in
theorem no_cubic_pole (a : K → K) (c : K) (hc : c ≠ 0)
    (h : ∀ w : K, w^3*a w=c) : False := by
  apply hc
  simpa using (h 0).symm

end Parity

section Identities

variable {K : Type*} [CommRing K]

-- Even coefficients of the centered cubic product in G832.
theorem cubic_product (x z g h i k l : K) :
    (x*z^3+g*z^2+h*z+k)*(x*z^3+g*z^2+i*z+l) =
      x^2*z^6+2*x*g*z^5+(g^2+x*(h+i))*z^4+
      (x*(k+l)+g*(h+i))*z^3+(h*i+g*(k+l))*z^2+
      (h*l+i*k)*z+k*l := by ring

theorem odd_jacobian (x z G C D E F : K) :
    (z^2+G)*(5*x^2*z^4+3*C*z^2+E) -
    (2*x*z)*(2*x*z^5+D*z^3+F*z) =
      x^2*z^6+(3*C-2*x*D+5*x^2*G)*z^4+
      (E-2*x*F+3*C*G)*z^2+G*E := by ring

def topCubic (n r : K) := 15*r^3-45*r^2+15*(3-4*n)*r-(5-8*n)*(3-4*n)

theorem leading_cubic (n r c : K)
    (h₁ : (3-4*n)*c+5*r=15)
    (h₂ : 5-8*n+3*c*r^2=15*r) :
    topCubic n r = 0 := by
  unfold topCubic
  linear_combination 3*r^2 * h₁ - (3-4*n)*h₂

theorem excluded_root (n : K) :
    topCubic n (1-2*n) = -8*n*(3*n-1)*(5*n-2) := by
  unfold topCubic
  ring

-- G837. x denotes the variable in the univariate system, t denotes tau.
theorem gamma_second (B t x y : K) :
    t*y*x^2+(-3*B-t)*(2*y*x^2) = (-6*B-t)*y*x^2 := by ring

theorem gamma_third (B t x y S k : K) (hk : k = -B^3-t*B^2) :
    (k+y*x^2)^2-S*x*B*(k+y*x^2)+t*y*x^2*B^2-
      (k^2-S*x*B*k) = (-2*B^3-t*B^2-S*x*B)*y*x^2+y^2*x^4 := by
  rw [hk]
  ring

-- G845: M = v^2. Multiplication by 2v removes the denominators.
theorem split_jacobian (a v M F T E N P Q D b e : K)
    (hm : v^2=M) (he : D*P-b*Q=a*e) :
    (2*v*P+a*F)*(E+v*D)-(2*v*Q+a*T)*(N+v*b) =
      2*a*M*e+a*(E*F-N*T)+v*(2*(E*P-N*Q)+a*(D*F-b*T)) := by
  linear_combination 2*a*e*hm + 2*v^2*he

theorem split_right (v M H : K) (hm : v^2=M) :
    (v+H)^3 = 3*H*M+H^3+v*(M+3*H^2) := by
  linear_combination (v+3*H)*hm

theorem split_constant (b D a P Q E N e : K)
    (he : D*P-b*Q=a*e) :
    D*(E*P-N*Q)=(b*E-D*N)*Q+a*E*e := by
  linear_combination E*he

end Identities

section Triple

variable {K : Type*} [CommRing K]

-- G847--849: all seven coefficients, with a1,...,m1 denoting T derivatives.
theorem triple_coefficients
    (T f a b d e l a1 b1 c1 d1 e1 l1 m1 : K) :
    (f^3+a1*f^2+b1*f+c1)*(4*T*f^3+3*d*f^2+2*e*f+l) -
    (3*T*f^2+2*a*f+b)*(f^4+d1*f^3+e1*f^2+l1*f+m1) =
      T*f^6+
      (4*T*a1-3*T*d1-2*a+3*d)*f^5+
      (4*T*b1-3*T*e1-2*a*d1-b+3*d*a1+2*e)*f^4+
      (4*T*c1-3*T*l1-2*a*e1-b*d1+3*d*b1+2*e*a1+l)*f^3+
      (-3*T*m1-2*a*l1-b*e1+3*d*c1+2*e*b1+l*a1)*f^2+
      (-2*a*m1-b*l1+2*e*c1+l*b1)*f-b*m1+l*c1 := by ring

theorem normalized_fifth (a d g : K) (ha : a = -g)
    (hd : -2*a+3*d = -g) : 3*(d-a) = 0 := by
  linear_combination hd - ha

theorem normalized_fourth (b e g : K) (hb : b = -g)
    (he : -b+2*e = -g) : 2*(e-b) = 0 := by
  linear_combination he - hb

-- G852: the coefficient forcing B*C=0 after A=0.
theorem first_nonzero (r q B C E L : K)
    (he : (6*r+1)*E=(8*r+3)*B)
    (hl : (9*r+2)*L=4*q*C)
    (hx : -r*B*L+2*q*E*C=0) :
    (120*r^2+82*r+12)*q*B*C=0 := by
  linear_combination
    (6*r+1)*(9*r+2)*hx + r*B*(6*r+1)*hl - 2*q*C*(9*r+2)*he

theorem clear_quintic (h j C a b c : K)
    (hx : h*C+j=0) (hy : a*C^2+b*C+c=0) :
    a*j^2 - b*j*h + c*h^2=0 := by
  linear_combination h^2 * hy + (a*(j-h*C)-b*h)*hx

end Triple

section DegreeObstruction

open Polynomial

variable {K : Type*} [Field K]

-- G845--846, over the field of rational functions in f.
-- D = C', F = partial_f M, P = partial_f A, Q = partial_T A.
theorem impossible_odd_system (r : ℕ) (hr : 1 < r)
    (D F P Q R : K[X]) (a b e u : K) (ha : a ≠ 0)
    (hd : D.natDegree = r-1) (hf : F.natDegree = 1)
    (hq : Q.natDegree = 3*r) (hR : R.natDegree ≤ 1)
    (h₁ : D*P = C b*Q + C u)
    (h₂ : C e*P = C a*(D*F)+R) : False := by
  have d0 : D ≠ 0 := by
    intro h
    rw [h,natDegree_zero] at hd
    omega
  have f0 : F ≠ 0 := by
    intro h
    rw [h,natDegree_zero] at hf
    omega
  have dF : (C a*(D*F)).natDegree = r := by
    rw [natDegree_mul (C_ne_zero.mpr ha) (mul_ne_zero d0 f0),
      natDegree_mul d0 f0,natDegree_C,hd,hf]
    omega
  have hP : (C e*P).natDegree = r := by
    rw [h₂,natDegree_add_eq_left_of_natDegree_lt (by omega : R.natDegree <
      (C a*(D*F)).natDegree)]
    exact dF
  have ep : C e * P ≠ 0 := by
    intro h
    rw [h,natDegree_zero] at hP
    omega
  have e0 : C e ≠ 0 := left_ne_zero_of_mul ep
  have p0 : P ≠ 0 := right_ne_zero_of_mul ep
  rw [natDegree_mul e0 p0,natDegree_C] at hP
  have hh : (D*P).natDegree = (r-1)+r := by
    rw [natDegree_mul d0 p0,hd]
    omega
  rw [h₁] at hh
  by_cases hz : b = 0
  · rw [hz,map_zero,zero_mul,zero_add,natDegree_C] at hh
    omega
  · have q0 : Q ≠ 0 := by
      intro h
      rw [h,natDegree_zero] at hq
      omega
    have hq' : (C b * Q).natDegree = 3*r := by
      rw [natDegree_mul (C_ne_zero.mpr hz) q0,natDegree_C,hq,zero_add]
    have hu : (C u).natDegree < (C b * Q).natDegree := by
      rw [natDegree_C,hq']
      omega
    rw [natDegree_add_eq_left_of_natDegree_lt hu] at hh
    omega

end DegreeObstruction

#print axioms integer_gap
#print axioms nonzero_remainder
#print axioms interpolation_value
#print axioms two_groups
#print axioms even_step
#print axioms odd_step
#print axioms odd_first
#print axioms odd_second
#print axioms wronskian_degree
#print axioms square_section
#print axioms linear_divisor
#print axioms even_jacobian
#print axioms no_constant_slope
#print axioms no_cubic_pole
#print axioms cubic_product
#print axioms odd_jacobian
#print axioms leading_cubic
#print axioms excluded_root
#print axioms gamma_second
#print axioms gamma_third
#print axioms split_jacobian
#print axioms split_right
#print axioms split_constant
#print axioms triple_coefficients
#print axioms normalized_fifth
#print axioms normalized_fourth
#print axioms first_nonzero
#print axioms clear_quintic
#print axioms impossible_odd_system

end Six
