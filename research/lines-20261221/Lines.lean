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
namespace Lines

section Differences
open Polynomial

def delta : ℕ → (ℕ → ℤ) → ℕ → ℤ
  | 0, f => f
  | k+1, f => fun i => delta k f (i+1) - delta k f i

theorem delta_step (r : ℕ) (f : ℕ → ℤ) (i : ℕ) :
    delta r f (i+1) = delta r f i + delta (r+1) f i := by
  change delta r f (i+1) = delta r f i + (delta r f (i+1) - delta r f i)
  ring

theorem delta_first (r : ℕ) (f : ℕ → ℤ) :
    delta (r+1) f = delta r (fun i => f (i+1) - f i) := by
  induction r with
  | zero => rfl
  | succ k ih =>
    funext i
    change delta (k+1) f (i+1) - delta (k+1) f i =
      delta k (fun i => f (i+1) - f i) (i+1) - delta k (fun i => f (i+1) - f i) i
    rw [ih]

-- The sign propagation does not require constructing binomial coefficients.
theorem forward_sign (f : ℕ → ℤ) (r : ℕ) (h0 : 0 < f 0)
    (hi : ∀ j ≤ r, 0 ≤ delta j f 0) (hz : ∀ n, delta (r+1) f n = 0) :
    ∀ n, 0 < f n ∧ ∀ j ≤ r, 0 ≤ delta j f n := by
  intro n
  induction n with
  | zero => exact ⟨h0, hi⟩
  | succ n ih =>
    have hn (j : ℕ) (hj : j ≤ r) : 0 ≤ delta (j+1) f n := by
      by_cases he : j = r
      · rw [he, hz]
      · exact ih.2 _ (by omega)
    constructor
    · have e := delta_step 0 f n
      change f (n+1) = f n + delta 1 f n at e
      rw [e]
      exact add_pos_of_pos_of_nonneg ih.1 (hn 0 (by omega))
    · intro j hj
      rw [delta_step]
      exact add_nonneg (ih.2 _ hj) (hn j hj)

theorem difference_degree (P : ℤ[X]) (d : ℕ) (hp : P.natDegree ≤ d+1) :
    (P.comp (X + C (1:ℤ)) - P).natDegree ≤ d := by
  let Q : ℤ[X] := P.comp (X + C (1:ℤ))
  have hq : Q.natDegree=P.natDegree := by
    simp only [Q,natDegree_comp,natDegree_X_add_C,mul_one]
  have hl : Q.leadingCoeff=P.leadingCoeff := by
    unfold Q
    rw [leadingCoeff_comp (by simp),leadingCoeff_X_add_C,one_pow,mul_one]
  change (Q-P).natDegree ≤ d
  by_contra! h
  have hu := natDegree_sub_le Q P
  have he : (Q-P).natDegree = P.natDegree := by omega
  have hz : (Q-P).leadingCoeff = 0 := by
    rw [← coeff_natDegree,he,coeff_sub,← hq,coeff_natDegree,hq,coeff_natDegree,hl,sub_self]
  have heq := leadingCoeff_eq_zero.mp hz
  rw [heq,natDegree_zero] at h
  omega

theorem difference_cutoff (d : ℕ) (P : ℤ[X]) (hp : P.natDegree ≤ d) (a : ℤ) :
    ∀ n, delta (d+1) (fun i => P.eval (a+i)) n = 0 := by
  induction d generalizing P with
  | zero =>
    have he := eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_le_zero hp)
    intro n
    rw [he]
    simp [delta]
  | succ d ih =>
    have hh := ih _ (difference_degree P d hp)
    intro n
    rw [delta_first]
    simpa only [eval_sub,eval_comp,eval_add,eval_X,eval_C,Nat.cast_add,
        Nat.cast_one,add_assoc] using hh n

theorem positive_tail (P : ℤ[X]) (d : ℕ) (a : ℤ) (hp : P.natDegree ≤ d)
    (h0 : 0 < P.eval a)
    (hf : ∀ j ≤ d, 0 ≤ delta j (fun i => P.eval (a+i)) 0) (n : ℕ) :
    0 < P.eval (a+n) := by
  exact (forward_sign _ d (by simpa using h0) hf (difference_cutoff d P hp a) n).1

end Differences

section Regularization
variable {K : Type*} [Field K] [CharZero K]

