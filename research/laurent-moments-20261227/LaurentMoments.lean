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
open Finset
namespace LaurentMoments

open Polynomial

section Vanishing

variable {k : Type*} [Field k]

/-- Differentiation costs at most one copy of the chosen linear factor. -/
theorem derivative_factor (a : k) {P : k[X]} {m : ℕ}
    (h : (X - C a) ^ (m + 1) ∣ P) : (X - C a) ^ m ∣ derivative P := by
  obtain ⟨Q, rfl⟩ := h
  rw [derivative_mul, derivative_pow_succ]
  refine ⟨C ((m : k) + 1) * derivative (X - C a) * Q + (X - C a) * derivative Q, ?_⟩
  ring

theorem cancel_unit_at (a : k) {P Q : k[X]} {m : ℕ}
    (hu : Q.eval a ≠ 0) (h : (X - C a) ^ m ∣ Q * P) :
    (X - C a) ^ m ∣ P := by
  by_cases hp : P = 0
  · rw [hp]
    exact dvd_zero _
  have hq : Q ≠ 0 := by
    intro hq
    exact hu (by simp [hq])
  have nz := mul_ne_zero hq hp
  have hc := (le_rootMultiplicity_iff nz).mpr h
  rw [rootMultiplicity_mul nz, rootMultiplicity_eq_zero (p := Q) (x := a) hu,
      zero_add] at hc
  exact (le_rootMultiplicity_iff hp).mp hc

/-- One step of the backward order estimate in G2742. -/
theorem reverse_derivative (a : k) {P Q S : k[X]} {m : ℕ}
    (hu : Q.eval a ≠ 0) (step : derivative S = Q * P)
    (h : (X - C a) ^ (m + 1) ∣ S) : (X - C a) ^ m ∣ P := by
  apply cancel_unit_at a hu
  rw [← step]
  exact derivative_factor a h

/-- The initial estimate improves, at every index simultaneously. -/
theorem improve_order (a : k) (W Q : ℕ → k[X])
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (initial : ∀ i, (X - C a) ^ (2*i) ∣ W i) (m i : ℕ) :
    (X - C a) ^ (2*i+m) ∣ W i := by
  induction m generalizing i with
  | zero => simpa using initial i
  | succ m ih =>
    apply reverse_derivative a (hu i) (step i)
    have h := ih (i+1)
    rwa [show 2 * (i+1) + m = 2*i + m.succ + 1 by omega] at h

/-- G2742, with W indexed from the first post-forcing coefficient. -/
theorem polynomial_tail_zero (a : k) (W Q : ℕ → k[X])
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (initial : ∀ i, (X - C a) ^ (2*i) ∣ W i) (i : ℕ) : W i = 0 := by
  by_contra hn
  have h := natDegree_le_of_dvd
    (improve_order a W Q hu step initial ((W i).natDegree+1) i) hn
  rw [natDegree_pow, natDegree_X_sub_C] at h
  omega

theorem polynomial_tail_from_factors (a : k) (W Q V : ℕ → k[X]) (B F : k[X])
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (double : (X - C a)^2 ∣ F) (form : ∀ i, W i = B * F^(i+1) * V i)
    (i : ℕ) : W i = 0 := by
  apply polynomial_tail_zero a W Q hu step _ i
  intro j
  rw [form, pow_succ, pow_mul]
  exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right
    (dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd double j) _) _) _

end Vanishing


section ConstantDerivative

variable {k : Type*} [Field k]

theorem factors_constant {P Q : k[X]} {c : k} (hc : c ≠ 0)
    (h : P * Q = C c) : P.natDegree = 0 ∧ Q.natDegree = 0 := by
  have hpq : P * Q ≠ 0 := by rw [h]; exact C_ne_zero.mpr hc
  have hp : P ≠ 0 := left_ne_zero_of_mul hpq
  have hq : Q ≠ 0 := right_ne_zero_of_mul hpq
  have hdeg := congrArg natDegree h
  rw [natDegree_mul hp hq, natDegree_C] at hdeg
  omega

/-- The vanishing tail forces the first multiplier to be constant.
    B need only be nonzero in the polynomial ring. -/
