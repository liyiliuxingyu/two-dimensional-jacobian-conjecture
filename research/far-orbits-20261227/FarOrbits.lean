import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.ZMod.Basic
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
import Mathlib.Order.Interval.Finset.Nat
open Finset
namespace FarOrbits
section Affine

theorem union_length (m n r d N p q v V : ℤ)
    (hm : m = d*n+2) (hs : p+q-1 = r*(N*n+1)+n) :
    n*((N*r+1)*v+d*V) - (r*v*(v-1)+2*(v-1)*V-m*V*(V-1)) =
      (p+q-1-r*v)*v + m*V^2 - 2*v*V := by
  linear_combination -V*hm - v*hs

theorem length_split (m p q r v V w W : ℤ) :
    ((p+q-1-(r*v+V))*w-(v-m*V)*W) +
      ((r*v+V-r)*w+(v-m*V+m-2)*W) =
        (p+q-1-r)*w+(m-2)*W := by ring

theorem square_defect (m i j v V r : ℤ) :
    let a := m*i
    let b := m*j-1
    let h := m*r+1
    let p := a*r+i
    let q := b*r+j
    let τ := (p+q-1-r*v)*v+m*V^2-2*v*V
    m*(a*q-v-τ) = (a-v)*(h*(b-v)+1)-(v-m*V)^2 := by
  dsimp
  ring

theorem endpoint_a (m a b h v V : ℤ)
    (hm : 0 < m) (hv : v ≤ a)
    (he : m ≤ (a-v)*(h*(b-v)+1)-(v-m*V)^2) : v < a := by
  rcases lt_or_eq_of_le hv with hlt|ht
  · exact hlt
  · subst v
    nlinarith [sq_nonneg (a-m*V)]

theorem endpoint_b (m i j V : ℤ) (hm : 3 ≤ m)
    (hij : i-j+2 < m) (hV : V ≤ j-1) :
    m*i-(m*j-1)-(m*j-1-m*V)^2 < 0 := by
  have h : m-1 ≤ m*j-1-m*V := by nlinarith
  have hsq := mul_self_le_mul_self (by omega : 0 ≤ m-1) h
  nlinarith [mul_neg_of_pos_of_neg (show 0 < m by omega)
    (show i-j-m+2 < 0 by omega)]

theorem action_derivative {F : Type*} [Field F]
    (X Y G L U W P Q A B c J : F)
    (hx : X = G*U) (hy : Y = G*W)
    (ha : c*A = P+c*L*U) (hb : c*B = Q+c*L*W)
    (hj : J = X*B-Y*A) :
    c*J = G*(Q*U-P*W) := by
  rw [hj,hx,hy]
  linear_combination G*U*hb - G*W*ha

theorem transition_factor (k m n d : ℤ) (hm : m=d*n+2) :
    k + m - 2 - k - d*n = 0 := by omega

end Affine


section Path