-- G941 in logarithmic coordinates: r=P'/P, s=P''/P,
-- c=C/P, e=phi', R=(nabla K_3)/P.
theorem cubic_regularization (m a e M l c z r s : K)
    (he : e=2*m*M+l*a) :
    2*(m+1)/3*(M-a*r/2)^3 - (z+c)*(M-a*r/2) -
       (3*a^2*e*r^2+2*a^3*r*s-(l+(m+1)*r)*a^3*r^2)/12 =
      2*(m+1)/3*M^3-z*M-M*c + (-(m+1)*a*M^2+z*a/2)*r +
        r*((a^2*M/2-l*a^3/6)*r-a^3*s/6+a*c/2) := by
  rw [he]
  ring

-- G942: remove phi^3(nu' + Lambda nu) by the previous equation.
theorem project_cubic (m a M l u du J D g : K)
    (hg : g=a^2*(du+u^2+l*u)+2*J*u+D) :
    2*m*a^3*u^2 -
       6*(a*M^2/2 - a^3*u^2/6 - a^3*(du+l*u)/3 + a*g/2) =
      (2*m-1)*a^3*u^2 - 4*a*J*u - a*g - 3*a*M^2 - 2*a*D := by
  rw [hg]
  ring

omit [CharZero K] in
theorem monomial_direction (x y z r y₀ z₀ : K) (hz : z ≠ 0)
    (he : z^5 = r*z₀^5) (hx : x^10=r)
    (hy : x^9*y=r*y₀) (ht : x^8*z=r*z₀) :
    x ≠ 0 ∧ y=x*y₀ ∧ z=x^2*z₀ := by
  subst r
  have ne : x ≠ 0 := by
    intro h
    rw [h, zero_pow (by decide : 10 ≠ 0), zero_mul] at he
    exact pow_ne_zero 5 hz he
  refine ⟨ne, ?_, ?_⟩
  · apply mul_left_cancel₀ (pow_ne_zero 9 ne)
    rw [hy]
    ring
  · apply mul_left_cancel₀ (pow_ne_zero 8 ne)
    rw [ht]
    ring

omit [CharZero K] in
theorem weighted_moments (n x : K) (_hn : 3*n+1 ≠ 0) :
    let r := n*x/(3*n+1)
    let b := -(2*n+1)*x/(3*n+1)
    (2*n+1)*r+n*b=0 ∧
    (2*n+1)*r^2+n*b^2 = -(3*n+1)*r*b ∧
    (2*n+1)*r^3+n*b^3 = -(3*n+1)*r*b*(r+b) := by
  intro r b
  have h : (2*n+1)*r+n*b=0 := by
    unfold r b
    field_simp
    ring
  refine ⟨h, ?_, ?_⟩
  · linear_combination (r+b)*h
  · linear_combination (r^2+r*b+b^2)*h

omit [CharZero K] in
theorem center_fixed (n m x e : K) (h : 2*m=3*n+1) (hn : n+1 ≠ 0)
    (he : 2*(m+1-2*(n+1))*e=-(n+1)*x) : e=x := by
  apply mul_left_cancel₀ hn
  linear_combination e*h - he

end Regularization

section Primitive
open Polynomial
variable {K : Type*} [Field K] [CharZero K]


-- This version allows the factor F to be constant and nonzero.
theorem top_term (F R : K[X]) (hf : F ≠ 0) (hr : 0 < R.natDegree) :
    (F * derivative R).coeff (F.natDegree+R.natDegree-1) =
      F.leadingCoeff * R.leadingCoeff * (R.natDegree : K) := by
  have hd : derivative R ≠ 0 := by
    have hR : R ≠ 0 := by intro e; simp [e] at hr
    have ha : (derivative R).leadingCoeff ≠ 0 := by
      rw [leadingCoeff_derivative]
      exact mul_ne_zero (leadingCoeff_ne_zero.mpr hR) (by exact_mod_cast hr.ne')
    exact leadingCoeff_ne_zero.mp ha
  rw [show F.natDegree+R.natDegree-1 = (F * derivative R).natDegree by
    rw [natDegree_mul hf hd, natDegree_derivative]
    omega]
  rw [coeff_natDegree, leadingCoeff_mul, leadingCoeff_derivative, mul_assoc]

-- G950 after taking trace and excluding finite poles.
theorem short_primitive (H M D : K[X]) (a : K) (hH : 2 ≤ H.natDegree)
    (hD : D.natDegree+2 ≤ H.natDegree)
    (ha : (M.natDegree : K)+a*(H.natDegree : K) ≠ 0)
    (he : D=H*derivative M + C a * (derivative H * M)) :
    M = 0 ∧ D = 0 := by
  have nh : H ≠ 0 := by intro h; simp [h] at hH
  have hp : 0 < H.natDegree := by omega
  have hm : M = 0 := by
    by_contra h
    have hc := coeff_eq_zero_of_natDegree_lt (p := D)
      (show D.natDegree < H.natDegree+M.natDegree-1 by omega)
    have c1 : (H * derivative M).coeff (H.natDegree+M.natDegree-1) =
        H.leadingCoeff * M.leadingCoeff * (M.natDegree : K) := by
      by_cases hm' : M.natDegree=0
      · have dh : derivative M = 0 := by
          rw [eq_C_of_natDegree_eq_zero hm', derivative_C]
        simp [dh, hm']
      · exact top_term H M nh (by omega)
    rw [he, coeff_add, c1, coeff_C_mul, mul_comm (derivative H),
        add_comm H.natDegree M.natDegree, top_term M H h hp] at hc
    apply mul_ne_zero (mul_ne_zero (leadingCoeff_ne_zero.mpr nh) (leadingCoeff_ne_zero.mpr h)) ha
    linear_combination hc
  exact ⟨hm, by simp [he,hm]⟩

end Primitive

section Distances

theorem first_two_exclusions (s d : ℚ) (hs : 0<s)
    (h₂ : 2*s < 2*d → 2*s=d)
    (h₃ : 3*s < 2*d → 3*s=d) : d ≤ s := by
  by_contra! h
  have eq := h₂ (by linarith)
  have eq' := h₃ (by linarith)
  linarith

theorem orbit_table (r L A D : ℤ) (hr : 2 ≤ r) (hl : 1 ≤ L)
    (ha : 1 ≤ A) (hd : D ≤ r)
    (hu : A*(r-1)*L ≤ D) (ht : D < A*r*L)
    (hc : A=2 → D≠2) :
    (L=1 ∧ A=1 ∧ D=r-1) ∨ (r=2 ∧ L=2 ∧ A=1 ∧ D=2) := by
  have h₁ : A*L ≤ 2 := by
    by_contra! h
    have hz : 0 ≤ (A*L-3)*(r-1) := mul_nonneg (by omega) (by omega)
    nlinarith
  have h₂ : A = 1 ∨ A = 2 := by
    have h₀ : 0 ≤ A*(L-1) := mul_nonneg (by omega) (by omega)
    have : A ≤ 2 := by linarith
    omega
  rcases h₂ with h|h
  · subst A
    have hh : L=1 ∨ L=2 := by omega
    rcases hh with h|h
    · subst L
      left
      exact ⟨rfl,rfl,by nlinarith⟩
    · subst L
      right
      exact ⟨by nlinarith,rfl,rfl,by nlinarith⟩
  · subst A
    have h : L=1 := by omega
    subst L
    exact (hc rfl (by nlinarith)).elim

theorem no_third_distance (c t e : ℤ) (hc : c=2*t+1)
    (he : c-4=4*e) : False := by omega

theorem second_distance (c e : ℤ) (he : 2*(c-3)=5*e) :
    5 ∣ c-3 := by omega

theorem no_rotating_inside (c k : ℤ) (hk : 2*c-3=2*k) : False := by omega

theorem powers_center (a z : ℚ) :
    -(z+a/2)^2+(z-a)*(z+a/2) = -3*a*(z+a/2)/2 := by ring

end Distances

section Bounds

theorem first_indicial (m : ℤ) (hm : 3 ≤ m) :
    0 < 2*m^3-m^2-8*m+1 ∧ 2*(2*m^3-m^2-8*m+1)<2*m*(2*m^2+2*m-3) := by
  have hh : 0 ≤ (m-3)^3 := pow_nonneg (by omega) 3
  constructor
  · nlinarith [sq_nonneg (m-3)]
  · nlinarith [sq_nonneg m]

theorem second_indicial (n : ℤ) (hn : 1 ≤ n) :
    0 < 6*n^3+9*n^2-5*n-2 ∧
    6*n^3+9*n^2-5*n-2 < (3*n+1)*(3*n^2+5*n-1) := by
  have hh : 0 ≤ (n-1)^3 := pow_nonneg (by omega) 3
  constructor <;> nlinarith [sq_nonneg (n-1)]

theorem descending_nonzero (m n i : ℤ) (hm : 2 ≤ m) (hn : 1 ≤ n) (hi : 0 ≤ i) :
    5-i-m-2*m^2 < 0 ∧ 4-i-2*(n+1)-(3*n-1)*(n+1) < 0 := by
  constructor <;> nlinarith

theorem gap_exponents (i j : ℤ) (hi : 0 ≤ i) (h : 3*j-i ≤ 2) :
    -1 ≤ i-2*j ∧ (i-2*j=-1 → i=1 ∧ j=1) := by omega

theorem extremal_exponents (i j n : ℤ) (hi : 0 ≤ i) (h : 3*j-i ≤ 3*n) :
    -2*n ≤ i-2*j ∧ (i-2*j= -2*n → i=0 ∧ j=n) := by omega

theorem special_terms (d j : ℤ) (h : j ≤ 2*d+1) :
    -d < d+2-j ∧ j < 2*d+2 := by omega

theorem small_contradiction {K : Type*} [Field K] (a x y l : K) (ha : a ≠ 0)
    (hx : a*x^9=0) (hy : a*y^9=0) (hl : a*l^9=0) :
    x=0 ∧ y=0 ∧ l=0 := by
  refine ⟨?_, ?_, ?_⟩
  · exact eq_zero_of_pow_eq_zero ((mul_eq_zero.mp hx).resolve_left ha)
  · exact eq_zero_of_pow_eq_zero ((mul_eq_zero.mp hy).resolve_left ha)
  · exact eq_zero_of_pow_eq_zero ((mul_eq_zero.mp hl).resolve_left ha)

end Bounds
section Kernel

-- The first coordinates are the leading columns.  Subtract kernel vectors
-- whose trailing coordinates form a unit matrix.
theorem coefficient_zero {I J W K : Type*}
    [Field K] [AddCommGroup W] [Module K W] [Fintype J]
    (A : (I → K) →ₗ[K] W) (B : J → W) (c : J → I → K) (j : I)
    (hi : Function.Injective A)
    (hjet : ∀ k, A (c k) + B k = 0) (hc : ∀ k, c k j = 0)
    (u : I → K) (v : J → K) (hr : A u + ∑ k, v k • B k = 0) :
    u j = 0 := by
  have hB (k : J) : B k = -A (c k) := by
    exact eq_neg_of_add_eq_zero_left (by rw [add_comm,hjet])
  have hu : u = ∑ k, v k • c k := by
    apply hi
    rw [map_sum]
    simp_rw [hB, smul_neg] at hr
    rw [Finset.sum_neg_distrib, ← sub_eq_add_neg, sub_eq_zero] at hr
    simpa only [map_smul] using hr
  rw [hu, Finset.sum_apply]
  simp [hc]

theorem column_power {K : Type*} [Field K] (x : K) (h : x^9 = 0) :
    x=0 := eq_zero_of_pow_eq_zero h

end Kernel
section Axis

theorem critical_budget (e N D : ℤ) :
    (N-1)*e-(D-e-1)=e*N-D+1 := by ring

theorem common_lower_bound (e g d : ℤ) (he : 2 ≤ e) (hd : 2 ≤ d)
    (h : (d-1)*(e+1) ≤ (e-1)*g) : d ≤ g := by
  by_contra! h'
  have t := mul_le_mul_of_nonneg_left (show g ≤ d-1 by omega) (show 0 ≤ e-1 by omega)
  nlinarith

-- The count at a single, unsplit critical section stops at a zero order.
theorem step_divisibility (f : ℕ → ℕ) (d : ℕ) (hd : 0 < d)
    (h : ∀ i, 0 < f i → f (i+1)+d=f i) (n : ℕ) :
    d ∣ f n := by
  generalize hne : f n = z
  induction z using Nat.strong_induction_on generalizing n with
  | ind z ih =>
    by_cases hz : z = 0
    · simp [hz]
    have hstep := h n (by omega)
    have hl : f (n+1) < z := by omega
    rw [← hne,← hstep]
    exact dvd_add (ih _ hl _ rfl) (dvd_refl d)

theorem split_example (s v : ℚ) :
    let a := v^3+s*v
    let y := v^2+s
    y^4*v^4 = a^4 ∧ (3*v^2+s=0 → a= -2*v^3) := by
  intro a y
  unfold a y
  constructor
  · ring
  · intro h
    linear_combination v*h

theorem two_case_multiple (k h n : ℤ) (hk : 7 ≤ k)
    (hodd : k=2*n+1) (hh : 2 ≤ h) (hpar : 2 ∣ h) :
    ¬ (k*h-2 ∣ 4*k-18) := by
  intro hd
  by_cases hx : h = 2
  · subst h
    have : 4 ∣ k*2-2 := ⟨n,by omega⟩
    have := dvd_trans this hd
    omega
  · have ht : 4 ≤ h := by omega
    have hlt : 4*k-18 < k*h-2 := by nlinarith
    exact (not_le.mpr hlt) (Int.le_of_dvd (by omega) hd)

theorem three_case_multiple (k c : ℤ) (hc : 3 ≤ c) (hk : k=3*c-1) :
    ¬ (k*2-2 ∣ 4*k-22) := by
  intro h
  have h1 : k*2-2 ∣ 18 := by
    have hi := dvd_sub (dvd_mul_right (k*2-2) 2) h
    convert hi using 1
    ring
  have hh : k*2-2 ≤ 18 := Int.le_of_dvd (by decide) h1
  have : k=8 := by omega
  rw [this] at h1
  norm_num at h1

end Axis
section LaurentEnds

theorem coefficient_multiplier (m a t : ℚ)
    (h : 2*m^3-m^2-8*m+1=2*m*(2*m^2+2*m-3)*a)
    (ht : t=m+1+a) :
    2*m*(2*m^2+2*m-3)*t=4*m^4+10*m^3-3*m^2-14*m+1 := by
  rw [ht]
  linear_combination -h

theorem distance_odd (c k j : ℤ) (h : k=2*c-1) (hj : j ≤ k) :
    j < 2*c ∧ 2*c+1-1=k+1 := by omega

theorem same_coefficient {K : Type*} [Field K] (a b c l x : K)
    (h1 : b=0 → a*x=0) (h2 : b=0 → a=0 → (c-2*l)^2*x=0)
    (h3 : b=0 → x=0 → False) (h4 : b=0 → a=0 → c=2*l → False) :
    b≠0 := by
  intro hb
  have hx : x ≠ 0 := h3 hb
  have ha := (mul_eq_zero.mp (h1 hb)).resolve_right hx
  have hh := (mul_eq_zero.mp (h2 hb ha)).resolve_right hx
  exact h4 hb ha (sub_eq_zero.mp (eq_zero_of_pow_eq_zero hh))

theorem critical_square (v w l : ℚ) (h : v*w=1) :
    (v-1+l*w)^2=v^2-2*v+1+2*l-2*l*w+l^2*w^2 := by
  linear_combination 2*l*h

theorem third_correction (m b κ : ℚ) :
    (-m*b+b)*κ = -(m-1)*b*κ := by ring

theorem cancel_equations {K : Type*} [Field K] (r t d w p q : K)
    (hu : d ≠ 0) (hw : d*w=p*r-q*t) (hr : r=0) (ht : t=0) :
    w=0 := by
  rw [hr,ht,mul_zero,mul_zero,sub_zero] at hw
  exact (mul_eq_zero.mp hw).resolve_left hu

theorem forbid_unit {K : Type*} [Field K] (b l : K) (hb : b ≠ 0)
    (hl : l ≠ 0) : b^5*l ≠ 0 :=
  mul_ne_zero (pow_ne_zero 5 hb) hl

end LaurentEnds

#print axioms delta_step
#print axioms delta_first
#print axioms forward_sign
#print axioms difference_degree
#print axioms difference_cutoff
#print axioms positive_tail
#print axioms cubic_regularization
#print axioms project_cubic
#print axioms monomial_direction
#print axioms weighted_moments
#print axioms center_fixed
#print axioms top_term
#print axioms short_primitive
#print axioms first_two_exclusions
#print axioms orbit_table
#print axioms no_third_distance
#print axioms second_distance
#print axioms no_rotating_inside
#print axioms powers_center
#print axioms first_indicial
#print axioms second_indicial
#print axioms descending_nonzero
#print axioms gap_exponents
#print axioms extremal_exponents
#print axioms special_terms
#print axioms small_contradiction
#print axioms coefficient_zero
#print axioms column_power
#print axioms critical_budget
#print axioms common_lower_bound
#print axioms step_divisibility
#print axioms split_example
#print axioms two_case_multiple
#print axioms three_case_multiple
#print axioms coefficient_multiplier
#print axioms distance_odd
#print axioms same_coefficient
#print axioms critical_square
#print axioms third_correction
#print axioms cancel_equations
#print axioms forbid_unit

end Lines