theorem force_constant_multiplier (a : k) (W Q V : ℕ → k[X])
    (B F H T : k[X]) {c : k} (hc : c ≠ 0) (hb : B ≠ 0)
    (hu : ∀ i, (Q i).eval a ≠ 0)
    (step : ∀ i, derivative (W (i+1)) = Q i * W i)
    (double : (X - C a)^2 ∣ F) (form : ∀ i, W i = B * F^(i+1) * V i)
    (h : derivative (W 0) = B * (H * T - C c)) :
    H.natDegree = 0 ∧ T.natDegree = 0 := by
  rw [polynomial_tail_from_factors a W Q V B F hu step double form, map_zero] at h
  have hh := (mul_eq_zero.mp h.symm).resolve_left hb
  exact factors_constant hc (sub_eq_zero.mp hh)

theorem weighted_recurrence (F G D E T H R u : k)
    (h₁ : F * D + u * G * T = R) (h₂ : F * E = u * H * G) :
    F * (E * T + H * D) = H * R := by
  linear_combination H * h₁ + T * h₂

theorem reverse_coeff (a τ j c f : k) (hc : a * (τ - j) * c = -f) (u : k) :
    c * (a * (τ - (j-1) - 1) * u) + f * u = 0 := by
  linear_combination u * hc

theorem forcing_from_primitive (A d F G R T γ : k)
    (hf : F ≠ 0) (h : A * F * T + d * G * R = A * F) (ha : A ≠ 0) :
    A * F * ((-γ/A) * (T*F - R*G)/F^2) +
      (A+d)*G*((-γ/A) * R/F) = -γ := by
  field_simp
  linear_combination -γ * h

theorem no_constant_positive_kernel (v : ℕ → ℕ) (h : ∀ i, v (i+1) < v i) :
    False := by
  have dec (i : ℕ) : v i + i ≤ v 0 := by
    induction i with
    | zero => simp
    | succ i ih => have := h i; omega
  have := dec (v 0 + 1)
  omega

end ConstantDerivative


section Supports

/-- The two counting arguments in G2762. Variables are integers to avoid
    truncated differences. -/
theorem block_support_bound (n k b v total moved : ℤ)
    (hn : n = k*b) (hk : 2 ≤ k)
    (hm : b-1 ≤ moved-v) (hs : k*moved-2*v ≤ total) :
    n-2+(k-2)*(v-1) ≤ total := by
  have hh := mul_le_mul_of_nonneg_left hm (show 0 ≤ k by omega)
  nlinarith

theorem strict_support_no_blocks (n k b v total moved : ℤ)
    (hn : n = k*b) (hk : 2 ≤ k) (hv : 1 ≤ v)
    (hm : b-1 ≤ moved-v) (hs : k*moved-2*v ≤ total)
    (ht : total < n-2) : False := by
  have hb := block_support_bound n k b v total moved hn hk hm hs
  nlinarith

theorem boundary_split (n k b v total moved : ℤ)
    (hn : n = k*b) (hk : 2 ≤ k) (hv : 1 ≤ v)
    (hm : b-1 ≤ moved-v) (hs : k*moved-2*v ≤ total)
    (ht : total = n-2) : k = 2 ∨ v = 1 := by
  have hb := block_support_bound n k b v total moved hn hk hm hs
  by_cases he : k = 2
  · exact Or.inl he
  right
  by_contra h
  have hp := mul_pos (show 0 < k-2 by omega) (show 0 < v-1 by omega)
  omega

theorem surface_support (genus boundary n moved cycles values : ℤ)
    (rh : moved-cycles = n + 2*genus + boundary - 2)
    (strict : 2*values-cycles > 2*genus+boundary) :
    moved-2*values < n-2 := by omega

end Supports

section PairTransport

variable {D : Type*} [AddCommGroup D]

/-- Relative displacement on common fixed points telescopes. -/
theorem common_fixed_shift (a b c t : D)
    (h : a-b=t) (k : b-c=t) (r : a-c=t) : t = 0 := by
  have hh : t+t = t := calc
    t+t = (a-b)+(b-c) := by rw [h,k]
    _ = a-c := by abel
    _ = t := r
  exact add_left_cancel (show t+t = t+0 by simpa using hh)

theorem triangle_transport (a b c x y z u v w : D)
    (e : x-a = u-v) (f : y-b = v-w) (g : z-c = u-w) :
    x+y-z = a+b-c := by
  have eq : x+y-z-(a+b-c) = (x-a)+(y-b)-(z-c) := by abel
  rw [e,f,g] at eq
  exact sub_eq_zero.mp (eq.trans (by abel))

