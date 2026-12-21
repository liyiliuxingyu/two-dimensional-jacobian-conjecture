import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Finset
namespace Layers

section DoubleAxes

theorem layer_equality (r P Q k : ℤ) :
    r*(P+k*(r*P-Q))-(Q+k*r*(r*P-Q)) = r*P-Q := by ring

theorem consecutive_layers (r R P Q k : ℤ) :
    R*(P+k*(r*P-Q))-(Q+k*r*(r*P-Q))-(r*P-Q) =
    (R-r)*(P+k*(r*P-Q)) := by ring

theorem one_step_unimodular (k r : ℤ) :
    (1+k*r)*(1-k*r) - (-k)*(k*r^2) = 1 := by ring

theorem double_axis_degree (r P Q D i : ℕ) (h : Q + D = r*P) :
    Q+D+r*D*i = r*(P+D*i) := by rw [h]; ring

theorem projection_correction (M P g : ℚ) (hg : 0 < g) (hp : 1 < P) :
    1 + (M-1)*(M-2*P)/(g*P*(P-1)) =
    1 - 2*(M-1)/(g*P) + (M-1)*(M-2)/(g*P*(P-1)) := by
  have : 0 < P-1 := by linarith
  have : 0 < P := by linarith
  field_simp
  ring

theorem sigma_increment (P Q k D : ℚ) (hp : 0 < P) (hq : 0 < Q)
    (hd : 0 < D) (h : Q = P+k*D) :
    (1/P - 1/Q)/D = k/(P*Q) := by
  field_simp
  linarith

theorem sigma_step (P Q D E : ℚ) :
    (D-E)*(1-Q)+E*(1-Q)-D*(1-P) = D*(P-Q) := by ring

theorem scalar_rearrangement (M P c σ : ℚ) (hp : 1 < P) :
    (M-1)*((M-2)*c-M*σ) - (M-1)*(M-2*P)/(P*(P-1))*(P-1)^2 =
    (M-1)*((c-σ-(P-1)/P)*M+2*(P-1)-2*c) := by
  have : 0 < P-1 := by linarith
  have : 0 < P := by linarith
  field_simp
  ring

