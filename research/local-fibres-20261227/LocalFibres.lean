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
import Mathlib.GroupTheory.Commutator.Basic
import Mathlib.Tactic.Abel
import Mathlib.Algebra.Order.BigOperators.Group.Finset
open Finset
namespace LocalFibres

/- Identities for planar slices.  Local windings and the degree formulas
are hypotheses, not formal claims about complex surfaces. -/

theorem active_euler (B A K H beta chi outer inner : ℤ)
    (ho : outer = B - A) (hi : inner = K)
    (hw : outer + inner = beta * chi + H) :
    beta * chi = B - A + K - H := by omega

theorem active_genus (B A K H beta gamma chi phi h : ℤ)
    (hc : beta * chi = B - A + K - H)
    (hg : beta * chi = 2 * beta - 2 * beta * gamma - phi - h) :
    2 * beta * gamma = 2 * beta - phi - h + A - B - K + H := by omega

theorem active_projection (A B C K R H W F beta N chi : ℤ)
    (hb : B = C + R + W)
    (hx : beta * chi = B - W - (R - F) - beta * N)
    (hv : beta * chi = B - A + K - H) :
    beta * N = A - B + C + H + F - K := by omega

theorem strict_high_projection (b d K C E N : ℤ)
    (hk : d - K ≥ b) (hc : C ≥ b) (he : 0 ≤ E)
    (hn : b * N = d - K + C + E) (hb : 0 < b) : 2 ≤ N := by
  apply le_of_mul_le_mul_left _ hb
  omega

theorem capped_euler (b g h K H d phi : ℤ)
    (hc : 2 * b - 2 * b * g - h = K - (H + (d - phi))) :
    2 * b * g = 2 * b - phi - h + d - K + H := by omega

theorem high_gap_identity (s d b c : ℤ) :
    d * (s * (b-c)-1) - s * (d*(b-2*c)-c^2) =
      d * (s*c-1) + s*c^2 := by ring

theorem incidence_pair (a b t l g : ℤ) (h : g*l = a*b) :
    g*(t-a-b+g) = g*(t-l) + (a-g)*(b-g) := by
  linear_combination h

theorem phase_divides {D A B : ℕ} (hd : D ∣ A) (hb : D ∣ B) :
    D ∣ Nat.gcd A B := Nat.dvd_gcd hd hb

theorem region_count (a b p : ℕ) (h : a ∣ p*b) (k : p*b ≤ a) (hp : 0 < p*b) :
    a = p*b := Nat.le_antisymm (Nat.le_of_dvd hp h) k


/- Arithmetic and covariants of the first edge. -/

theorem edge_orders (R K A B a b : ℤ) (h : R*b-K*a=1) :
    b*(R*B-K*A)+K*(b*A-a*B)=B ∧
    a*(R*B-K*A)+R*(b*A-a*B)=A ∧
    (b-a)*(R*B-K*A)-(R-K)*(b*A-a*B)=B-A := by
  constructor
  · linear_combination B * h
  constructor
  · linear_combination A * h
  · linear_combination (B-A) * h

theorem edge_child_orders (R K A B a b n : ℤ) (h : R*b-K*a=1) :
    b*(A-R*n)-a*(B-K*n)=b*A-a*B-n ∧
    R*(B-K*n)-K*(A-R*n)=R*B-K*A ∧
    A-R*n-(B-K*n) = A-B-(R-K)*n := by
  constructor
  · linear_combination -n * h
  constructor <;> ring

theorem scaled_tail (i k R K B A p W : ℤ) (hk : R*k-p*W ≤ K*i)
    (hb : 0 ≤ B) (hw : W = R*B-K*A) :
    -W*(p*B-k) ≤ K*(B*i-A*k) := by
  have ht := mul_le_mul_of_nonneg_left hk hb
  linear_combination ht + k*hw

theorem edge_level (j R K l B W A : ℤ) (hl : l*W=B*j)
    (hj : j=R-K) (hw : W=R*B-K*A) :
    (l-1)*W=K*(A-B) := by
  linear_combination hl + B*hj - hw

theorem moving_root_phase (m n h W s delta : ℤ)
    (h1 : m*W=h*n) (h2 : n=s*delta) :
    m*W=h*s*delta := by rw [h1, h2, mul_assoc]

theorem edge_cover_degree (E W d K n s : ℤ)
    (hn : n*W=E*K) (hs : s*W=d) (hw : 0<W) :
    s ≤ n ↔ d ≤ E*K := by
  rw [← hs, ← hn]
  exact (mul_le_mul_iff_left₀ hw).symm

