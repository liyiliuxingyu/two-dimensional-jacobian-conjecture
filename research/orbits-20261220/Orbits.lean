import Mathlib.RingTheory.Polynomial.Cyclotomic.Expand
import Mathlib.RingTheory.RootsOfUnity.AlgebraicallyClosed
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Polynomial
namespace Orbits

section Different
variable {K : Type*} [Field K]

-- G348. A divided-difference matrix with a nonzero kernel vector.
theorem divided_kernel (a b c d x y : K) (h : x ≠ 0 ∨ y ≠ 0)
    (e : a*x + b*y = 0) (f : c*x + d*y = 0) : a*d-b*c = 0 := by
  rcases h with hx | hy
  · apply (mul_eq_zero.mp (show (a*d-b*c)*x = 0 by
      linear_combination d*e - b*f)).resolve_right hx
  · apply (mul_eq_zero.mp (show (a*d-b*c)*y = 0 by
      linear_combination a*f - c*e)).resolve_right hy

noncomputable def homogeneous (p : ℕ → ℕ → K) (k : ℕ) : K[X] :=
  ∑ i ∈ Finset.range (k+1), C (p (k-i) i) * X^i

theorem homogeneous_degree (p : ℕ → ℕ → K) (k : ℕ) :
    (homogeneous p k).natDegree ≤ k := by
  apply natDegree_sum_le_of_forall_le
  intro i hi
  exact Nat.le_trans (natDegree_C_mul_le _ _) (by
    rw [natDegree_X_pow]
    exact Nat.le_of_lt_succ (Finset.mem_range.mp hi))

theorem homogeneous_eval (p : ℕ → ℕ → K) (k : ℕ) (z : K) :
    (homogeneous p k).eval z =
      ∑ i ∈ Finset.range (k+1), p (k-i) i * z^i := by
  simp [homogeneous, eval_finsetSum]

theorem different_coeff {h k : ℕ} {ζ : K} (pr : IsPrimitiveRoot ζ h)
    (p : ℕ → ℕ → K) (hk : k < h-1)
    (vanish : ∀ z : K, z^h = 1 → z ≠ 1 →
      (∑ i ∈ Finset.range (k+1), p (k-i) i * z^i) = 0) :
    (∑ i ∈ Finset.range (k+1), p (k-i) i) = 0 := by
  let f : Fin (h-1) → K := fun i => ζ^(i.val+1)
  have inj : Function.Injective f := by
    intro i j e
    have r := pr.pow_inj (i := i.val+1) (j := j.val+1) (by omega) (by omega) e
    exact Fin.ext (by omega)
  have roots (i : Fin (h-1)) : (homogeneous p k).eval (f i) = 0 := by
    rw [homogeneous_eval]
    apply vanish
    · change (ζ^(i.val+1))^h = 1
      rw [← pow_mul, Nat.mul_comm, pow_mul, pr.pow_eq_one, one_pow]
    · intro e
      have z : h ∣ i.val + 1 := (pr.pow_eq_one_iff_dvd _).mp e
      have := Nat.le_of_dvd (by omega : 0 < i.val+1) z
      omega
  have nil := (homogeneous p k).eq_zero_of_natDegree_lt_card_of_eval_eq_zero inj roots
    (by simpa using Nat.lt_of_le_of_lt (homogeneous_degree p k) hk)
  have t := homogeneous_eval p k 1
  simpa [nil] using t.symm

-- Coefficients of det D(s,u) are p. Its first nonzero diagonal coefficient
-- cannot precede h-1 if all nontrivial conjugate substitutions give zero.
theorem different_bound {h k : ℕ} {ζ : K} (pr : IsPrimitiveRoot ζ h)
    (p : ℕ → ℕ → K)
    (vanish : ∀ z : K, z^h = 1 → z ≠ 1 → ∀ l : ℕ,
      (∑ i ∈ Finset.range (l+1), p (l-i) i * z^i) = 0)
    (diag : (∑ i ∈ Finset.range (k+1), p (k-i) i) ≠ 0) : h-1 ≤ k := by
  by_contra! hk
  exact diag (different_coeff pr p hk (fun z a b => vanish z a b k))