theorem pair_probabilities (q t : ℚ) (h : 1 < q*t) :
    (t-1)/(q*t-1)+(q-1)*(t/(q*t-1)) = 1 := by
  have hp : 0 < q*t-1 := by linarith
  rw [← mul_div_assoc, ← add_div, div_eq_iff hp.ne']
  ring

theorem pair_overlap (a r u v U V g : ℚ) (ha : 0 < a) (h : 1 < r) :
    (u*U/(r-1)+(g-1)*v*V/r)/(a*r) =
    u*U/(a*r*(r-1))+(g-1)*v*V/(a*r^2) := by
  have : 0 < r-1 := by linarith
  have : 0 < r := by linarith
  field_simp

theorem centered_product {ι : Type*} (s : Finset ι) (x y : ι → ℚ)
    (c : ℚ) (hx : ∑ i ∈ s, x i = 1) (hy : ∑ i ∈ s, y i = 1)
    (hc : (s.card : ℚ) * c = 1) :
    ∑ i ∈ s, (x i - c)*(y i - c) = (∑ i ∈ s, x i*y i) - c := by
  simp_rw [sub_mul, mul_sub, sum_sub_distrib]
  rw [← sum_mul, ← mul_sum, hx, hy, sum_const, nsmul_eq_mul, ← mul_assoc, hc]
  ring

end DoubleAxes

section IntegerTest

/-- Integer quotient form of the two divisibilities in (457). -/
def Works (e r n m : ℤ) : Prop :=
  0 < m ∧ ∃ z k : ℤ, (z = r ∨ z = n) ∧ 0 < k ∧ e*z = k*(m*(r+n)-1)

theorem multiplier_lt (s z k m e : ℤ)
    (hz : z + 2 ≤ s) (hs : 2 ≤ s) (hk : 0 < k) (hm : 0 < m) (he : 0 < e)
    (eq : e*z = k*(m*s-1)) : k < e := by
  have ha : k*(s-1) ≤ k*(m*s-1) := by
    apply mul_le_mul_of_nonneg_left _ hk.le
    nlinarith
  have hb : e*z < e*(s-1) := by nlinarith
  by_contra! h
  have hc : e*(s-1) ≤ k*(s-1) :=
    mul_le_mul_of_nonneg_right h (by omega)
  omega

theorem interval_multiple (u s j : ℤ) (hs : 0 < s) (hu : -s < u)
    (hv : u < s) (h : u = s*j) : u = 0 := by
  rcases lt_trichotomy j 0 with hj|hj|hj
  · nlinarith
  · simp [h, hj]
  · nlinarith

theorem no_equal_index (s z k m e : ℤ) (hs : 0 < s)
    (hk : 0 < k) (hb : k < e) (h : e*z = k*(m*s-1)) : e ≠ s := by
  rintro rfl
  have hx : k = e*(k*m-z) := by nlinarith
  have hz := interval_multiple k e (k*m-z) hs (by omega) hb hx
  omega

theorem unique_same_side (s z k l m p e : ℤ)
    (hs : 0 < s) (he : e ≤ s) (hk : 0 < k) (hl : 0 < l)
    (hke : k < e) (hle : l < e)
    (h : e*z = k*(m*s-1)) (g : e*z = l*(p*s-1)) : m = p := by
  have hx : k-l = s*(k*m-l*p) := by nlinarith
  have hn := interval_multiple (k-l) s (k*m-l*p) hs (by omega) (by omega) hx
  have hh : l = k := by omega
  subst l
  have eq : k * (m*s-1) = k * (p*s-1) := h.symm.trans g
  have heq := mul_left_cancel₀ hk.ne' eq
  exact mul_right_cancel₀ hs.ne' (sub_left_inj.mp heq)

theorem unique_opposite (s z w k l m p e : ℤ)
    (hs : 0 < s) (he : e < s) (hk : 0 < k) (hl : 0 < l)
    (hke : k < e) (hle : l < e) (hm : 0 < m) (hp : 0 < p)
    (hw : z+w = s) (h : e*z = k*(m*s-1)) (g : e*w = l*(p*s-1)) :
    m = p := by
  have hx : k+l-s = s*(k*m+l*p-e-1) := by
    linear_combination h + g - e*hw
  have hn := interval_multiple (k+l-s) s (k*m+l*p-e-1) hs (by omega) (by omega) hx
  have ht : k*m+l*p-e-1 = 0 := (mul_eq_zero.mp (hx.symm.trans hn)).resolve_left hs.ne'
  have hu : k ≤ k*m := by nlinarith
  have hv : l ≤ l*p := by nlinarith
  have ha : k*m = k*1 := by omega
  have hb : l*p = l*1 := by omega
  exact (mul_left_cancel₀ hk.ne' ha).trans (mul_left_cancel₀ hl.ne' hb).symm

theorem unique_parameter_degree {r n e m p : ℤ}
    (hr : 2 ≤ r) (hn : r < n) (he : 0 < e) (hs : e ≤ r+n)
    (ha : Works e r n m) (hb : Works e r n p) : m = p := by
  obtain ⟨hm, z, k, hz, hk, h⟩ := ha
  obtain ⟨hp, w, l, hw, hl, g⟩ := hb
  have hke := multiplier_lt (r+n) z k m e (by omega) (by omega) hk hm he h
  have hle := multiplier_lt (r+n) w l p e (by omega) (by omega) hl hp he g
  have hh := no_equal_index (r+n) z k m e (by omega) hk hke h
  by_cases ha : z = w
  · subst w
    exact unique_same_side (r+n) z k l m p e (by omega) hs hk hl hke hle h g
  · exact unique_opposite (r+n) z w k l m p e (by omega) (by omega) hk hl
        hke hle hm hp (by omega) h g

theorem distinct_indices_six : Works 6 2 3 1 ∧ Works 6 2 3 2 := by
  constructor
  · exact ⟨by decide, 2, 3, Or.inl rfl, by decide, by decide⟩
  · exact ⟨by decide, 3, 2, Or.inr rfl, by decide, by decide⟩

theorem whole_fibre (D m k : ℤ) (hk : D = m*k) (ht : D-1 = k*(m-1)) :
    D = m ∧ k = 1 := by
  have : k = 1 := by nlinarith
  exact ⟨by rw [hk, this, mul_one], this⟩

end IntegerTest

section AuxiliarySurfaces

theorem genus_equation (β ϕ d E g : ℤ)
    (h : 2*β*g = 2*β-ϕ-d+E) :
    E-d+ϕ = 2*(ϕ-β)+2*β*g := by linarith

theorem node_total (J W b rest c : ℤ) (h : c = J-rest)
    (h' : b = W + rest) : c+b = J+W := by omega

theorem cost_identity (J g g₀ T S total : ℤ) (h : total = J+T) :
    total - (g₀ + S) - (J-g) = g-g₀ + (T-S) := by omega

theorem two_losses (g g₀ W d₁ d₂ : ℤ)
    (hg : g₀ ≤ W) (h₁ : 2*d₁ ≤ W) (h₂ : 2*d₂ ≤ W) :
    g ≤ g-g₀ + (W-d₁)+(W-d₂) := by omega

theorem zero_character (a c j f W μ J e : ℤ)
    (h : a*j = 1+c*f) (h₀ : f*J = W+j*μ) (he : e = a*J - c*μ) :
    f*e = μ+a*W ∧ j*e = J+c*W := by
  subst e
  constructor
  · linear_combination a*h₀ + μ*h
  · linear_combination J*h + c*h₀

theorem genus_from_cycles (g g₀ loss ν u : ℤ)
    (h : 2*ν-2*u = g+g₀-loss) :
    g-g₀+loss = 2*(g-ν+u) := by omega

theorem two_projections (g g₀ loss ν u J : ℤ)
    (h : 2*ν-2*u = g+g₀-loss) :
    2*J-((J-g)+(J-g₀)+loss) = 2*ν-2*u := by omega

theorem components_and_cycles (ϕ β t u L b : ℤ)
    (h : t+u = ϕ-β+β*L) (h' : b = t-ϕ+β) :
    β*L = b+u := by omega

theorem obstruct_forest (a n r β cost : ℤ)
    (ha : 2*n ≤ a) (hn : r ≤ n) (ht : a-n ≤ cost) (hb : 0 < β) :
    0 < cost-r+β := by omega

theorem polynomial_degree (j f m J W : ℤ)
    (h : W = f*J-j*m) : W+j*m = f*J := by omega

theorem differential_order (W J g s t : ℤ) (hw : W = g*s) (hj : J = g*t) :
    (J-W)*s + W*(s-1) = W*(t-1) := by rw [hw, hj]; ring

theorem lower_budget (r n : ℤ) (h : n < r) : n+1 ≤ r := by omega

theorem distinct_double_indices (r R e : ℤ)
    (hr : 1 ≤ r) (hR : r < R) (he : e ≤ 3)
    (h : 2*R = e-1+r) : False := by omega

end AuxiliarySurfaces

section SmoothSource

theorem blowup_gap (a c A S : ℤ) :
    a*(A-a)-S = (a-c)*(A-a-c) + (c*(A-2*c)-(S-c^2)) := by ring

theorem blowup_bound (a c A S : ℤ)
    (hc : c ≤ a) (ha : a+c ≤ A) (hs : S-c^2 ≤ c*(A-2*c)) :
    S ≤ a*(A-a) := by
  have hx := mul_nonneg (sub_nonneg.mpr hc) (show 0 ≤ A-a-c by omega)
  linarith [blowup_gap a c A S]

theorem blowup_equality (a c A S : ℤ)
    (hc : c ≤ a) (ha : a+c ≤ A) (hs : S-c^2 ≤ c*(A-2*c))
    (he : S = a*(A-a)) :
    (a = c ∨ A = a+c) ∧ S-c^2 = c*(A-2*c) := by
  have hx := mul_nonneg (sub_nonneg.mpr hc) (show 0 ≤ A-a-c by omega)
  have ht : (a-c)*(A-a-c) = 0 := by linarith [blowup_gap a c A S]
  constructor
  · rcases mul_eq_zero.mp ht with h | h <;> omega
  · linarith [blowup_gap a c A S]

theorem monomial_blowup (a c : ℤ) : c^2+c*(a-c) = a*c := by ring

theorem exceptional_arithmetic (a b l m e μ r n A : ℚ)
    (hu : 0 < μ)
    (hc : a*μ = m*l*r*n) (hf : μ*(m*(r+n)-1) = e*m^2*r*n)
    (h : (e-1)*a+A = l*(r+n)) (hb : b*m = l) :
    e*a = b*(m*(r+n)-1) ∧ A = a+b ∧ l^2*r*n = a*b*μ := by
  subst l
  have h₁ : e*a = b*(m*(r+n)-1) := by
    apply mul_left_cancel₀ hu.ne'
    linear_combination e*hc - b*hf
  refine ⟨h₁, ?_, ?_⟩
  · linarith
  · linear_combination -b*hc

theorem leading_weight (a b e l r n : ℤ) (h : l*(r+n) = e*a+b) :
    l*r+l*n-a-b = (e-1)*a := by linarith

theorem degree_remainders (x y : ℤ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hs : x+y = 1) :
    (x = 0 ∧ y = 1) ∨ (x = 1 ∧ y = 0) := by omega

theorem next_index_impossible (e a b m d r n h : ℤ)
    (he : e ≤ 5) (ha : 0 < a) (hb : 1 ≤ b) (hm : 1 ≤ m)
    (hs : 5*d ≤ r+n)
    (hg : a ≤ m*d) (hK : e*a = b*(m*(r+h)-1))
    (hδ : 2 ≤ b*m*(h-n)) : False := by
  have h₁ : 5*(m*d) ≤ m*(r+n) := by nlinarith
  have h₂ : 5 ≤ m*(r+n) := by nlinarith
  have h₃ : m*(r+n) ≤ b*(m*(r+n)-1)+1 := by
    nlinarith [mul_nonneg (show 0 ≤ b-1 by omega) (show 0 ≤ m*(r+n)-1 by omega)]
  have h₄ : e*a ≤ 5*a := by nlinarith
  linarith

end SmoothSource

section DifferentialEquation

open Polynomial

variable {K : Type*} [Field K] [CharZero K]

/-- Clearing the denominator of F' - c (P'/P) F = 1. -/
def Special (P F : K[X]) (c : K) : Prop :=
  P * derivative F - C c * (derivative P * F) = P

omit [CharZero K] in
theorem solution_ne_zero {P F : K[X]} {c : K}
    (hp : P ≠ 0) (h : Special P F c) : F ≠ 0 := by
  intro h0
  subst F
  simp [Special] at h
  exact hp h.symm

omit [CharZero K] in
theorem radical_divides {P F G Q R : K[X]} {c : K}
    (hp : P ≠ 0) (hc : c ≠ 0) (ha : P = G*Q) (hb : derivative P = G*R)
    (hr : IsCoprime Q R) (h : Special P F c) : Q ∣ F := by
  have hg : G ≠ 0 := by
    intro he
    exact hp (by rw [ha, he, zero_mul])
  apply hr.dvd_of_dvd_mul_left
  refine ⟨C c⁻¹ * (derivative F-1), ?_⟩
  apply mul_left_cancel₀ hg
  have eq : C c * (derivative P * F) = P * (derivative F-1) := by
    unfold Special at h
    linear_combination -h
  calc
    G * (R*F) = C c⁻¹ * (C c * (derivative P * F)) := by
      rw [← mul_assoc (C c⁻¹) (C c), ← map_mul, inv_mul_cancel₀ hc, map_one, one_mul, hb, mul_assoc]
    _ = G * (Q * (C c⁻¹ * (derivative F-1))) := by rw [eq, ha]; ring

theorem solution_degree {P F G Q R : K[X]} {c : K}
    (hp : P ≠ 0) (hc : c ≠ 0) (ha : P = G*Q) (hb : derivative P = G*R)
    (hr : IsCoprime Q R) (hd : 2 ≤ Q.natDegree) (h : Special P F c) :
    2 ≤ F.natDegree ∧ (F.natDegree : K) = c * (P.natDegree : K) := by
  have hf := solution_ne_zero hp h
  have hm := hd.trans (natDegree_le_of_dvd (show Q ∣ P from ⟨G, by rw [ha, mul_comm]⟩) hp)
  have hn := hd.trans (natDegree_le_of_dvd (radical_divides hp hc ha hb hr h) hf)
  refine ⟨hn, ?_⟩
  let u := P.natDegree+F.natDegree-1
  have h₁ : (P*derivative F).coeff u =
      P.leadingCoeff*(F.leadingCoeff*(F.natDegree : K)) := by
    have hu : u = P.natDegree + (derivative F).natDegree := by
      rw [natDegree_derivative]
      dsimp [u]
      omega
    rw [hu, coeff_mul_degree_add_degree, leadingCoeff_derivative]
  have h₂ : (derivative P*F).coeff u =
      (P.leadingCoeff*(P.natDegree : K))*F.leadingCoeff := by
    have hu : u = (derivative P).natDegree + F.natDegree := by
      rw [natDegree_derivative]
      dsimp [u]
      omega
    rw [hu, coeff_mul_degree_add_degree, leadingCoeff_derivative]
  unfold Special at h
  have hz := congrArg (fun p : K[X] => p.coeff u) h
  change (P * derivative F - C c * (derivative P * F)).coeff u = P.coeff u at hz
  have ht : P.natDegree < u := by dsimp [u]; omega
  rw [coeff_sub, h₁, coeff_C_mul, h₂, coeff_eq_zero_of_natDegree_lt ht] at hz
  apply mul_left_cancel₀ (mul_ne_zero (leadingCoeff_ne_zero.mpr hp)
                                      (leadingCoeff_ne_zero.mpr hf))
  linear_combination hz

omit [CharZero K] in
theorem lowered_solution {P F T : K[X]} {c : K} (d : K)
    (h : Special P F c) (hh : P*derivative T = C c*(derivative P*T)) :
    Special P (F-C d*T) c := by
  unfold Special at *
  rw [map_sub, derivative_C_mul]
  linear_combination h - C d * hh

theorem no_homogeneous_polynomial {P F T G Q R : K[X]} {c : K}
    (hp : P ≠ 0) (hc : c ≠ 0) (ha : P = G*Q) (hb : derivative P = G*R)
    (hr : IsCoprime Q R) (hd : 2 ≤ Q.natDegree) (h : Special P F c)
    (ht : T ≠ 0) (hn : (T.natDegree : K) = c * (P.natDegree : K))
    (hh : P*derivative T = C c*(derivative P*T)) : False := by
  let d := F.leadingCoeff/T.leadingCoeff
  have h₁ := (solution_degree hp hc ha hb hr hd h).2
  have h' := lowered_solution d h hh
  have h₂ := (solution_degree hp hc ha hb hr hd h').2
  have he : T.natDegree = F.natDegree := Nat.cast_injective (hn.trans h₁.symm)
  have he' : (F-C d*T).natDegree = F.natDegree := Nat.cast_injective (h₂.trans h₁.symm)
  have hu := leadingCoeff_ne_zero.mpr (solution_ne_zero hp h')
  apply hu
  rw [← coeff_natDegree, he', coeff_sub, coeff_C_mul, coeff_natDegree, ← he,
      coeff_natDegree]
  exact sub_eq_zero.mpr (div_mul_cancel₀ _ (leadingCoeff_ne_zero.mpr ht)).symm

theorem excluded_perfect_power {P F G Q R Z : K[X]} {c : K} {k q : ℕ}
    (hp : P ≠ 0) (hc : c ≠ 0) (ha : P = G*Q) (hb : derivative P = G*R)
    (hr : IsCoprime Q R) (hd : 2 ≤ Q.natDegree) (h : Special P F c)
    (hz : Z ≠ 0) (hpow : P = Z^(q+1))
    (hres : (↑(k+1 : ℕ) : K) = c * ↑(q+1 : ℕ)) : False := by
  apply no_homogeneous_polynomial hp hc ha hb hr hd h (pow_ne_zero (k+1) hz)
  · rw [hpow, natDegree_pow, natDegree_pow, Nat.cast_mul, Nat.cast_mul, hres, mul_assoc]
  · rw [hpow, derivative_pow, derivative_pow, Nat.add_sub_cancel, Nat.add_sub_cancel,
        hres, map_mul, pow_succ, pow_succ]
    ring

end DifferentialEquation

section FurtherTests

theorem parameter_lt_aux (s z m k e : ℤ) (hs : z+2 ≤ s) (hz : 0 < z)
    (hm : 0 < m) (hk : 0 < k) (h : e*z = k*(m*s-1)) : m < e := by
  have ha : m*z < m*s-1 := by nlinarith
  have hu : 0 ≤ m*s-1 := by nlinarith
  have hb : m*s-1 ≤ k*(m*s-1) := by
    simpa only [one_mul] using mul_le_mul_of_nonneg_right (show 1 ≤ k by omega) hu
  by_contra! hh
  nlinarith

theorem parameter_lt {e r n m : ℤ} (hr : 2 ≤ r) (hn : r < n)
    (h : Works e r n m) : m < e := by
  rcases h with ⟨hm, z, k, hz, hk, h⟩
  exact parameter_lt_aux (r+n) z m k e (by omega) (by omega) hm hk h

theorem prime_factor {e r n m : ℤ} (hr : 2 ≤ r) (hn : r < n)
    (he : 0 < e) (hp : Prime e) (h : Works e r n m) : e ∣ m*(r+n)-1 := by
  rcases h with ⟨hm, z, k, hz, hk, h⟩
  have hke := multiplier_lt (r+n) z k m e (by omega) (by omega) hk hm he h
  have hd : e ∣ k*(m*(r+n)-1) := ⟨z,h.symm⟩
  rcases hp.dvd_or_dvd hd with ha|ha
  · obtain ⟨q,hq⟩ := ha
    have := interval_multiple k e q he (by omega) hke hq
    omega
  · exact ha

theorem unique_parameter_prime {e r n m p : ℤ}
    (hr : 2 ≤ r) (hn : r < n) (he : 0 < e) (hp : Prime e)
    (h : Works e r n m) (g : Works e r n p) : m = p := by
  have hm := parameter_lt hr hn h
  have hq := parameter_lt hr hn g
  obtain ⟨x, hx⟩ := prime_factor hr hn he hp h
  obtain ⟨y, hy⟩ := prime_factor hr hn he hp g
  have ha : m-p = e*(x*p-y*m) := by linear_combination p*hx - m*hy
  have hm₀ := h.1
  have hp₀ := g.1
  have := interval_multiple (m-p) e (x*p-y*m) he (by omega) (by omega) ha
  omega

theorem degree_whole_cost (D v m : ℤ) (hm : 2 ≤ m) (hv : 0 < v) (he : D = m*v) :
    D ≤ 2*(D-v) := by nlinarith

theorem no_two_whole (D x y : ℤ) (hx : D ≤ 2*x) (hy : D ≤ 2*y)
    (h : x+y ≤ D-1) : False := by omega

theorem pole_delay (u h r δ : ℤ)
    (hr : 0 < r) (hh : r < h) (hu : 2 ≤ u)
    (he : u*(δ*r-h) ≥ (u-1)*r) : 2 ≤ δ := by
  by_contra! hx
  have hz : δ*r-h < 0 := by nlinarith
  have hp : 0 ≤ (u-1)*r := by nlinarith
  nlinarith

theorem divisibility_residue {R : Type*} [CommRing R] (A B x y h : R)
    (he : x*A + y*B = 1) :
    y*h*B - (-x*h)*A = h := by linear_combination h*he

theorem tangent_adjustment {R : Type*} [CommRing R] (A B x y h c : R) :
    (x+c*A)*(h*B) - (y+c*B)*(h*A) = x*(h*B)-y*(h*A) := by ring

theorem cubic_tangent (s : ℚ) :
    s*(3*s^2-12) = 3*s^3-12*s := by ring

theorem cubic_fibres (t : ℚ) :
    t^3-3*t-2 = (t-2)*(t+1)^2 ∧ t^3-3*t+2 = (t+2)*(t-1)^2 := by
  constructor <;> ring

theorem mixed_germ_first (t z : ℚ) :
    3*z^2*(3*t^2+3/2*z^3) - 2*t*(9/2*t*z^2) = 9/2*z^5 := by ring

theorem mixed_germ_second (t z : ℚ) :
    (2*t*z)*(6*t^5+9/2*t^2*z^2) - (4*t^3+z^2)*(3*t^3*z+3/2*z^3) =
    -3/2*z^5 := by ring

theorem delayed_residual (x y v w : ℚ)
    (h₁ : 4+x = 0) (h₂ : 5+10*x/3+y = 0)
    (h₃ : 20*x/7+20*y/7+v+10*w/7 = 0) (h₄ : 4*v/3+8*w/3 = 0) :
    x = -4 ∧ y = 25/3 ∧ v = -130/3 ∧ w = 65/3 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end FurtherTests

#print axioms layer_equality
#print axioms consecutive_layers
#print axioms one_step_unimodular
#print axioms double_axis_degree
#print axioms projection_correction
#print axioms sigma_increment
#print axioms sigma_step
#print axioms scalar_rearrangement
#print axioms pair_probabilities
#print axioms pair_overlap
#print axioms centered_product
#print axioms multiplier_lt
#print axioms interval_multiple
#print axioms no_equal_index
#print axioms unique_same_side
#print axioms unique_opposite
#print axioms unique_parameter_degree
#print axioms distinct_indices_six
#print axioms whole_fibre
#print axioms genus_equation
#print axioms node_total
#print axioms cost_identity
#print axioms two_losses
#print axioms zero_character
#print axioms genus_from_cycles
#print axioms two_projections
#print axioms components_and_cycles
#print axioms obstruct_forest
#print axioms polynomial_degree
#print axioms differential_order
#print axioms lower_budget
#print axioms distinct_double_indices
#print axioms blowup_gap
#print axioms blowup_bound
#print axioms blowup_equality
#print axioms monomial_blowup
#print axioms exceptional_arithmetic
#print axioms leading_weight
#print axioms degree_remainders
#print axioms next_index_impossible
#print axioms solution_ne_zero
#print axioms radical_divides
#print axioms solution_degree
#print axioms lowered_solution
#print axioms no_homogeneous_polynomial
#print axioms excluded_perfect_power
#print axioms parameter_lt_aux
#print axioms parameter_lt
#print axioms prime_factor
#print axioms unique_parameter_prime
#print axioms degree_whole_cost
#print axioms no_two_whole
#print axioms pole_delay
#print axioms divisibility_residue
#print axioms tangent_adjustment
#print axioms cubic_tangent
#print axioms cubic_fibres
#print axioms mixed_germ_first
#print axioms mixed_germ_second
#print axioms delayed_residual

end Layers