theorem torus_integral_order (J W : ℤ)
    (hp : 0<J) (hs : J<W) : ¬ W ∣ J := by
  intro h
  have := Int.le_of_dvd hp h
  omega


section SumInequality
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/- The per-root bound G2929 and summation over terminal charts. -/

omit [LinearOrder K] [IsStrictOrderedRing K] in
theorem chart_defect (a S m theta mu J : K) :
    a*m*J - a*(S*m-1)*theta*mu =
    a*m*(J-theta*(S*mu-1)) + a*theta*(mu-m) := by ring

theorem chart_bound (a S m theta mu J : K)
    (ha : 0 ≤ a) (hm : 0 ≤ m) (ht : 0 ≤ theta) (hmu : m ≤ mu)
    (hj : theta*(S*mu-1) ≤ J) :
    a*(S*m-1)*theta*mu ≤ a*m*J := by
  rw [← sub_nonneg, chart_defect]
  exact add_nonneg (mul_nonneg (mul_nonneg ha hm) (sub_nonneg.mpr hj))
    (mul_nonneg (mul_nonneg ha ht) (sub_nonneg.mpr hmu))

theorem chart_equality (a S m theta mu J : K)
    (ha : 0 < a) (hm : 0 < m) (ht : 0 < theta) (hmu : m ≤ mu)
    (hj : theta*(S*mu-1) ≤ J)
    (he : a*(S*m-1)*theta*mu = a*m*J) :
    m=mu ∧ theta*(S*mu-1)=J := by
  have hz := chart_defect a S m theta mu J
  rw [he, sub_self] at hz
  have h₁ := mul_nonneg (mul_nonneg ha.le hm.le) (sub_nonneg.mpr hj)
  have h₂ := mul_nonneg (mul_nonneg ha.le ht.le) (sub_nonneg.mpr hmu)
  constructor
  · by_contra h
    have hx := mul_pos (mul_pos ha ht) (sub_pos.mpr (lt_of_le_of_ne hmu h))
    linarith
  · by_contra h
    have hx := mul_pos (mul_pos ha hm) (sub_pos.mpr (lt_of_le_of_ne hj h))
    linarith

theorem orbit_sum {ι : Type*} (s : Finset ι) (a m theta : ι → K) (S mu J : K)
    (hmu : 0 < mu) (hj : 0 ≤ J) (hcount : ∑ i ∈ s, a i*m i ≤ mu)
    (h : ∀ i ∈ s, 0 ≤ a i ∧ 0 ≤ m i ∧ 0 ≤ theta i ∧ m i ≤ mu ∧
         theta i*(S*mu-1) ≤ J) :
    ∑ i ∈ s, a i*(S*m i-1)*theta i ≤ J := by
  apply le_of_mul_le_mul_right _ hmu
  rw [sum_mul]
  calc
    _ ≤ ∑ i ∈ s, a i*m i*J := by
      apply sum_le_sum
      intro i hi
      obtain ⟨ha,hm,ht,hl,hj'⟩ := h i hi
      exact chart_bound _ _ _ _ _ _ ha hm ht hl hj'
    _ ≤ J*mu := by
      rw [← sum_mul, mul_comm J]
      exact mul_le_mul_of_nonneg_right hcount hj

end SumInequality


theorem edge_loss {ι : Type*} (s : Finset ι) (a : ι → ℤ) (W D j₀ : ℤ)
    (hs : s.Nonempty) (hw : 0 < W) (hd : 0 < D) (hz : -W < j₀)
    (ha : ∀ i ∈ s, 0 < a i) (he : D = j₀ + ∑ i ∈ s, a i) :
    max j₀ 0 + (∑ i ∈ s, max (a i - W) 0) < D := by
  have cut : ∀ i ∈ s, max (a i - W) 0 < a i := by
    intro i hi
    have := ha i hi
    omega
  by_cases hp : 0 ≤ j₀
  · obtain ⟨i,hi⟩ := hs
    have lt : (∑ j ∈ s, max (a j - W) 0) < ∑ j ∈ s, a j :=
      sum_lt_sum (fun j hj => (cut j hj).le) ⟨i,hi,cut i hi⟩
    omega
  by_cases big : ∃ i ∈ s, W ≤ a i
  · obtain ⟨i,hi,hwi⟩ := big
    have hsub : W ≤ ∑ j ∈ s, (a j - max (a j - W) 0) := by
      calc
        W = a i - max (a i - W) 0 := by omega
        _ ≤ ∑ j ∈ s, (a j - max (a j - W) 0) :=
          single_le_sum (f := fun j => a j - max (a j - W) 0)
            (fun j hj => sub_nonneg.mpr (cut j hj).le) hi
    rw [sum_sub_distrib] at hsub
    omega
  have hzero : (∑ i ∈ s, max (a i - W) 0) = 0 := by
    apply sum_eq_zero
    intro i hi
    have h : ¬ W ≤ a i := fun h => big ⟨i, hi, h⟩
    omega
  omega