theorem normalize_defect (a b c t : D) (h : a+b-c = t) :
    (a-t)+(b-t) = c-t := by
  rw [← h]
  abel

theorem skew_difference (x y z w : D) (h : x + y = z) (k : w + z = y) :
    x = -w := by
  rw [← h] at k
  have eq : w+x = 0 := add_right_cancel (show w+x+y = 0+y by rw [add_assoc,k,zero_add])
  exact eq_neg_of_add_eq_zero_left ((add_comm x w).trans eq)

theorem gauge_independent (b₁ b₂ a₁ a₂ v w : D)
    (h : (b₁ - b₂) - (a₁ - a₂) = v - w) :
    v + a₁ - b₁ = w + a₂ - b₂ := by
  apply sub_eq_zero.mp
  calc
    _ = (v-w) - ((b₁-b₂) - (a₁-a₂)) := by abel
    _ = 0 := by rw [h, sub_self]

theorem kill_constant (b b' v t : D) (h : v+b-b' = t)
    (fix : b' = b) (zero : v = 0) : t = 0 := by
  rw [← h, fix, zero, zero_add, sub_self]

theorem sum_of_adjusted_steps (x y z r s : D)
    (h : r+x-y=0) (k : s+y-z=0) : r+s+x-z=0 := by
  calc
    _ = (r+x-y)+(s+y-z) := by abel
    _ = 0 := by rw [h,k,zero_add]

end PairTransport


section Bidegree

/-- Local contributions from G2799-G2801 versus the global bidegree.
    On each side take the union of any disjoint subcollection of components.
    The multiplicity k at the third chart has been cleared. -/
theorem intersection_gap (q k x y u v : ℤ) :
    k*((q*x+u)*y + (q*y+v)*x) - ((1+q)*k+1)*x*y =
    ((q-2)*k+(k-1))*x*y + k*(u*y+v*x) := by ring

theorem intersection_equal (q k x y u v : ℤ)
    (hq : 2 ≤ q) (hk : 1 ≤ k) (hx : 1 ≤ x) (hy : 1 ≤ y)
    (hu : 0 ≤ u) (hv : 0 ≤ v)
    (h : k*((q*x+u)*y + (q*y+v)*x) = ((1+q)*k+1)*x*y) :
    q = 2 ∧ k = 1 ∧ u = 0 ∧ v = 0 := by
  have zero := intersection_gap q k x y u v
  rw [h, sub_self] at zero
  have hk' : 0 < k := by omega
  have hx' : 0 < x := by omega
  have hy' : 0 < y := by omega
  have hq' : 0 ≤ q-2 := by omega
  have hkk : 0 ≤ k-1 := by omega
  have za : 0 ≤ ((q-2)*k+(k-1))*x*y := by positivity
  have zb : 0 ≤ k*(u*y+v*x) := by positivity
  have za' : ((q-2)*k+(k-1))*x*y = 0 := by omega
  have zb' : k*(u*y+v*x) = 0 := by omega
  have band := (mul_eq_zero.mp ((mul_eq_zero.mp za').resolve_right
    hy'.ne')).resolve_right hx'.ne'
  have rem := (mul_eq_zero.mp zb').resolve_left hk'.ne'
  have pos := mul_nonneg hq' hk'.le
  have eqk : k = 1 := by omega
  rw [eqk] at band
  have pu := mul_nonneg hu hy'.le
  have pv := mul_nonneg hv hx'.le
  have zu := (mul_eq_zero.mp (show u*y = 0 by omega)).resolve_right hy'.ne'
  have zv := (mul_eq_zero.mp (show v*x = 0 by omega)).resolve_right hx'.ne'
  exact ⟨by omega, eqk, zu, zv⟩

/-- G2802, including the last possible equality case. -/
theorem no_bidegree_split (p q l k x y u v : ℤ)
    (hp : 1 ≤ p) (hq : 2 ≤ q) (hl : 1 ≤ l) (hk : 1 ≤ k)
    (hx : 1 ≤ x) (hy : 1 ≤ y) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (sum : x+y = p*k) (extra : u+v = (q-1)*(p*l)-1)
    (h : k*((q*x+u)*y + (q*y+v)*x) = ((1+q)*k+1)*x*y) : False := by
  obtain ⟨rfl,rfl,rfl,rfl⟩ := intersection_equal q k x y u v hq hk hx hy hu hv h
  nlinarith

theorem genus_by_singularities (p q m k : ℤ) :
    let h := p*k
    let M := m+h
    let D := q*M-m-1
    let t := (q-1)*M-p-1
    h*((q-1)*(m+1)+t) + 2 - 2*D =
      2*(D-1)*(h-1)-(q+1)*h*(h-1)-k*p*(p-1) := by
  dsimp
  ring

theorem genus_after_root (p q m h : ℤ) :
    let D := q*(m+h)-m-1
    let t := (q-1)*(m+h)-p-1
    let δ := (q-1)*m-1
    q*h*((q-1)*m+t) - 2*D =
      q*(-2*D+h*((q-1)*(m+1)+t)) + (D+δ)*(q-1) := by
  dsimp
  ring

theorem total_divisor (p q l k : ℤ) :
    let m := p*l
    let h := p*k
    let D := q*(m+h)-m-1
    let t := (q-1)*(m+h)-p-1
    let δ := (q-1)*m-1
    h-(D-h)*(q*(l+k)-1)+δ*(q*l-1)+q*h*(q-1)*l+q*t*k = 0 := by
  dsimp
  ring

end Bidegree


section AxisEquations

variable {L : Type*} [Field L] [CharZero L]

theorem self_discriminant (b c : L) :
    (4*b/3)^2-4*(8*c/5)
        = 16/45*(5*b^2-18*c) := by ring

theorem plane_discriminant (b c : L) :
    (2*b^2/3-16*c/5)^2-4*(b^2/9-4*c/5)*(b^2-4*c)
         = 32*c/225*(5*b^2-18*c) := by ring

theorem same_zero (b c : L) (hc : c ≠ 0) :
    ((2*b^2/3-16*c/5)^2-4*(b^2/9-4*c/5)*(b^2-4*c) = 0) ↔
    ((4*b/3)^2-4*(8*c/5) = 0) := by
  rw [plane_discriminant, self_discriminant]
  have nz : (32*c/225 : L) ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) hc) (by norm_num)
  rw [mul_eq_zero, mul_eq_zero, or_iff_right nz, or_iff_right (by norm_num : (16/45 : L) ≠ 0)]

theorem two_factors {K : Type*} [CommRing K] (i x u : K) (hi : i^2 = -1) :
    -1 + 2*(x+3)*u - 2*(x^2+4*x+5)*u^2 =
      -(1-((1+i)*x+3+i)*u)*(1-((1-i)*x+3-i)*u) := by
  linear_combination -(x+1)^2*u^2 * hi

theorem open_factor_genus (a e : ℤ) :
    -2*a + 5*(a-1) + a-e+2 = 4*a-3-e := by ring

end AxisEquations


section BlockBounds

/-- G2824: the inequality follows from counting the diagonals at
    lambda = 0 and infinity and at the single-cycle branch values. -/
theorem no_large_blocks (q m p h n b D t : ℤ)
    (hq : 2 ≤ q) (hp : 1 ≤ p) (hm : p ≤ m) (hh : p ≤ h)
    (hn : 3 ≤ n) (hb : h+1 ≤ b)
    (d : D = q*h+(q-1)*m-1) (de : D = b*n)
    (tv : t = D-h-p) (ht : 0 < t)
    (bound : n*t ≤ 2*D-(q+1)*h) : False := by
  have cap : (q-1)*(2*h+m) ≤ 3*p+1 := by
    linarith [mul_le_mul_of_nonneg_right hn ht.le]
  by_cases eq : q = 2
  · subst q
    have step := mul_le_mul_of_nonneg_left hn (show 0 ≤ b by omega)
    linarith
  · linarith [mul_le_mul_of_nonneg_right (show 2 ≤ q-1 by omega)
        (show 0 ≤ 2*h+m by omega)]

/-- G2825a: the cast to integers keeps the strict endpoint. -/
theorem no_small_high_q (q m p h b D t Z : ℤ)
    (hq : 3 ≤ q) (hp : 1 ≤ p) (hm : p ≤ m) (hh : p ≤ h)
    (hb : 2 ≤ b) (d : D = q*h+(q-1)*m-1)
    (tv : t = D-h-p) (hz : 0 ≤ Z)
    (pos : D < q*h*b → 0 < Z)
    (bound : t*(b-1)+Z ≤ 2*h*(b-1)) : False := by
  have ge : 2*h ≤ t := by
    linarith [mul_le_mul_of_nonneg_right hq (show 0 ≤ h by omega),
      mul_le_mul_of_nonneg_right hq (show 0 ≤ m by omega)]
  have t' : t ≤ 2*h := le_of_mul_le_mul_right
    (show t*(b-1) ≤ 2*h*(b-1) by omega) (show 0 < b-1 by omega)
  have qh : h*3 ≤ q*h := by nlinarith
  have l := mul_le_mul_of_nonneg_left hb (show 0 ≤ q*h by omega)
  have pos' := pos (by omega)
  have te : t = 2*h := by omega
  rw [te] at bound
  omega

/-- G2825b, after multiplying the pole contribution by D. -/
theorem small_bucket_gap (m h b : ℤ) :
    let D := 2*h+m-1
    D*((h-1)*(b-1)+h*m-2*h*(b-1))+h*(2*h*b-D) =
      D*(h-b+1)+h*(m-1)*(D-b) := by
  dsimp
  ring

theorem no_small_short_cycle (m h b D t Z : ℤ)
    (hm : 1 ≤ m) (hh : b ≤ h) (hb : 2 ≤ b)
    (d : D = 2*h+m-1) (ht : h-1 ≤ t)
    (pole : h*(2*h*b-D) ≤ D*Z)
    (bound : t*(b-1)+h*m+Z ≤ 2*h*(b-1)) : False := by
  have hd : 0 < D := by omega
  have upper : (h-1)*(b-1)+h*m-2*h*(b-1) ≤ -Z := by
    linarith [mul_le_mul_of_nonneg_right ht (show 0 ≤ b-1 by omega)]
  have nonpos := mul_le_mul_of_nonneg_left upper hd.le
  have pos := mul_pos hd (show 0 < h-b+1 by omega)
  have rem := mul_nonneg (mul_nonneg (show 0 ≤ h by omega)
    (show 0 ≤ m-1 by omega)) (show 0 ≤ D-b by omega)
  have gap := small_bucket_gap m h b
  subst D
  dsimp at gap
  linarith only [nonpos, pole, pos, rem, gap]

theorem no_small_long_cycle (m p h b D Z : ℤ)
    (hp : 1 ≤ p) (hm : p ≤ m) (hh : p ≤ h)
    (hb : 2 ≤ b) (hd : 2*b-1 ≤ h) (d : D = 2*h+m-1)
    (hz : 0 ≤ Z) (pole : h*(2*h*b-D) ≤ D*Z)
    (bound : Z ≤ (p+1-m)*(b-1)) : False := by
  have ge : m ≤ p+1 := by
    by_contra! bad
    have neg := mul_neg_of_neg_of_pos (show p+1-m < 0 by omega)
      (show 0 < b-1 by omega)
    omega
  have hb' : 0 < 2*b-3 := by omega
  have step := mul_le_mul_of_nonneg_right hd hb'.le
  have gap := mul_nonneg (show 0 ≤ b-2 by omega) (show 0 ≤ 4*b-3 by omega)
  have base : 3*(b-1) ≤ h*(2*b-3) := by linarith
  have main : D*(2*b-3) < 3*(2*h*b-D) := by
    by_cases eq : m = p
    · linarith [mul_lt_mul_of_pos_right (show D < 3*h by omega)
        (show 0 < b by omega)]
    · have lo := mul_le_mul_of_nonneg_left hb (show 0 ≤ h by omega)
      have zero : Z = 0 := by
        rw [show p+1-m = 0 by omega, zero_mul] at bound
        omega
      rw [zero, mul_zero] at pole
      exfalso
      linarith [mul_pos (show 0 < h by omega) (show 0 < 2*h*b-D by linarith)]
  have cap : Z ≤ b-1 := by
    linarith [mul_le_mul_of_nonneg_right (show p+1-m ≤ 1 by omega)
      (show 0 ≤ b-1 by omega)]
  have lower := mul_lt_mul_of_pos_left main (show 0 < h by omega)
  have upper := mul_le_mul_of_nonneg_left (show 3*Z ≤ h*(2*b-3) by omega)
    (show 0 ≤ D by omega)
  linarith only [lower, upper, pole]

end BlockBounds


section FormalLayer

open Polynomial

variable {k : Type*} [Field k]

/-- G2837, directly with polynomial differentiation. -/
theorem jet_linearization (H K u v : k[X]) (p q j χ : k)
    (h : C p * H * derivative K - C q * derivative H * K = C χ) :
    let A := C p * H * u + derivative H * v
    let B := C q * K * u + derivative K * v
    (C p-C j)*A*derivative K + C p*H*derivative B -
      C q*K*derivative A - (C q-C j)*derivative H*B =
      C χ * ((C p + C q - C j)*u + derivative v) := by
  have dh := congrArg derivative h
  simp only [derivative_sub, derivative_mul, derivative_C, zero_mul, zero_add] at dh
  dsimp only
  simp only [derivative_add, derivative_mul, derivative_C, zero_mul, zero_add]
  linear_combination ((C p + C q - C j)*u + derivative v)*h + v*dh

variable {L : Type*} [CommRing L]

theorem log_residue_change (p q H K H' K' u v : L) :
    q*K*(p*H*u + H'*v)-p*H*(q*K*u + K'*v) =
      -(p*H*K'-q*H'*K)*v := by ring

theorem jet_residue_change (p q H K H' K' u v : L) :
    H'*(q*K*u + K'*v)-K'*(p*H*u + H'*v) =
      -(p*H*K'-q*H'*K)*u := by ring