theorem pass_multiple {T L k u D : ℕ} (hT : 0 < T) (g : L.Coprime k)
    (hu : T ∣ u) (hd : T ∣ D) (hv : L*u ∣ k*D) :
    T*L ∣ D := by
  have h1 : T*L ∣ k*D := by
    rw [mul_comm T L]
    exact dvd_trans (Nat.mul_dvd_mul_left L hu) hv
  obtain ⟨v,hv'⟩ := hd
  rw [hv'] at h1 ⊢
  rw [mul_left_comm k T v] at h1
  exact Nat.mul_dvd_mul_left T
    (g.dvd_of_dvd_mul_left (Nat.dvd_of_mul_dvd_mul_left hT h1))

inductive Chosen (dc D : ℕ) : ℕ → ℕ → Prop
  | root {P : ℕ} (hP : dc ∣ P) : Chosen dc D 1 P
  | fixed {t P Q W : ℕ} (prior : Chosen dc D t P)
      (step : P = Q + W) (mass : dc*t ∣ W) : Chosen dc D t Q
  | grow {t P L k u M J : ℕ} (prior : Chosen dc D t P)
      (hL : 0 < L) (cop : L.Coprime k) (step : P = u+k*M)
      (hm : dc*t ∣ M) (hj : dc*t ∣ J)
      (image : L*u ∣ k*D) (child : L*u ∣ k*J) :
        Chosen dc D (t*L) (L*u+k*J)

theorem chosen_path {dc D t P : ℕ} (h0 : 0 < dc) (h : Chosen dc D t P) :
    0 < t ∧ dc*t ∣ P ∧ dc*t ∣ Nat.lcm dc D := by
  induction h with
  | root hp => exact ⟨by decide, by simpa using hp, by simpa using Nat.dvd_lcm_left dc D⟩
  | fixed prior step mass ih =>
    exact ⟨ih.1, (Nat.dvd_add_iff_left mass).mpr (step ▸ ih.2.1), ih.2.2⟩
  | @grow t P L k u M J prior hl cop step hm hj image child ih =>
    have ht := Nat.mul_pos h0 ih.1
    have hu : dc*t ∣ u :=
      (Nat.dvd_add_iff_left (dvd_mul_of_dvd_right hm k)).mpr (step ▸ ih.2.1)
    have hJ := pass_multiple ht cop hu hj child
    have hi : L*u ∣ k * Nat.lcm dc D :=
      dvd_trans image (Nat.mul_dvd_mul_left k (Nat.dvd_lcm_right dc D))
    rw [← mul_assoc dc t L]
    refine ⟨Nat.mul_pos ih.1 hl, dvd_add ?_ (dvd_mul_of_dvd_right hJ k),
      pass_multiple ht cop hu ih.2.2 hi⟩
    rw [mul_comm (dc*t) L]
    exact Nat.mul_dvd_mul_left L hu

theorem path_upper {dc D t P : ℕ} (h0 : 0 < dc) (h : Chosen dc D t P) :
    t ∣ D / Nat.gcd dc D := by
  have h1 := (chosen_path h0 h).2.2
  apply (Nat.dvd_div_iff_mul_dvd (Nat.gcd_dvd_right dc D)).mpr
  apply Nat.dvd_of_mul_dvd_mul_left h0
  rw [mul_left_comm dc (Nat.gcd dc D) t, ← Nat.gcd_mul_lcm dc D]
  exact Nat.mul_dvd_mul_left _ h1

theorem path_lower {T R B Q : ℕ} (h2 : R*Q ∣ R*(T*B)) (hr : 0 < R) (hcop : Q.Coprime B) :
    Q ∣ T := by
  exact hcop.dvd_of_dvd_mul_right (Nat.dvd_of_mul_dvd_mul_left hr h2)

theorem path_sandwich {dc D t P F : ℕ} (h0 : 0 < dc) (h : Chosen dc D t P)
    (hfd : dc ∣ F*D) : dc*t ∣ F*D :=
  dvd_trans (chosen_path h0 h).2.2 (Nat.lcm_dvd hfd (dvd_mul_left _ _))

theorem path_recovers_min {dc D t P B : ℕ} (h0 : 0 < dc) (h : Chosen dc D t P)
    (h1 : dc ∣ B) (hd : D ∣ B) (h2 : B ∣ dc*t) : B = dc*t :=
  Nat.dvd_antisymm h2 (dvd_trans (chosen_path h0 h).2.2 (Nat.lcm_dvd h1 hd))

end Path


section DerivativeObstruction
open Polynomial
variable {F : Type*} [Field F] [CharZero F]

theorem euler_coefficient (Q : F[X]) (n : ℕ) :
    (derivative Q * X).coeff n = Q.coeff n * (n : F) := by
  cases n with
  | zero => simp
  | succ n => rw [coeff_mul_X, coeff_derivative, Nat.cast_succ]

theorem leading_obstruction (Q : F[X]) (n b : ℕ) :
    (derivative (derivative Q) * X - C ((n:F) + b) * derivative Q).coeff n =
      -(Q.coeff (n+1) * ((n:F)+1) * (b:F)) := by
  rw [coeff_sub, euler_coefficient, coeff_C_mul, coeff_derivative]
  ring

theorem euler_degree (Q : F[X]) :
    (derivative Q * X).natDegree ≤ Q.natDegree := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro n hn
  rw [euler_coefficient, coeff_eq_zero_of_natDegree_lt hn, zero_mul]

theorem no_euler_divisor (Q : F[X]) (n b : ℕ)
    (hn : Q.natDegree = n+1) (hb : 0 < b) :
    ¬ Q ∣ (derivative (derivative Q) * X - C ((n:F)+b) * derivative Q) := by
  have hQ : Q ≠ 0 := by
    intro hz
    subst Q
    simp at hn
  have hl : Q.coeff (n+1) ≠ 0 := by
    rw [← hn]
    exact leadingCoeff_ne_zero.mpr hQ
  have hne : derivative (derivative Q) * X - C ((n:F)+b) * derivative Q ≠ 0 := by
    intro h
    have hc := leading_obstruction Q n b
    rw [h, coeff_zero] at hc
    have hp : (b : F) ≠ 0 := by exact_mod_cast hb.ne'
    have hp' : (n:F)+1 ≠ 0 := by exact_mod_cast (Nat.succ_ne_zero n)
    exact (neg_ne_zero.mpr (mul_ne_zero (mul_ne_zero hl hp') hp)) hc.symm
  intro hd
  have h₁ := natDegree_le_of_dvd hd hne
  have h₂ := h₁.trans (natDegree_sub_le _ _)
  have h₃ := euler_degree (derivative Q)
  have h₄ := natDegree_mul_le (p:=C ((n:F)+b)) (q:=derivative Q)
  have h₅ := natDegree_derivative_le Q
  rw [natDegree_C] at h₄
  omega

end DerivativeObstruction


section Jets
variable {F : Type*} [Field F]

theorem eliminate_l (A B A₁ B₁ C D p q : F) :
    let V := q*B*C-p*A*D
    let W := A₁*D-B₁*C
    let Δ := q*A₁*B-p*A*B₁
    Δ*C = A₁*V+p*A*W ∧ Δ*D = B₁*V+q*B*W := by
  dsimp
  constructor <;> ring

theorem first_shift (A B A₁ B₁ C D c d s Z : F)
    (hx : C+Z*A₁ = c*s*A) (hy : D+Z*B₁ = d*s*B) :
    A₁*D-B₁*C = s*(d*A₁*B-c*B₁*A) := by
  linear_combination A₁*hy-B₁*hx

theorem forced_coefficient (a b i j u v f : F) (h : a*j-b*i = i) :
    a*u*(j*f*v) - b*v*(i*f*u) = i*u*v*f := by
  linear_combination u*v*f*h

theorem forced_uniqueness (c d X Y : F)
    (h : ∀ a : F, X+a*Y ≠ 0) (hc : Y = c-d) : c = d := by
  by_contra hne
  have hy := (show Y ≠ 0 from hc.symm ▸ sub_ne_zero.mpr hne)
  have hx := h (-X/Y)
  rw [div_mul_cancel₀ _ hy, add_neg_cancel] at hx
  exact hx rfl

theorem shift_linear (A B A₁ B₁ C D c d p q y Z b : F)
    (hn : q*c-p*d = 1)
    (hx : A₁*Z+p*A*b = y*A*c-C) (hy : B₁*Z+q*B*b = y*B*d-D) :
    let Δ := q*A₁*B-p*A*B₁
    Δ*Z = y*A*B-(q*B*C-p*A*D) ∧
    Δ*b = y*(d*A₁*B-c*B₁*A)-(A₁*D-B₁*C) := by
  dsimp
  constructor
  · linear_combination q*B*hx-p*A*hy+y*A*B*hn
  · linear_combination A₁*hy-B₁*hx

theorem zero_second_locus (A₁ B₁ U V Z : F)
    (ha : U = A₁*Z) (hb : V = B₁*Z) : A₁*V-B₁*U = 0 := by
  rw [ha,hb]
  ring

theorem complete_at_root (c p b U : F)
    (h : 2*p*U=(p-1)*c^2) :
    p*(p*(p-1)*b^2 - 2*(p-1)*c*b+2*U) = (p-1)*(p*b-c)^2 := by
  linear_combination h

theorem second_at_root (q p c d V : F) (h : q*c-p*d = 1)
    (hz : q*(q-1)*c^2 - 2*p*(q-1)*d*c + 2*p^2*V = 0) :
    2*p^2*q*V = (q-1)*p^2*d^2-(q-1) := by
  linear_combination q*hz-(q-1)*(q*c-p*d+1)*h

end Jets


section ThirdOrder
variable {F : Type*} [Field F]

theorem infinite_residual (a b p q i : F) (h : a*q-b*p=i) :
    a*(b*p^2*(q-b)-i^2*(q-1))-b*a*p*q*(p-a) =
      a*(a-i)*i*q := by
  linear_combination a*(b*p-i)*h

theorem infinite_simplify (a b p q i : F) (h : a*q-b*p=i) :
    a*b*p-a*i*(q-1) = a*(a-i)*q := by
  linear_combination -a*h

theorem common_linear_term (A B A₁ B₁ p q c d : F)
    (h : q*c-p*d=1) :
    p*(A₁*B*d - B₁*A*c) = c*(q*A₁*B-p*A*B₁)-A₁*B := by
  linear_combination -A₁*B*h

theorem trace_coefficient (y b d e : F) :
    y*e+b*d+d*b+e*y = 2*(y*e+b*d) := by ring

theorem trace_secant (n p q b c d e D E : F)
    (hd : n*d+D = 0) (he : n*e+E = 0)
    (ht : n*(p*e+b*d)+(q*E+c*D)=0) :
    n*((q-p)*e+(c-b)*d)=0 := by
  linear_combination q*he+c*hd-ht

theorem secant_slope (x y A B t u v n : F)
    (hx : x = A*(t-u)) (hy : y = B*(t-v)) (hz : n*x+y=0) :
    x*(B+n*A)=A*B*(v-u) := by
  linear_combination B*hx - A*hy + A*hz

theorem secant_height (x y L M a b c n : F)
    (hx : a-c=L*x) (hy : b-c=M*y) (hz : n*x+y=0) :
    a-b=(L+n*M)*x := by
  linear_combination hx-hy-M*hz

theorem secant_identity (x A B L M n a b u v : F)
    (hx : x*(B+n*A)=A*B*(v-u))
    (ha : a-b=(L+n*M)*x) :
    (a-b)*(B+n*A)=A*B*(v-u)*(L+n*M) := by
  linear_combination (L+n*M)*hx+(B+n*A)*ha

theorem adjacent_rigidity (u v b h : F) (hb : b ≠ 0)
    (hh : h ≠ 0) (hz : (v-u)*b*h=0) : v=u := by
  exact sub_eq_zero.mp ((mul_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right hh)).resolve_right hb)

end ThirdOrder


section Support
theorem double_budget (E i D s : ℕ) (he : 2*E=D+1)
    (hi : i < 2*(E-1)) (hs : s ≤ 2*i+1) :
    s+3 ≤ 2*D ∧ 2*i+4 ≤ 2*D := by omega

theorem small_index_window (e u : ℤ) (he : 4 ≤ e) (hu : e ≤ u) :
    4*e-5 < u*(u-1) := by
  nlinarith [mul_nonneg (show 0 ≤ u-e by omega) (show 0 ≤ u+e-1 by omega),
    mul_nonneg (show 0 ≤ e-4 by omega) (show 0 ≤ e-1 by omega)]

theorem three_transitive_window (n u : ℤ) (hn : 9 ≤ n) (hu : n-2 ≤ u) :
    n*(n-1) ≤ 2*u*(u-1) := by
  nlinarith [mul_nonneg (show 0 ≤ u-n+2 by omega) (show 0 ≤ u+n-3 by omega),
    mul_nonneg (show 0 ≤ n-9 by omega) (show 0 ≤ n by omega)]

theorem support_moments (n : ℤ) (hn : 9 ≤ n) :
    (10-n)*(n-2)<12 := by
  nlinarith [mul_nonneg (show 0 ≤ n-9 by omega) (show 0 ≤ n-3 by omega)]

theorem no_avoiding (j : ℤ) (h : 1 ≤ j) (h' : j ≤ 3) :
    j*(j-1) ≤ 3*(j-1) := by nlinarith

theorem kernel_averaging (m s : ℕ) (hs : 0 < s)
    (he : s*m ≤ 3*(s*s)) : m ≤ 3*s := by
  apply Nat.le_of_mul_le_mul_left _ hs
  calc
    s*m ≤ 3*(s*s) := he
    _ = s*(3*s) := by ring

theorem kernel_collapse (n k m s : ℕ)
    (hn : 9 ≤ n) (hk : n*k < m) (hs : s ≤ 3*k) (ha : m ≤ 3*s) : False := by
  have := Nat.mul_le_mul_right k hn
  omega

theorem auxiliary_width (n k : ℕ) (hn : 9 ≤ n) (h : 2*k+1 < n) :
    2*max 5 (k+1) ≤ n+1 := by omega

theorem commutator_support {X : Type*} (a b : Equiv.Perm X) (x : X)
    (h : (a*b*a⁻¹*b⁻¹) x ≠ x) :
    (a x ≠ x ∧ b x ≠ x) ∨
    (a (a⁻¹ x) ≠ a⁻¹ x ∧ b (a⁻¹ x) ≠ a⁻¹ x) ∨
    (a (b⁻¹ x) ≠ b⁻¹ x ∧ b (b⁻¹ x) ≠ b⁻¹ x) := by
  simp only [Equiv.Perm.mul_apply] at h
  by_cases hb : b x = x
  · have hb' : b⁻¹ x = x := by
      apply b.injective
      simp [hb]
    have ht : b (a⁻¹ x) ≠ a⁻¹ x := by
      intro he
      exact h (by rw [hb',he]; simp)
    refine Or.inr (Or.inl ⟨?_,ht⟩)
    intro hf
    have he : x = a⁻¹ x := by simpa using hf
    exact ht (by rw [← he]; exact hb)
  · by_cases ha : a x = x
    · have ht : a (b⁻¹ x) ≠ b⁻¹ x := by
        intro he
        have he' : a⁻¹ (b⁻¹ x) = b⁻¹ x := by
          apply a.injective
          rw [he]
          simp
        exact h (by rw [he']; simp [ha])
      refine Or.inr (Or.inr ⟨ht,?_⟩)
      intro hf
      have he : x = b⁻¹ x := by simpa using hf
      exact ht (by rw [← he]; exact ha)
    · exact Or.inl ⟨ha,hb⟩

end Support


section Numerical
theorem dyadic_step (k : ℕ) (hk : 15 ≤ k) :
    1600*(k+25) < 2^(k+1) := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ k _ ih =>
    rw [pow_succ]
    omega

theorem exponential_cutoff (r k : ℕ) (hr : 2^k ≤ r) (hu : r < 2^(k+1)) (hk : 15 ≤ k) :
    1600*(k+25) < 2*r+1 ∧ 1 + 3000000*3*(r+1) < 2^(k+25) := by
  have h := dyadic_step k hk
  rw [pow_succ] at hu h
  rw [pow_add]
  norm_num
  omega

theorem frobenius_separation (d : ℤ) (h : 0 < d) (hb : d ≤ 12) :
    d*(d-1) < 136 ∧ 138*(2*d-1) ≤ 3174 := by
  constructor
  · nlinarith [mul_nonneg h.le (show 0 ≤ 12-d by omega)]
  · omega

theorem primitive_degree (K j l S H u t v : ℕ)
    (h : H = j+l+u) (hs : 1 ≤ S) (hc : H ≤ K)
    (hf : t+S = u) (hv : v=t+(K-H)) :
    v < K-j-l := by omega

theorem power_reduce (l t h p q a b e : ℤ) (he : e=l*t-h*p) :
    (l*(a*q-b*p))*t - (h*(a*q-b*p))*p = (a*q-b*p)*e := by
  rw [he]
  ring

theorem branch_count (s t u : ℤ) (ht : 2 ≤ t)
    (hs : 1 ≤ s) (hu : 2 ≤ u) :
    3 ≤ s+u*(t-1) := by
  nlinarith [mul_nonneg (show 0 ≤ u-2 by omega) (show 0 ≤ t-2 by omega)]

end Numerical


section Genus

theorem cover_genus (g h R k b m n t E I : ℤ)
    (hy : 2*g=1-n+t*(E-1)) (hz : 2*h=2-b-m+I)
    (hm : m=k*n) (hi : I=k*t*(E-1)+R) :
    2*h=2+2*k*(g-1)+(k-b)+R := by
  linear_combination hz-k*hy-hm+hi

theorem monotone_genus (g h R k b : ℤ)
    (he : 2*h=2+2*k*(g-1)+(k-b)+R) (hg : 1 ≤ g)
    (hr : 0 ≤ R) (hk : 1 ≤ k) (hb : b ≤ k) : g ≤ h := by
  nlinarith [mul_nonneg (show 0 ≤ k-1 by omega) (show 0 ≤ g-1 by omega)]

theorem split_depth (d D f F w : ℤ)
    (h : f-F=w*(D-d)) (h1 : d < D) (h2 : 2 ≤ w)
    (h3 : 1 ≤ F) (h4 : f ≤ d) : 3 ≤ f ∧ 4 ≤ D := by
  have : 2 ≤ w*(D-d) := by
    nlinarith [mul_nonneg (show 0 ≤ w-2 by omega) (show 0 ≤ D-d-1 by omega)]
  omega

theorem split_size (f d t : ℤ) (hf : 3 ≤ f) (hd : f ≤ d) (ht : 4 ≤ t) :
    15 ≤ f+t*d := by
  nlinarith [mul_nonneg (show 0 ≤ d-3 by omega) (show 0 ≤ t-4 by omega)]

theorem rank_nonneg (dimension fixed domain kernel image : ℕ)
    (h₁ : image + fixed = dimension)
    (h₂ : dimension ≤ kernel + fixed)
    (h₃ : image + kernel = domain) :
    2*(dimension-fixed) ≤ domain := by omega

theorem pair_excess (n E t M v h : ℤ) :
    2*(2-2*M+(M-v))+t*((n-E)*(E-1)*2+E*(E-1)-2*h)
      -2*(1-n+t*(E-1)) =
    2*(1-M-v+n)+t*((E-1)*(2*n-E-2)-2*h) := by ring

theorem pair_lower (n : ℤ) (hn : 13 ≤ n) :
    4*n < 4-2*n^2+4*n+(n+1)*(3*n-9) := by
  nlinarith [mul_nonneg (show 0 ≤ n-13 by omega) (show 0 ≤ n by omega)]

theorem last_window (n : ℤ) (hn : 15 ≤ n) :
    12*(n-3) < 24+(n-1)*(n-6) := by
  nlinarith [mul_nonneg (show 0 ≤ n-15 by omega) (show 0 ≤ n-4 by omega)]

theorem strict_boundary (n E t g : ℤ)
    (ht : 4 ≤ t) (he : 5 ≤ E) (hs : (t+1)*E ≤ 2*n)
    (hy : 2*g = 1-n+t*(E-1)) : 2*g < n-3 := by
  linarith

theorem edge_parameters (E t : ℤ) (ht : 4 ≤ t) (he : 5 ≤ E)
    (hx : t ≠ 4 ∨ E ≠ 5) : 10*E ≤ 3*t*(E-1) := by
  rcases hx with ht'|he'
  · nlinarith [mul_nonneg (show 0 ≤ t-5 by omega) (show 0 ≤ E-1 by omega)]
  · have hE : 6 ≤ E := by omega
    nlinarith [mul_nonneg (show 0 ≤ t-4 by omega) (show 0 ≤ E-1 by omega)]

end Genus


section PointSets
variable {X : Type*}

theorem label_well_defined (G : Type*) (x : X) (act : G → X → X)
    (lab : G → ℕ → ℕ) (i : ℕ)
    (hfix : ∀ g, act g x = x → lab g i = i)
    (inv : ∀ g h : G, act g x = act h x →
      ∃ k, act k x = x ∧ lab h i = lab g (lab k i)) :
    ∀ g h : G, act g x = act h x → lab g i = lab h i := by
  intro g h hs
  obtain ⟨k,hk,he⟩ := inv g h hs
  rw [he,hfix k hk]

theorem label_unique {G I : Type*} (x : X) (act : G → X → X)
    (lab : G → I → I) (trans : ∀ y, ∃ g, act g x = y)
    (unique : ∀ i j, (∀ g, act g x = x → lab g i = i) →
      (∀ g, act g x = x → lab g j = j) → i = j)
    (f h : X → I)
    (hf : ∀ g y, f (act g y) = lab g (f y))
    (hh : ∀ g y, h (act g y) = lab g (h y)) : f = h := by
  have he : f x = h x := by
    apply unique
    · intro g hg
      rw [← hf,hg]
    · intro g hg
      rw [← hh,hg]
  funext y
  obtain ⟨g,hg⟩ := trans y
  rw [← hg,hf,hh,he]

theorem conjugate_bound (a b : Equiv.Perm X)
    (h : ∀ x : X, (a*b*a⁻¹*b⁻¹) x ≠ x) (x : X) :
    a x ≠ x ∨ a (b⁻¹ x) ≠ b⁻¹ x := by
  by_cases ha : a x = x
  · refine Or.inr ?_
    intro he
    have ht : a⁻¹ (b⁻¹ x) = b⁻¹ x := by
      apply a.injective
      rw [he]
      simp
    apply h x
    simp only [Equiv.Perm.mul_apply]
    rw [ht]
    simp [ha]
  · exact Or.inl ha

theorem two_image_bound [Fintype X] (a b : Equiv.Perm X)
    (h : ∀ x : X, (a*b*a⁻¹*b⁻¹) x ≠ x) (U : Finset X)
    (hu : ∀ x, a x ≠ x → x ∈ U) :
    Fintype.card X ≤ 2*U.card := by
  classical
  have hs : (univ : Finset X) ⊆ U ∪ U.image b := by
    intro x _
    rcases conjugate_bound a b h x with hl|hr
    · exact mem_union_left _ (hu x hl)
    · apply mem_union_right
      exact mem_image.mpr ⟨b⁻¹ x,hu _ hr,by simp⟩
  have h1 := Finset.card_le_card hs
  rw [card_univ] at h1
  have h2 := card_union_le U (U.image b)
  have h3 : (U.image b).card ≤ U.card := card_image_le
  omega

theorem factorial_bound_aux (k l : ℕ) (hk : k < l) (hl : 5 ≤ l) :
    2*k.factorial < l.factorial := by
  cases l with
  | zero => omega
  | succ n =>
    rw [Nat.factorial_succ]
    have hm := Nat.factorial_le (show k ≤ n by omega)
    have hp := Nat.factorial_pos n
    nlinarith [Nat.mul_le_mul_right n.factorial hl]

end PointSets

#print axioms union_length
#print axioms length_split
#print axioms square_defect
#print axioms endpoint_a
#print axioms endpoint_b
#print axioms action_derivative
#print axioms transition_factor
#print axioms pass_multiple
#print axioms chosen_path
#print axioms path_upper
#print axioms path_lower
#print axioms path_sandwich
#print axioms path_recovers_min
#print axioms euler_coefficient
#print axioms leading_obstruction
#print axioms euler_degree
#print axioms no_euler_divisor
#print axioms eliminate_l
#print axioms first_shift
#print axioms forced_coefficient
#print axioms forced_uniqueness
#print axioms shift_linear
#print axioms zero_second_locus
#print axioms complete_at_root
#print axioms second_at_root
#print axioms infinite_residual
#print axioms infinite_simplify
#print axioms common_linear_term
#print axioms trace_coefficient
#print axioms trace_secant
#print axioms secant_slope
#print axioms secant_height
#print axioms secant_identity
#print axioms adjacent_rigidity
#print axioms double_budget
#print axioms small_index_window
#print axioms three_transitive_window
#print axioms support_moments
#print axioms no_avoiding
#print axioms kernel_averaging
#print axioms kernel_collapse
#print axioms auxiliary_width
#print axioms commutator_support
#print axioms dyadic_step
#print axioms exponential_cutoff
#print axioms frobenius_separation
#print axioms primitive_degree
#print axioms power_reduce
#print axioms branch_count
#print axioms cover_genus
#print axioms monotone_genus
#print axioms split_depth
#print axioms split_size
#print axioms rank_nonneg
#print axioms pair_excess
#print axioms pair_lower
#print axioms last_window
#print axioms strict_boundary
#print axioms edge_parameters
#print axioms label_well_defined
#print axioms label_unique
#print axioms conjugate_bound
#print axioms two_image_bound
#print axioms factorial_bound_aux

end FarOrbits