/- The maximal exceptional exponent is recovered from its divisibility test. -/
theorem last_exponent {B b m : ℕ} {A : Finset ℕ}
    (hm : m ∈ A) (hbad : ¬ B ∣ b*m) (hhigh : ∀ k ∈ A, m < k → B ∣ b*k) :
    m ∈ A.filter (fun k => ¬ B ∣ b*k) ∧
    ∀ k ∈ A.filter (fun k => ¬ B ∣ b*k), k ≤ m := by
  constructor
  · exact mem_filter.mpr ⟨hm,hbad⟩
  · intro k hk
    obtain ⟨hk',h⟩ := mem_filter.mp hk
    exact le_of_not_gt fun hmk => h (hhigh k hk' hmk)

theorem last_equivalence {B b m l : ℕ} {A : Finset ℕ}
    (hl : l ≤ m) (hm : m ∈ A) (hbad : ¬ B ∣ b*m)
    (hhigh : ∀ k ∈ A, m < k → B ∣ b*k) :
    (∀ k ∈ A, l < k → B ∣ b*k) ↔ m = l := by
  constructor
  · intro h
    exact le_antisymm (le_of_not_gt fun hlt => hbad (h m hm hlt)) hl
  · rintro rfl
    exact hhigh


section Primitive
open Polynomial
variable {K : Type*} [Field K] [CharZero K]
variable {F G : K[X]} {x y c : K}

omit [CharZero K] in
theorem root_has_degree (hg : G ≠ 0) (hx : G.IsRoot x) :
    G.natDegree ≠ 0 := by
  intro h
  have he := eq_C_of_natDegree_eq_zero h
  have hz : G.coeff 0 = 0 := by
    simpa using (congrArg (eval x) he).symm.trans (IsRoot.def.mp hx)
  rw [hz, map_zero] at he
  exact hg he

omit [CharZero K] in
theorem two_root_degree (hg : G ≠ 0) (hx : G.IsRoot x) (hy : G.IsRoot y)
    (hxy : x ≠ y) : 2 ≤ G.natDegree := by
  obtain ⟨Q,hQ⟩ := dvd_iff_isRoot.mpr hx
  have hq : Q ≠ 0 := right_ne_zero_of_mul (hQ ▸ hg)
  have hr : Q.IsRoot y := by
    rw [IsRoot.def] at hy ⊢
    rw [hQ, eval_mul, eval_sub, eval_X, eval_C] at hy
    exact (mul_eq_zero.mp hy).resolve_left (sub_ne_zero.mpr hxy.symm)
  have hd := root_has_degree hq hr
  rw [hQ, natDegree_mul (X_sub_C_ne_zero x) hq, natDegree_X_sub_C]
  omega

theorem derivative_divisibility_root (hg : G ≠ 0) (hf : F ≠ 0)
    (hx : G.IsRoot x) (h : G ∣ F * derivative G) : F.IsRoot x := by
  have hd := derivative_ne_zero.mpr (root_has_degree hg hx)
  have h1 := rootMultiplicity_le_rootMultiplicity_of_dvd (mul_ne_zero hf hd) h x
  rw [rootMultiplicity_mul (mul_ne_zero hf hd), derivative_rootMultiplicity_of_root hx] at h1
  have h2 := (rootMultiplicity_pos hg).mpr hx
  exact (rootMultiplicity_pos hf).mp (by omega)

theorem wronskian_degree (hg : G ≠ 0) (hc : c ≠ 0)
    (hx : G.IsRoot x) (hy : G.IsRoot y) (hxy : x ≠ y)
    (h : F * derivative G = G * (derivative F - C c)) :
    F ≠ 0 ∧ F.natDegree = G.natDegree := by
  have hf : F ≠ 0 := by
    intro hzero
    rw [hzero, zero_mul, map_zero, zero_sub] at h
    exact mul_ne_zero hg (neg_ne_zero.mpr (C_ne_zero.mpr hc)) h.symm
  have hdiv : G ∣ F * derivative G := ⟨_, h⟩
  have hd := two_root_degree hf (derivative_divisibility_root hg hf hx hdiv)
      (derivative_divisibility_root hg hf hy hdiv) hxy
  have hdeg : (C c).degree < (derivative F).degree := by
    rw [degree_eq_natDegree (C_ne_zero.mpr hc),
        degree_eq_natDegree (derivative_ne_zero.mpr (by omega : F.natDegree ≠ 0)),
        natDegree_C, natDegree_derivative, Nat.cast_lt]
    omega
  have hlead := congrArg leadingCoeff h
  rw [leadingCoeff_mul, leadingCoeff_mul, leadingCoeff_sub_of_degree_lt hdeg,
      leadingCoeff_derivative, leadingCoeff_derivative] at hlead
  have hf' := leadingCoeff_ne_zero.mpr hf
  have hg' := leadingCoeff_ne_zero.mpr hg
  have hnat : (F.natDegree : K) = G.natDegree := by
    apply mul_left_cancel₀ (mul_ne_zero hg' hf')
    linear_combination -hlead
  exact ⟨hf, Nat.cast_injective hnat⟩

theorem no_polynomial_primitive (hg : G ≠ 0) (hc : c ≠ 0)
    (hx : G.IsRoot x) (hy : G.IsRoot y) (hxy : x ≠ y)
    (h : F * derivative G = G * (derivative F - C c)) : False := by
  obtain ⟨hf, hd⟩ := wronskian_degree hg hc hx hy hxy h
  let a := F.leadingCoeff / G.leadingCoeff
  have hn := leadingCoeff_ne_zero.mpr hg
  have ha : a ≠ 0 := div_ne_zero (leadingCoeff_ne_zero.mpr hf) hn
  have he : F.degree = (C a * G).degree := by
    rw [degree_eq_natDegree hf, degree_eq_natDegree (mul_ne_zero (C_ne_zero.mpr ha) hg),
        natDegree_C_mul ha, hd]
  have hl : F.leadingCoeff = (C a * G).leadingCoeff := by
    rw [leadingCoeff_mul, leadingCoeff_C]
    exact (div_mul_cancel₀ _ hn).symm
  have hs := degree_sub_lt_left he hf hl
  have hnew : (F - C a * G) * derivative G =
      G * (derivative (F - C a * G) - C c) := by
    rw [map_sub, derivative_mul, derivative_C]
    linear_combination h
  obtain ⟨hfn, heq⟩ := wronskian_degree hg hc hx hy hxy hnew
  rw [degree_eq_natDegree hfn, degree_eq_natDegree hf, hd, heq] at hs
  exact (lt_irrefl _ hs)

end Primitive


section PowerObstruction
open Polynomial
variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem derivative_times_base (G : K[X]) (n : ℕ) :
    derivative (G^n) * G = (n : K[X]) * G^n * derivative G := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, derivative_mul, Nat.cast_succ]
    linear_combination G * ih