theorem infinitesimal_invariance (p q F G Fw Gw dF dG u v : L) :
    Fw*((q*G+dG)*u+Gw*v)-Gw*((p*F+dF)*u+Fw*v) =
     -((p*F+dF)*Gw-Fw*(q*G+dG))*u := by ring

/-- G2839 before taking w-residue. D is s d/ds, W is d/dw,
    and L0 has the two derivative identities of F^a. -/
theorem residue_divergence [IsDomain L] (D W : L →+ L)
    (mD : ∀ x y, D (x*y) = D x*y+x*D y)
    (mW : ∀ x y, W (x*y) = W x*y+x*W y)
    (F G L0 p q a : L) (hF : F ≠ 0) (hp : W p = 0)
    (comm : W (D F) = D (W F))
    (hW : F * W L0 = a * L0 * W F) (hD : F * D L0 = a * L0 * D F) :
    ((p*F+D F)*W G - W F*(q*G+D G))*L0 =
      W ((p*F+D F)*G*L0) - D (G*L0*W F) -
       (p+q+p*a)*G*L0*W F := by
  have cross : D F * W L0 = W F * D L0 := by
    apply mul_left_cancel₀ hF
    linear_combination (D F)*hW - (W F)*hD
  simp only [mW, mD, map_add, hp, comm]
  linear_combination -(p*G)*hW - G*cross