end Different

section Remote

theorem near_only_impossible {d n N u g : ℕ} (hd : 0 < d) (hu : 0 < u)
    (size : d*(n+1)+2 = N)
    (rh : (N+1)*u+2*g ≤ n*(d*u)+2) : False := by
  have eq0 := congrArg (fun v : ℕ => v*u) size
  have : 1 ≤ d*u := Nat.mul_pos hd hu
  nlinarith

theorem exceptional_bound {N n r u v a b k : ℕ} (_hN : 0 < N)
    (hv : 0 < v) (sizes : a+b = N*n+1)
    (lo : r*v ≤ u) (lam : N*u+1 ≤ k) (co : 3*k+v ≤ a+b) :
    3*r < n := by
  have ur : r ≤ u := (Nat.le_mul_of_pos_right r hv).trans lo
  have := Nat.mul_le_mul_left N ur
  by_contra! hn
  have := Nat.mul_le_mul_left N hn
  nlinarith

end Remote

section Rigidity

theorem hamilton_transfer {m n D n' : ℕ} (hm : 0 < m) (hn : n ≤ D)
    (he : m*D+n ≤ n'+n*m) : D ≤ n' := by
  have mm := Nat.mul_le_mul_left m hn
  have hh := Nat.mul_le_mul_right (D-n) (show 1 ≤ m from hm)
  rw [one_mul, Nat.mul_sub] at hh
  rw [Nat.mul_comm n m] at he
  omega

theorem two_chart_bound {m m' n n' D D' : ℕ} (hm : 0 < m) (hm' : 0 < m')
    (hn : n < D) (hn' : n' < D')
    (he : m*D+n ≤ n'+n*m) (he' : m'*D'+n' ≤ n+n'*m') : False := by
  have h := hamilton_transfer hm hn.le he
  have h' := hamilton_transfer hm' hn'.le he'
  omega

theorem principal_transport {K : Type*} [Field K] (H₁ H₂ H₃ l r : K) :
    H₃ - l*r*H₁ = l*(H₂-r*H₁)+(H₃-l*H₂) := by ring

theorem rotation_average {K : Type*} [Field K] {d : ℕ} (hd : (d : K) ≠ 0)
    (v : K) (a : Fin d → K) :
    (∑ i, (v + a i)) / (d:K) = v + (∑ i, a i) / (d:K) := by
  rw [Finset.sum_add_distrib, Finset.sum_const]
  simp only [Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp

theorem reverse_strict {d A B c l : ℕ} (hd : d > 0)
    (hc : c > B) (eq1 : A = (d+1)*B) (eq2 : d*l+c = A) :
    l+B < 2*B ∧ 2*B < A+B := by
  have h : l < B := by
    by_contra! hh
    have := Nat.mul_le_mul_left d hh
    nlinarith
  have := Nat.mul_pos hd (show 0 < B by omega)
  constructor <;> nlinarith

theorem double_axis_budget {B T b x : ℕ} (hb : B = 2*b)
    (ht : T < B) (hx : 0 < x) (h : x+b+b ≤ T) : False := by omega

end Rigidity

section Local

theorem det_tangent {K : Type*} [Field K] (a b c f g t z : K) :
    (f*z)*(b*t+2*c*z)-(f*t+2*g*z)*(2*a*t+b*z) =
      -2*a*f*t^2 - 4*a*g*t*z + (2*c*f-2*b*g)*z^2 := by ring

theorem no_transverse {K : Type*} [Field K] [CharZero K]
    (a f : K) (ha : a ≠ 0) (h : -2*a*f = 0) : f = 0 := by
  exact (mul_eq_zero.mp h).resolve_left (mul_ne_zero (by norm_num) ha)

theorem fixed_blocks {M E d l : ℕ} (he : 3 ≤ E)
    (count : M = 1+E+d+l) (skip : d = 0 ∨ 2 ≤ d)
    (distinct : d = 0 → 2*E ≤ M) : E+3 ≤ M := by omega

theorem binary_blocks {M d l : ℕ}
    (count : M = 1+2+d+l) (distinct : d = 0 → 4 ≤ M) : 4 ≤ M := by omega

end Local

section Corner
variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem corner_det (a b j r : K) :
    b*(r*a)-a*(r*b+j) = -a*j := by ring

theorem corner_gap {P R h j : ℤ} (p : P > 0) (r : R ≤ P)
    (t : h > 0) (u : j > 0) : R*(P+h) < P*(R+h+j) := by
  nlinarith [mul_le_mul_of_nonneg_right r t.le]

theorem corner_parent {P R h j i l : ℤ} (p : P > 0) (w : R ≤ P)
    (t : h > 0) (u : j > 0) (le : l ≤ P+h)
    (supp : P*i ≠ R*l → R+h+j ≤ i ∧ P+h ≤ l) :
    P*i = R*l ∨ (l = P+h ∧ R*l < P*i) := by
  by_cases d : P*i = R*l
  · exact Or.inl d
  · have a := supp d
    have eq := le_antisymm le a.2
    right
    refine ⟨eq, ?_⟩
    rw [eq]
    exact lt_of_lt_of_le (corner_gap p w t u) (mul_le_mul_of_nonneg_left a.1 p.le)

theorem corner_child {P R h j i l : ℤ} (p : P > 0) (w : R ≤ P)
    (t : h > 0) (u : j > 0) (le : P*i ≤ R*(P+h))
    (supp : P*i ≠ R*l → R+h+j ≤ i ∧ P+h ≤ l) : P*i = R*l := by
  by_contra d
  exact (not_lt.mpr le)
    (lt_of_lt_of_le (corner_gap p w t u) (mul_le_mul_of_nonneg_left (supp d).1 p.le))

-- A polynomial primitive of x^n(1-x)^m with zero constant coefficient.
noncomputable def betaPoly (K : Type*) [Field K] : ℕ → ℕ → K[X]
  | n, 0 => C ((n+1:K)⁻¹) * X^(n+1)
  | n, m+1 => betaPoly K n m - betaPoly K (n+1) m

theorem betaPoly_deriv (n m : ℕ) :
    derivative (betaPoly K n m) = X^n*(1-X)^m := by
  induction m generalizing n with
  | zero =>
    have unit : (n+1:K) ≠ 0 := by exact_mod_cast (Nat.succ_ne_zero n)
    simp only [betaPoly, derivative_C_mul, derivative_X_pow, Nat.add_sub_cancel,
      Nat.cast_add, Nat.cast_one, pow_zero, mul_one]
    rw [← mul_assoc, ← map_mul, inv_mul_cancel₀ unit, map_one, one_mul]
  | succ m ih =>
    rw [betaPoly, map_sub, ih, ih, pow_succ X, pow_succ (1-X)]
    ring

omit [CharZero K] in
theorem betaPoly_zero (n m : ℕ) :
    (betaPoly K n m).eval 0 = 0 := by
  induction m generalizing n with
  | zero => simp [betaPoly]
  | succ m ih => simp [betaPoly, ih]

theorem betaPoly_one (n m : ℕ) :
    (betaPoly K n m).eval 1 = (n.factorial : K)*m.factorial/(n+m+1).factorial := by
  induction m generalizing n with
  | zero =>
    have fact : (n.factorial : K) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero n
    have unit : (n+1:K) ≠ 0 := by exact_mod_cast (Nat.succ_ne_zero n)
    simp [betaPoly, Nat.factorial_succ]
    field_simp
  | succ m ih =>
    rw [betaPoly, eval_sub, ih, ih, show n+1+m+1 = n+m+1+1 by omega,
        show n+(m+1)+1 = n+m+1+1 by omega,
        Nat.factorial_succ n, Nat.factorial_succ m, Nat.factorial_succ (n+m+1)]
    have hf : ((n+m+1).factorial : K) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero _
    have u : (n+m+1+1:K) ≠ 0 := by exact_mod_cast (Nat.succ_ne_zero (n+m+1))
    push_cast
    field_simp
    ring

theorem betaPoly_ne (n m : ℕ) :
    (betaPoly K n m).eval 1 ≠ (betaPoly K n m).eval 0 := by
  rw [betaPoly_one, betaPoly_zero]
  exact div_ne_zero (mul_ne_zero (by exact_mod_cast Nat.factorial_ne_zero n)
    (by exact_mod_cast Nat.factorial_ne_zero m)) (by exact_mod_cast Nat.factorial_ne_zero _)

end Corner

section Splits
theorem twin_scale {v L e : ℚ} {m k : ℕ}
    (q : 2*e + v = (m:ℚ)) (p : 2*e = (k:ℚ))
    (h : L = v) : L = (m:ℚ) - k := by linarith
theorem twin_group_scale {d e a t k : ℕ} (ht : 0 < t)
    (hk : 0 < k) (s : a = k*t) (f : e = a+t) (da : d ∣ a) (de : d ∣ e) :
    d ∣ t ∧ 2*d ≤ e := by
  have dt := (Nat.dvd_add_iff_right da).mpr (f ▸ de : d ∣ a+t)
  have m := Nat.le_of_dvd ht dt
  have n := Nat.le_of_dvd (show 0 < a by rw [s]; exact Nat.mul_pos hk ht) da
  exact ⟨dt, by omega⟩
theorem twin_fixed {E M : ℕ} (he : 2 ≤ E) (h : 1+2*E ≤ M) : E+3 ≤ M := by omega
theorem ramification_ratio {a b : ℕ}
    (c : 2*a ≤ a+b) (d : 2*b ≤ a+b) : a = b := by omega
end Splits

section Axis
theorem edge_bound {T L B j e r : ℚ} (ht : 0 < T) (hl : 0 < L)
    (hj : 0 < j) (he : 0 < e) (hr : 0 < r)
    (h : L*j*(r*T+e) ≤ B*r*T) : L*j < B := by
  apply lt_of_mul_lt_mul_right _ (show 0 ≤ r*T by positivity)
  have hp : 0 < L*j*e := by positivity
  linarith

theorem separated {l h B k j u b : ℕ}
    (hl : 0 < l) (hd : h ∣ l) (hw : B = h*b)
    (hv : b ∣ k) (hpos : 0 < k)
    (a : l*j < B) (c : u ≤ j) : u < k := by
  have e := Nat.le_of_dvd hl hd
  have f := Nat.le_of_dvd hpos hv
  by_contra! hk
  have d := Nat.mul_le_mul e (f.trans (hk.trans c))
  omega

theorem quotient_sum {a g m f h k d r R : ℕ} (hk : 0 < k)
    (s : d = a*(k*m)) (t : k*R = d*r)
    (u : f = m*h) :
    R*h = a*(r*f) ∧ R*g = a*(r*(g*m)) := by
  have hr : R = a*m*r := by
    apply Nat.eq_of_mul_eq_mul_left hk
    rw [t,s]
    ring
  rw [hr,u]
  constructor <;> ring

theorem unramified_axis {k m d r R e E : ℕ}
    (hk : 0 < k) (a : d = k*m) (b : k*R = d*r)
    (c : e = k*E) (v : E = 1) (w : R = 1) :
    r = 1 ∧ d = k ∧ e = d := by
  have f : m*r = 1 := Nat.eq_of_mul_eq_mul_left hk (by
    rw [← Nat.mul_assoc, ← a, ← b, w])
  have hm : m = 1 := Nat.dvd_one.mp ⟨r, f.symm⟩
  have hr : r = 1 := Nat.dvd_one.mp ⟨m, by rw [Nat.mul_comm,f]⟩
  exact ⟨hr, by simp [a,hm], by simp [a,hm,c,v]⟩

theorem reverse_degree {A B c d D : ℕ} (hc : B < c) (ha : B < A)
    (f : d*D+c = (d+1)*B) : D < B ∧ B+D < A+B := by
  have lower : D < B := by
    by_contra! h
    nlinarith [Nat.mul_le_mul_left d h]
  omega
end Axis

section Primitive
-- The two divisibilities obtained by differentiating a nonzero constant
-- difference P^(a+1) - Q^(b+1).
theorem no_parallel_cusps {P Q : ℚ[X]} {a b : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hp : P.natDegree ≠ 0) (hq : Q.natDegree ≠ 0)
    (u : P^a ∣ derivative Q) (v : Q^b ∣ derivative P) : False := by
  have hu := natDegree_le_of_dvd u (mt derivative_eq_zero.mp hq)
  have hv := natDegree_le_of_dvd v (mt derivative_eq_zero.mp hp)
  rw [natDegree_pow] at hu hv
  have h₁ := natDegree_derivative_lt hp
  have h₂ := natDegree_derivative_lt hq
  have h₃ := Nat.le_mul_of_pos_left P.natDegree ha
  have h₄ := Nat.le_mul_of_pos_left Q.natDegree hb
  omega

theorem product_support {m j n : ℕ} (hj : 5 ≤ j) (hn : 0 < n) (sz : m = j*n)
    (s : ℕ) (moved : m ≤ s+n) : m < 2*s ∧ m < s+2*n := by
  have z : 5*n ≤ m := by rw [sz];exact Nat.mul_le_mul_right n hj
  omega

theorem half_budget {m a b : ℕ} (_pos : 0 < m) (h₁ : m ≤ 2*a)
    (h₂ : m ≤ 2*b) (bd : a+b < m) : False := by omega

theorem cusp_count {r k : ℕ} (_hr : 0 < r) (budget : r*(2+k) < 4*r) :
    k ≤ 1 := by
  by_contra! h
  nlinarith

theorem binary_test : ∀ a b c d : ZMod 2,
    (a ≠ c ↔ b = d) → (0 ≠ c ↔ 0 = d) → a = b := by decide

theorem complementary_normals {V : Type*} [AddCommGroup V] [Module (ZMod 2) V]
    (p q : V →ₗ[ZMod 2] ZMod 2) (c d : ZMod 2)
    (comp : ∀ x, p x ≠ c ↔ q x = d) : p = q := by
  apply LinearMap.ext
  intro x
  have h := comp 0
  rw [map_zero, map_zero] at h
  exact binary_test (p x) (q x) c d (comp x) h

theorem complementary_of_budget {V : Type*} [Fintype V] [DecidableEq V]
    (s t : Finset V)
    (eq : s.card + t.card = Fintype.card V) (sep : Disjoint s t) :
    ∀ x, x ∈ s ↔ x ∉ t := by
  have u : s ∪ t = Finset.univ :=
    Finset.eq_univ_of_card _ (by rw [Finset.card_union_of_disjoint sep,eq])
  intro x
  refine ⟨fun a b => (Finset.disjoint_left.mp sep) a b, ?_⟩
  intro b
  have hx : x ∈ s ∪ t := by rw [u]; simp
  exact (Finset.mem_union.mp hx).resolve_right b

theorem hodge_label {p b : ℚ} (hp : 4 ≤ p) (hb : 6 ≤ b)
    (index_bound : b*p ≤ b+4*p) : False := by
  nlinarith

theorem ordered_cusp {g h k : ℕ} (locals : g = 6*h) (one : k ≤ 24*h) :
    k ≤ 4*g := by omega
end Primitive

section Matchings
variable {K : Type*} [Field K] [CharZero K]

-- G374: two distinct double roots of X^n + a X + b force a=b=0.
omit [CharZero K] in
theorem double_root {n : ℕ} (hn : 3 ≤ n) (a b x : K)
    (f : x^n+a*x+b = 0) (g : (n:K)*x^(n-1)+a = 0) :
    ((n:K)-1)*a*x+(n:K)*b = 0 := by
  have e : x^n = x^(n-1)*x := by
    rw [← pow_succ, Nat.sub_add_cancel (show 1 ≤ n by omega)]
  rw [e] at f
  linear_combination (n:K)*f - x*g

theorem two_double {n : ℕ} (hn : 3 ≤ n) {a b x y : K} (hxy : x ≠ y)
    (f : x^n+a*x+b = 0) (g : (n:K)*x^(n-1)+a = 0)
    (f' : y^n+a*y+b = 0) (g' : (n:K)*y^(n-1)+a = 0) : a = 0 ∧ b = 0 := by
  have hx := double_root hn a b x f g
  have hy := double_root hn a b y f' g'
  have h : ((n:K)-1)*a*(x-y) = 0 := by linear_combination hx - hy
  have t : (n:K) ≠ 1 := by exact_mod_cast (show n ≠ 1 by omega)
  have r := (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr hxy))).resolve_left
    (sub_ne_zero.mpr t)
  refine ⟨r, ?_⟩
  have c : (n:K) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  simpa [r,c] using hx

theorem half_obstruction {b c θ : ℚ}
    (h : 6 ≤ b) (k : 0 ≤ θ) (m : θ < 1) (c1 : c ≤ 1)
    (bound : b ≤ (4+2*θ)*c) : False := by
  nlinarith [mul_le_mul_of_nonneg_left c1 k]

theorem matching_mean {w z θ t k r α β : ℚ} (e : r = w-θ*z)
    (a : α = (1-θ)/4-k/t+β) :
    (z-w)/4 - k*z/t + β*z = α*z-r/4 := by
  rw [a,e]
  ring

-- Positivity of a two-dimensional quadratic form forces its determinant.
theorem hodge_det {a b v c : ℚ} (hv : 0 < v)
    (form : ∀ x y : ℚ, 0 ≤ a*x^2 + 2*c*v*x*y + b*v*y^2) :
    0 ≤ a ∧ 0 ≤ b ∧ c^2*v ≤ a*b := by
  have a0 : 0 ≤ a := by simpa using form 1 0
  have b0 : 0 ≤ b*v := by simpa using form 0 1
  have b1 : 0 ≤ b := nonneg_of_mul_nonneg_left b0 hv
  refine ⟨a0,b1,?_⟩
  by_cases hz : a = 0
  · have ck : c = 0 := by
      by_contra h
      have q := form (-(b+1)/(2*c)) 1
      rw [hz] at q
      have e : 2*c*v*(-(b+1)/(2*c)) = -(b+1)*v := by
        field_simp
      rw [e] at q
      linarith
    simp [hz,ck]
  · have ha := lt_of_le_of_ne a0 (Ne.symm hz)
    have q := form (c*v) (-a)
    apply le_of_mul_le_mul_left _ (show 0 < a*v by positivity)
    linarith
end Matchings

#print axioms divided_kernel
#print axioms homogeneous_degree
#print axioms homogeneous_eval
#print axioms different_coeff
#print axioms different_bound
#print axioms near_only_impossible
#print axioms exceptional_bound
#print axioms hamilton_transfer
#print axioms two_chart_bound
#print axioms principal_transport
#print axioms rotation_average
#print axioms reverse_strict
#print axioms double_axis_budget
#print axioms det_tangent
#print axioms no_transverse
#print axioms fixed_blocks
#print axioms binary_blocks
#print axioms corner_det
#print axioms corner_gap
#print axioms corner_parent
#print axioms corner_child
#print axioms betaPoly_deriv
#print axioms betaPoly_zero
#print axioms betaPoly_one
#print axioms betaPoly_ne
#print axioms twin_scale
#print axioms twin_group_scale
#print axioms twin_fixed
#print axioms ramification_ratio
#print axioms edge_bound
#print axioms separated
#print axioms quotient_sum
#print axioms unramified_axis
#print axioms reverse_degree
#print axioms no_parallel_cusps
#print axioms product_support
#print axioms half_budget
#print axioms cusp_count
#print axioms binary_test
#print axioms complementary_normals
#print axioms complementary_of_budget
#print axioms hodge_label
#print axioms ordered_cusp
#print axioms double_root
#print axioms two_double
#print axioms half_obstruction
#print axioms matching_mean
#print axioms hodge_det

end Orbits