omit [CharZero K] in
theorem log_power_relation (H G : K[X]) (a b : ℕ) (h : G^b = H^a) (hg : G ≠ 0) :
    (b : K[X]) * H * derivative G = (a : K[X]) * G * derivative H := by
  have h1 := derivative_times_base G b
  have h2 := derivative_times_base H a
  rw [← h] at h2
  apply mul_left_cancel₀ (pow_ne_zero b hg)
  linear_combination -H * h1 + G * h2

theorem split_power_impossible (F G H : K[X]) (a b : ℕ) (c x y : K)
    (ha : 0 < a) (hb : 0 < b) (hc : c ≠ 0) (hh : H ≠ 0)
    (hx : H.IsRoot x) (hy : H.IsRoot y) (hxy : x ≠ y)
    (hode : (b : K[X]) * H * (derivative F - C c) = (a : K[X]) * F * derivative H)
    (hpow : G^b = H^a) : False := by
  have hg : G ≠ 0 := by
    intro hz
    rw [hz, zero_pow hb.ne'] at hpow
    exact pow_ne_zero a hh hpow.symm
  have hr : ∀ u, H.IsRoot u → G.IsRoot u := by
    intro u hu
    have h := congrArg (eval u) hpow
    rw [eval_pow, eval_pow, IsRoot.def.mp hu, zero_pow ha.ne'] at h
    exact IsRoot.def.mpr (eq_zero_of_pow_eq_zero h)
  apply no_polynomial_primitive (F := F) hg hc (hr x hx) (hr y hy) hxy
  have hn : (b : K[X]) ≠ 0 := Nat.cast_ne_zero.mpr hb.ne'
  apply mul_left_cancel₀ (mul_ne_zero hn hh)
  linear_combination F * log_power_relation H G a b hpow hg - G * hode

end PowerObstruction

/- Congruence elimination for G2961--G2963, specialized to ZMod h
   by reducing a primitive integral relation. -/

theorem root_congruence {R : Type*} [CommRing R] {ι : Type*} [Fintype ι]
    (M : ι → R) (i₀ : ι) (N C j D : R)
    (prim : ∃ (u v : R) (w : ι → R), u*N + v*C + ∑ i, w i * M i = 1) :
    (∃ b : R, b*N = j ∧ b*C = D ∧ ∀ i, b*M i = 1) ↔
      N = j*M i₀ ∧ C = D*M i₀ ∧ ∀ i, M i = M i₀ := by
  constructor
  · rintro ⟨b, hN, hC, hm⟩
    refine ⟨?_, ?_, ?_⟩
    · linear_combination M i₀ * hN - N * hm i₀
    · linear_combination M i₀ * hC - C * hm i₀
    · intro i
      linear_combination M i₀ * hm i - M i * hm i₀
  · rintro ⟨hN, hC, hm⟩
    obtain ⟨u, v, w, huv⟩ := prim
    let b := u*j + v*D + ∑ i, w i
    have inv : b * M i₀ = 1 := by
      rw [← huv]
      have he : ∑ i, w i * M i = (∑ i, w i) * M i₀ := by
        rw [Finset.sum_mul]
        exact Finset.sum_congr rfl fun i _ => by rw [hm i]
      rw [he, hN, hC]
      dsimp [b]
      ring
    refine ⟨b, ?_, ?_, ?_⟩
    · rw [hN]
      linear_combination j * inv
    · rw [hC]
      linear_combination D * inv
    · intro i
      rw [hm i]
      exact inv

theorem endpoint_transform {R : Type*} [CommRing R]
    (r k a b N C M : R) (det : r*b - k*a = 1) :
    (r*C + a*N = M ∧ k*C + b*N = M) ↔
      (C = (b-a)*M ∧ N = (r-k)*M) := by
  constructor
  · rintro ⟨h₁, h₂⟩
    constructor
    · linear_combination b*h₁ - a*h₂ - C*det
    · linear_combination r*h₂ - k*h₁ - N*det
  · rintro ⟨rfl, rfl⟩
    constructor <;> linear_combination M*det

theorem class_order_bound {R : Type*} [CommRing R]
    (N M L C D j g u v : R)
    (hN : N = j*M) (hL : N = j*L) (hC : j*C = D*N)
    (hg : g = u*j + v*N) :
    g*(L-M) = 0 ∧ g*(C-D*M) = 0 := by
  have hg' : g = (u+v*M)*j := by rw [hg, hN]; ring
  have hl : j*(L-M) = 0 := by linear_combination hN - hL
  have hc : j*(C-D*M) = 0 := by linear_combination hC + D*hN
  rw [hg', mul_assoc, hl, mul_zero, mul_assoc, hc, mul_zero]
  exact ⟨rfl, rfl⟩
/- Arithmetic consequences of the winding computations of G2983--G2995. -/

theorem signed_direction (J K R B gamma chi phi H : ℤ)
    (hl : B * chi = -J + K - R)
    (ht : B * chi = 2*B - 2*B*gamma - phi - H) :
    2*B*gamma = 2*B - phi - H + J - K + R := by omega

theorem terminal_direction (J K a : ℤ)
    (hcap : 0 < J → J ≤ a*K)
    (hexcl : J ≤ 0 → K = 0) (ha : 0 < a) :
    0 < K ↔ 0 < J := by
  constructor
  · intro h
    by_contra h'
    have := hexcl (le_of_not_gt h')
    omega
  · intro h
    by_contra h'
    have hk : a*K ≤ 0 := mul_nonpos_of_nonneg_of_nonpos ha.le (le_of_not_gt h')
    have := hcap h
    omega

theorem fixed_orbit (J K a B phi : ℤ)
    (hcap : J ≤ a*K) (hbound : K ≤ J)
    (ht : K = J → B = phi) (hd : B = phi → a = 1) :
    (a = 1 ↔ K = J) ∧ (K = J ↔ B = phi) := by
  have h : a = 1 → K = J := by
    intro ha
    rw [ha, one_mul] at hcap
    exact le_antisymm hbound hcap
  exact ⟨⟨h, fun e => hd (ht e)⟩, ⟨ht, fun e => h (hd e)⟩⟩

theorem negative_direction (F phi B R g : ℤ) (hB : 0 < B)
    (h₁ : B ≤ phi) (h₂ : phi ≤ F) (hg : 0 ≤ g)
    (h : R = F + phi - 2*B + 2*B*g) (hr : R = 0) :
    F = phi ∧ phi = B ∧ g = 0 := by
  rw [mul_assoc] at h
  have hp := mul_nonneg hB.le hg
  have h0 : B*g = 0 := by omega
  exact ⟨by omega, by omega, (mul_eq_zero.mp h0).resolve_left hB.ne'⟩

theorem full_sector_sum {ι : Type*} [Fintype ι]
    (J K A X : ι → ℤ) (N D W : ℤ)
    (hc : ∀ i, X i = J i - K i + A i)
    (hj : ∑ i, J i = D - W)
    (hn : N = D - (∑ i, K i) + ∑ i, A i) :
    N = W + ∑ i, X i := by
  simp only [hc, Finset.sum_add_distrib, Finset.sum_sub_distrib, hj]
  omega


theorem first_split_forced (M A L J : ℤ)
    (ha : 0 ≤ A) (hl : L < M) (hJ : M < J) (h : A - L + J = 0) :
    False := by omega

theorem terminal_strict (p q g m L J : ℤ) (hp : g ≤ p) (hq : 1 < q)
    (hg : 0 < g) (hm : 0 < m) (hl : 0 < L)
    (he : J*g = ((p+q)*m-1)*L) :
    m*L < J := by
  have hv : 1 < q*m := by nlinarith
  have hw : m*g < (p+q)*m-1 := by nlinarith [mul_le_mul_of_nonneg_left hp hm.le]
  have hn := mul_lt_mul_of_pos_right hw hl
  apply lt_of_mul_lt_mul_right _ hg.le
  rw [he]
  calc
    m*L*g = m*g*L := by ring
    _ < _ := hn

theorem residual_bounds {ι : Type*} [Fintype ι]
    (J K a : ι → ℚ) (A : ℚ) (hp : ∀ i, 0 < J i)
    (ha : ∀ i, 0 < a i) (hb : ∀ i, a i ≤ A)
    (hk : ∀ i, J i / a i ≤ K i) :
    (0 ≤ ∑ i, (K i - J i / A)) ∧
    ((∑ i, (K i - J i / A)) = 0 ↔ ∀ i, K i = J i / a i ∧ a i = A) := by
  have bound (i : ι) : J i / A ≤ J i / a i :=
    div_le_div_of_nonneg_left (hp i).le (ha i) (hb i)
  have hnonneg (i : ι) (_ : i ∈ (univ : Finset ι)) : 0 ≤ K i - J i / A :=
    sub_nonneg.mpr ((bound i).trans (hk i))
  refine ⟨sum_nonneg hnonneg, ?_⟩
  rw [sum_eq_zero_iff_of_nonneg hnonneg]
  constructor
  · intro h i
    have hie := sub_eq_zero.mp (h i (mem_univ i))
    have heq : a i = A := by
      by_contra hne
      have step := div_lt_div_of_pos_left (hp i) (ha i) ((hb i).lt_of_ne hne)
      exact (not_lt_of_ge (hk i)) (by rw [hie]; exact step)
    exact ⟨by rw [heq]; exact hie, heq⟩
  · intro h i _
    rw [(h i).1, (h i).2, sub_self]

theorem split_denominator (F M j f D : ℤ)
    (hF : 0 < F) (he : D = f*F - j*M) (hD : 0 < D) (hs : D < F) :
    ¬ F ∣ M := by
  rintro ⟨c, rfl⟩
  have hv : D = F*(f-j*c) := by rw [he]; ring
  by_cases h : f-j*c ≤ 0
  · have h' := mul_nonpos_of_nonneg_of_nonpos hF.le h
    omega
  · have h' := mul_le_mul_of_nonneg_left (show 1 ≤ f-j*c by omega) hF.le
    omega

theorem first_edge_den_bound (u a j f t d e : ℤ)
    (hu : 0 < u) (hf : 0 < f) (hd : 0 < d) (ht : 0 < t)
    (ha : d*t ≤ a) (hj : j = u*d) (he : e = u*a + f*t) :
    (j+f)*t ≤ e ∧ j+f ≤ e ∧ (e = j+f → t = 1 ∧ a = d) := by
  have hjp : 0 < j := by rw [hj]; exact mul_pos hu hd
  have h₁ : (j+f)*t ≤ e := by
    rw [he, hj, add_mul, mul_assoc]
    exact add_le_add (mul_le_mul_of_nonneg_left ha hu.le) le_rfl
  have h₂ : j+f ≤ (j+f)*t := by
    simpa only [mul_one] using
      mul_le_mul_of_nonneg_left (show 1 ≤ t by omega) (add_pos hjp hf).le
  refine ⟨h₁, h₂.trans h₁, ?_⟩
  intro h
  have ht' : t = 1 := by
    by_contra hn
    have := mul_lt_mul_of_pos_left (show 1 < t by omega) (add_pos hjp hf)
    omega
  have ha' : u*a = u*d := by rw [ht', mul_one] at he; omega
  exact ⟨ht', mul_left_cancel₀ hu.ne' ha'⟩

theorem width_three (j f e : ℤ)
    (hb : j+f ≤ e) (hj : 1 < j) (hf : 0 < f) (he : e ≤ 3) :
    e = 3 ∧ j = 2 ∧ f = 1 := by omega

theorem width_three_mass (u a : ℤ)
    (hu : 0 < u) (ha : 0 < a) (hj : u*a = 2) :
    a = 1 ∨ a = 2 := by
  have := mul_le_mul_of_nonneg_right (show 1 ≤ u by omega) ha.le
  omega

theorem width_two_multiplier (m l J W : ℤ)
    (hm : 0 < m) (hl : 0 < l) (hw : 0 < W)
    (hj : J = 2*m-W) (hs : m*l < J) : l = 1 := by
  by_contra hn
  have := mul_le_mul_of_nonneg_left (show 2 ≤ l by omega) hm.le
  omega

theorem width_two_rotation (p q m g J W : ℤ)
    (hq : 1 < q) (hp : q < p) (hm : 0 < m) (hg : 0 < g) (hw : 0 < W)
    (hj : J = 2*m-W) (he : J*g = (p+q)*m-1)
    (hcase : g = p ∨ g ≤ q ∨ 2*g ≤ p) :
    g = p ∧ (p-q)*m = W*p-1 := by
  have h : (p+q)*m-1 < 2*g*m := by
    nlinarith [mul_pos hw hg]
  have hgp : g = p := by
    rcases hcase with h0 | h0 | h0
    · exact h0
    · have h₁ : 2*g + 1 ≤ p+q := by omega
      nlinarith [mul_le_mul_of_nonneg_right h₁ hm.le]
    · have h₁ : 2*g + 1 ≤ p+q := by omega
      nlinarith [mul_le_mul_of_nonneg_right h₁ hm.le]
  subst g
  exact ⟨rfl, by nlinarith⟩

theorem common_divisor_one (r m W p a : ℤ) (ha : 0 < a)
    (hm : a ∣ m) (hw : a ∣ W) (he : r*m = W*p-1) :
    a = 1 := by
  have h : a ∣ W*p-r*m := dvd_sub (dvd_mul_of_dvd_left hw p) (dvd_mul_of_dvd_right hm r)
  rw [show W*p-r*m = 1 by omega] at h
  exact le_antisymm (Int.le_of_dvd (by omega) h) (by omega)

theorem three_terminal_identities (p q m L d : ℤ)
    (hd : d = m-3*L) (he : (p-q)*m = 3*L*p-1) :
    (p-q)*d = 3*L*q-1 ∧ q*m = p*d+1 ∧ 2*m-3*L = m+d := by
  refine ⟨?_, ?_, ?_⟩
  · rw [hd]; nlinarith
  · rw [hd]; nlinarith
  · omega

theorem three_genus (m L d t n z B phi g : ℤ)
    (hd : d = m-3*L) (hb : B = m*t + L*n + z)
    (hg : 2*g = 2-phi-t+2*B-3*L-t*(m+d)+3*z) :
    2*g = 2-phi+(3*L-1)*t+2*L*n+5*z-3*L := by
  rw [hd, hb] at hg
  rw [hg]
  ring


theorem smaller_step (j f W L J : ℤ)
    (hj : j ≤ f) (hf : 0 < f) (hW : 0 < W) (hL : 0 < L)
    (he : f*J = j*L-W) : J < L := by
  apply lt_of_mul_lt_mul_left _ hf.le
  have := mul_le_mul_of_nonneg_right hj hL.le
  omega

theorem four_cases (j f : ℤ) (hj : 2 ≤ j) (hf : 1 ≤ f)
    (he : j+f ≤ 4) (hc : j = 2 → f ≠ 2) :
    (j = 2 ∧ f = 1) ∨ (j = 3 ∧ f = 1) := by omega

theorem four_width_two (L F : ℤ) (hf : 0 < F) (hl : F ≤ L)
    (he : F = 8-2*L) : L = 3 ∧ F = 2 ∧ L-F = 1 := by omega

theorem distinct_slopes_two (a q m : ℤ)
    (he : m*((8-a)*q-1) = 12*(a+8)*q-12-2*a) :
    (8-a)*q-1 ∣ 2*a*(a+4) := by
  use (8-a)*m-12*(a+8)
  linear_combination -(8-a)*he

theorem distinct_slopes_three (i j r n : ℤ)
    (hj : 0 < j) (hr : 0 < r)
    (he : i*r = 8*n-1) (hf : j*n = 12*r-1) :
    i*j < 96 ∧ (96-i*j)*r = 8+j ∧ (96-i*j)*n = 12+i := by
  have h : (96-i*j)*r = 8+j := by linear_combination -j*he - 8*hf
  refine ⟨?_, h, ?_⟩
  · by_contra hn
    have ho : 96-i*j ≤ 0 := by omega
    have := mul_nonpos_of_nonpos_of_nonneg ho hr.le
    omega
  · linear_combination -i*hf - 12*he

theorem width_change (j f u v M J L t W V D N : ℤ)
    (hw : W = j*M-f*J) (hv : V = u*M-v*J)
    (hd : D = j*v-f*u) (hm : M = L+v*t) (hn : N = J-u*t) :
    f*V = v*W-D*M ∧ j*L-f*N = W-D*t ∧
    v*(j*L-f*N) = f*V+D*L := by
  rw [hw, hv, hd, hm, hn]
  constructor
  · ring
  constructor <;> ring

theorem step_drop (v f D L V W t : ℤ)
    (hv : 0 < v) (hf : 0 < f) (hd : 0 < D)
    (hl : 0 ≤ L) (hV : 0 < V) (he : v*(W-D*t) = f*V+D*L) :
    D*t ≤ W-1 := by
  have hg : 0 < v*(W-D*t) := by
    rw [he]
    exact add_pos_of_pos_of_nonneg (mul_pos hf hV) (mul_nonneg hd.le hl)
  by_contra h
  have := mul_nonpos_of_nonneg_of_nonpos hv.le (show W-D*t ≤ 0 by omega)
  omega

theorem second_width (j f : ℤ)
    (hj : 2 ≤ j) (hl : j < f) (hf : f ≤ 3) :
    j = 2 ∧ f = 3 := by omega

theorem mass_fifteen (M W m : ℤ)
    (he : W = 2*M-3*(M-6)) (hw : W = 3 ∨ W = 6)
    (hm : W < m) (hs : 3*m ≤ M) :
    W = 3 ∧ M = 15 ∧ (m = 4 ∨ m = 5) := by omega

theorem profile_bound (B s t n : ℤ)
    (hb : B = 15*t+3*n) (hs : B = 6*(s+1)) (ht : 0 < t) :
    (s ≤ 3*t ↔ n ≤ t+2) ∧ (s ≤ 3*t → t+n-1 ≤ s) := by omega

theorem other_zero (j f M : ℤ) (he : f*(2*M-3) = j*M-6*j) :
    (j-2*f)*(M-6) = 9*f := by linear_combination -he

#print axioms active_euler
#print axioms active_genus
#print axioms active_projection
#print axioms strict_high_projection
#print axioms capped_euler
#print axioms high_gap_identity
#print axioms incidence_pair
#print axioms phase_divides
#print axioms region_count
#print axioms edge_orders
#print axioms edge_child_orders
#print axioms scaled_tail
#print axioms edge_level
#print axioms moving_root_phase
#print axioms edge_cover_degree
#print axioms torus_integral_order
#print axioms chart_defect
#print axioms chart_bound
#print axioms chart_equality
#print axioms orbit_sum
#print axioms edge_loss
#print axioms last_exponent
#print axioms last_equivalence
#print axioms root_has_degree
#print axioms two_root_degree
#print axioms derivative_divisibility_root
#print axioms wronskian_degree
#print axioms no_polynomial_primitive
#print axioms derivative_times_base
#print axioms log_power_relation
#print axioms split_power_impossible
#print axioms root_congruence
#print axioms endpoint_transform
#print axioms class_order_bound
#print axioms signed_direction
#print axioms terminal_direction
#print axioms fixed_orbit
#print axioms negative_direction
#print axioms full_sector_sum
#print axioms first_split_forced
#print axioms terminal_strict
#print axioms residual_bounds
#print axioms split_denominator
#print axioms first_edge_den_bound
#print axioms width_three
#print axioms width_three_mass
#print axioms width_two_multiplier
#print axioms width_two_rotation
#print axioms common_divisor_one
#print axioms three_terminal_identities
#print axioms three_genus
#print axioms smaller_step
#print axioms four_cases
#print axioms four_width_two
#print axioms distinct_slopes_two
#print axioms distinct_slopes_three
#print axioms width_change
#print axioms step_drop
#print axioms second_width
#print axioms mass_fifteen
#print axioms profile_bound
#print axioms other_zero

end LocalFibres