/-- The free boundary coefficient of G2846, with denominators cleared. -/
theorem boundary_coefficient (n θ E a b r k : L)
    (h : (a+b*θ)*r = E-θ) :
    n*(E-a*k)-n*θ*(b*k+1) = n*(a+b*θ)*(r-k) := by
  linear_combination -n*h

theorem matching_high_term (H K H' K' p q T v v' : L)
    (hv : p * H * v' = T * H' * v) :
    p*H*(T*K'*v-q*K*v') = T*(p*H*K'-q*H'*K)*v := by
  linear_combination -(q*K)*hv

theorem first_shift_identity (p q n r j : ℤ)
    (h : n*(p+q-j) = p*r) :
    j+p*(r-1) = q+(n-1)*(p+q-j) := by
  linear_combination -h

end FormalLayer


/- Arithmetic of (2873)–(2891).  The annular model and the geometric
hypotheses on g and the active components are inputs to these lemmas. -/

theorem terminal_coprime (a m r : ℕ) (hr : r + 1 = a * m) : r.Coprime m := by
  let c := r.gcd m
  have hr' : c ∣ r := Nat.gcd_dvd_left _ _
  have hm : c ∣ m := Nat.gcd_dvd_right _ _
  have h : c ∣ r + 1 := hr.symm ▸ dvd_mul_of_dvd_right hm a
  have h1 := Nat.dvd_sub h hr'
  rw [Nat.add_sub_cancel_left] at h1
  exact Nat.eq_one_of_dvd_one h1

theorem terminal_rotation (a m r L g : ℕ) (hr : r + 1 = a * m)
    (hg : g ∣ r * L) (hf : g.Coprime L) : g ∣ r ∧ g.Coprime m := by
  have h : g ∣ r := hf.dvd_of_dvd_mul_left (by rw [Nat.mul_comm]; exact hg)
  exact ⟨h, (terminal_coprime a m r hr).of_dvd_left h⟩

theorem terminal_boundary_gcd (a m r L g ell : ℕ) (hr : r + 1 = a * m)
    (he : g * ell = r * L) (hf : g.Coprime L) : ell.gcd m = L.gcd m := by
  have hg := (terminal_rotation a m r L g hr (by rw [← he]; exact dvd_mul_right _ _) hf).2
  calc
    ell.gcd m = (g * ell).gcd m := (hg.gcd_mul_left_cancel ell).symm
    _ = L.gcd m := by rw [he]; exact (terminal_coprime a m r hr).gcd_mul_left_cancel L

theorem terminal_cycles (d ell m : ℕ) (he : d ∣ ell) (hm : d ∣ m) :
    d * (ell / d).gcd (m / d) = ell.gcd m := by
  rw [← Nat.gcd_mul_left, Nat.mul_div_cancel' he, Nat.mul_div_cancel' hm]

theorem active_component_index {D b : ℕ} (hu : b ∣ D) (hl : D ≤ b) (hp : 0 < D) :
    b = D := by
  exact Nat.le_antisymm (Nat.le_of_dvd hp hu) hl

theorem terminal_square (p q m r L g ell D : ℕ) (hr : r + 1 = (p + q) * m)
    (he : g * ell = r * L) (hf : g.Coprime L) (hpq : g ∣ p ∨ g ∣ q)
    (hd : D ∣ ell.gcd m) : D ∣ L ∧ D ^ 2 ∣ p * q * m * L / g := by
  rw [terminal_boundary_gcd (p + q) m r L g ell hr he hf] at hd
  have hm := hd.trans (Nat.gcd_dvd_right L m)
  have hl := hd.trans (Nat.gcd_dvd_left L m)
  have hg : g ∣ p * q := hpq.elim (fun h => dvd_mul_of_dvd_left h _)
    (fun h => dvd_mul_of_dvd_right h _)
  refine ⟨hl, Nat.dvd_div_of_mul_dvd ?_⟩
  rw [pow_two, Nat.mul_assoc (p * q) m L]
  exact Nat.mul_dvd_mul hg (Nat.mul_dvd_mul hm hl)

theorem terminal_sheet_difference (p q m L g ell k b r : ℤ)
    (he : g * ell = r * L) (hk : g * k = p * q * m * L)
    (hb : g * b = L * (p * q * m - r)) (hg : g ≠ 0) : k = b + ell := by
  apply mul_left_cancel₀ hg
  rw [hk, mul_add, hb, he]
  ring

#print axioms derivative_factor
#print axioms cancel_unit_at
#print axioms reverse_derivative
#print axioms improve_order
#print axioms polynomial_tail_zero
#print axioms polynomial_tail_from_factors
#print axioms factors_constant
#print axioms force_constant_multiplier
#print axioms weighted_recurrence
#print axioms reverse_coeff
#print axioms forcing_from_primitive
#print axioms no_constant_positive_kernel
#print axioms block_support_bound
#print axioms strict_support_no_blocks
#print axioms boundary_split
#print axioms surface_support
#print axioms common_fixed_shift
#print axioms triangle_transport
#print axioms normalize_defect
#print axioms skew_difference
#print axioms gauge_independent
#print axioms kill_constant
#print axioms sum_of_adjusted_steps
#print axioms intersection_gap
#print axioms intersection_equal
#print axioms no_bidegree_split
#print axioms genus_by_singularities
#print axioms genus_after_root
#print axioms total_divisor
#print axioms self_discriminant
#print axioms plane_discriminant
#print axioms same_zero
#print axioms two_factors
#print axioms open_factor_genus
#print axioms no_large_blocks
#print axioms no_small_high_q
#print axioms small_bucket_gap
#print axioms no_small_short_cycle
#print axioms no_small_long_cycle
#print axioms jet_linearization
#print axioms log_residue_change
#print axioms jet_residue_change
#print axioms infinitesimal_invariance
#print axioms residue_divergence
#print axioms boundary_coefficient
#print axioms matching_high_term
#print axioms first_shift_identity
#print axioms terminal_coprime
#print axioms terminal_rotation
#print axioms terminal_boundary_gcd
#print axioms terminal_cycles
#print axioms active_component_index
#print axioms terminal_square
#print axioms terminal_sheet_difference

end LaurentMoments
