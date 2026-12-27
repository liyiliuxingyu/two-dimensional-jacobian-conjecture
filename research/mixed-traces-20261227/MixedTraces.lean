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
namespace MixedTraces

section Rotation

theorem order_to_zero {N m H c b : ℤ}
    (h : m*(c-1) ≤ N*c-H) (hb : N*c-H ≤ b) (hNm : m ≤ N) (hN : 0 ≤ N) :
    m*(H-N) ≤ (N-m)*b := by
  have hn := mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr hNm)
  have p := mul_le_mul_of_nonneg_left h hN
  nlinarith

theorem weight_lower {N r δ H : ℤ}
    (hN : 1 ≤ N) (hr : 1 ≤ r) (hδ : 1 ≤ δ)
    (hh : (N*r+1)*δ ≤ H) : N*(δ-1) < H-N := by
  have hnr : N ≤ N*r := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hnr (by omega : 0 ≤ δ)]

theorem strict_order {d n N m b H δ : ℤ}
    (hd : 1 ≤ d) (hn : 1 ≤ n) (hN : 1 ≤ N) (hδ : 2 ≤ δ)
    (hm : m=d*n+2) (hl : N*(δ-1) < H-N)
    (hb : m*(H-N) ≤ d*b) : n*N*(δ-1) < b := by
  have hp : 0 < N*(δ-1) := mul_pos (by omega) (by omega)
  have hdn := mul_pos (show 0 < d by omega) (show 0 < n by omega)
  have hm0 : 0 < m := by omega
  have hh := mul_lt_mul_of_pos_left hl hm0
  have hc : d*(n*N*(δ-1)) < d*b := by
    rw [hm] at hh hb
    nlinarith
  exact lt_of_mul_lt_mul_left hc (by omega)

theorem enough_rotations {s δ : ℤ} (hs : 3 ≤ s) (hδ : 2 ≤ δ) :
    δ ≤ (s-1)*(δ-1) := by
  nlinarith [mul_nonneg (show 0 ≤ s-3 by omega) (show 0 ≤ δ-1 by omega)]

theorem incompatible_norm {s δ n N b : ℤ}
    (hs : 3 ≤ s) (hδ : 2 ≤ δ) (hn : 1 ≤ n) (hN : 1 ≤ N)
    (hl : n*N*(δ-1) < b) (hu : (s-1)*b ≤ (n*N+1-s)*δ) : False := by
  have p := mul_pos (show 0 < n by omega) (show 0 < N by omega)
  have h1 := mul_lt_mul_of_pos_left hl (show 0 < s-1 by omega)
  have h2 := mul_le_mul_of_nonneg_left (enough_rotations hs hδ) p.le
  have h3 := mul_pos (show 0 < s-1 by omega) (show 0 < δ by omega)
  nlinarith

theorem rotation_obstruction {s δ n d N H r c b : ℤ}
    (hs : 3 ≤ s) (hδ : 2 ≤ δ) (hn : 1 ≤ n) (hN : 1 ≤ N)
    (hd : 1 ≤ d) (hr : 1 ≤ r) (eq : N=d*n+2+d)
    (hh : (N*r+1)*δ ≤ H) (hc : (d*n+2)*(c-1) ≤ N*c-H)
    (hb : N*c-H ≤ b) (hu : (s-1)*b ≤ (n*N+1-s)*δ) : False := by
  have hl := weight_lower hN hr (by omega) hh
  have hl' := order_to_zero hc hb (by omega) (by omega)
  rw [show N-(d*n+2) = d by omega] at hl'
  exact incompatible_norm hs hδ hn hN (strict_order hd hn hN hδ rfl hl hl') hu

end Rotation


section WeakerChart

theorem odd_length (d n : ℤ) : (d*n*(n+1)+2*n+1)%2 = 1 := by
  rcases show n%2 = 0 ∨ n%2 = 1 by omega with h|h
  · have e : n = 2*(n/2) := by omega
    have : d*n*(n+1)+2*n+1 = 2*(d*(n/2)*(n+1)+n)+1 := by
      linear_combination d*(n+1)*e
    omega
  · have e : n+1 = 2*((n+1)/2) := by omega
    have : d*n*(n+1)+2*n+1 = 2*(d*n*((n+1)/2)+n)+1 := by
      linear_combination d*n*e
    omega

theorem three_forces_three {d n : ℤ} (h : 3 ∣ d*n*(n+1)+2*n+1) :
    n%3 = 1 ∧ d%3 = 0 := by
  rcases h with ⟨z,hz⟩
  let k := n/3
  rcases show n=3*k ∨ n=3*k+1 ∨ n=3*k+2 by dsimp [k]; omega with h|h|h
  · have : 3*z = 3*(d*k*(n+1)+2*k)+1 := by
      linear_combination -hz + (d*(n+1)+2)*h
    omega
  · have : 3*z = 3*(d*(k*(n+1)+k)+2*k+1) + 2*d := by
      linear_combination -hz + (d*(n+1)+d+2)*h
    omega
  · have : 3*z = 3*(d*n*(k+1)+2*k+1) + 2 := by
      linear_combination -hz + (d*n+2)*h
    omega

theorem weaker_order_factor {s δ d : ℤ} (hd : 1 ≤ d)
    (step : s=3 ∨ 5 ≤ s) (h3 : s=3 → 3 ≤ d) (hδ : s ≤ δ) :
    (d+1)*δ ≤ (s-1)*d*(δ-1) := by
  rcases step with h|h
  · have hp := mul_nonneg (show 0 ≤ d-1 by omega) (show 0 ≤ δ-3 by omega)
    have hh := h3 h
    rw [h]
    nlinarith
  · have hp : 2*(d+1) ≤ (s-1)*d := by
      nlinarith [mul_nonneg (show 0 ≤ s-5 by omega) (show 0 ≤ d by omega)]
    have ht := mul_le_mul_of_nonneg_right hp (show 0 ≤ δ-1 by omega)
    nlinarith [mul_nonneg (show 0 ≤ d+1 by omega) (show 0 ≤ δ-2 by omega)]

theorem weaker_order_norm {s δ n d N H b : ℤ}
    (hs : 3 ≤ s) (hδ : s ≤ δ) (hn : 1 ≤ n) (hd : 1 ≤ d) (hN : 1 ≤ N)
    (hh : N*(δ-1) < H-N) (hb : (d*n+1)*(H-N) ≤ (d+1)*b)
    (ha : (d+1)*δ ≤ (s-1)*d*(δ-1))
    (hu : (s-1)*b ≤ (n*N+1-s)*δ) : False := by
  have hd1 : 0 < d+1 := by omega
  have hp := mul_pos (show 0 < d by omega) (show 0 < n by omega)
  have hhp := mul_pos (show 0 < N by omega) (show 0 < δ-1 by omega)
  have h1 := mul_lt_mul_of_pos_left hh hp
  have h2 : d*n*(N*(δ-1)) < (d+1)*b := by nlinarith
  have h3 := mul_lt_mul_of_pos_left h2 (show 0 < s-1 by omega)
  have h4 := mul_le_mul_of_nonneg_left ha
    (mul_nonneg (show 0 ≤ n by omega) (show 0 ≤ N by omega))
  have h5 := mul_le_mul_of_nonneg_left hu hd1.le
  have h6 := mul_pos hd1 (mul_pos (show 0 < s-1 by omega) (show 0 < δ by omega))
  nlinarith

end WeakerChart


section Blocks

theorem remaining_ramification {c l R : ℤ}
    (h : 2*c-2=(c-1)+(c-1-l)+R) : R=l := by omega

theorem too_little_ramification {v h l c : ℤ} (hv : 1 ≤ v) (hh : 2 ≤ h)
    (hl : 0 ≤ l) (hc : c=v*(1+h*l)) : 2*l < c := by
  have t : 0 ≤ h*l := mul_nonneg (by omega) hl
  have r : 1+h*l ≤ c := by nlinarith
  nlinarith

theorem uniform_fiber_cost {n c r : ℤ} (hn : 0 ≤ n) (hr : 2 ≤ r)
    (he : c=n*r) : c ≤ 2*(c-n) := by nlinarith

theorem no_extra_fiber {c v h l n r : ℤ}
    (hv : 1 ≤ v) (hh : 2 ≤ h) (hl : 0 ≤ l) (hc : c=v*(1+h*l))
    (hn : 0 ≤ n) (hr : 2 ≤ r) (he : c=n*r) (hu : c-n ≤ l) : False := by
  have := too_little_ramification hv hh hl hc
  have := uniform_fiber_cost hn hr he
  omega

theorem covering_gap {D K b : ℤ} (hD : 2*b+1 ≤ D) (hb : K ≤ b)
    (ht : D-K ≤ b-1) : False := by omega

theorem proper_divisor_bound {b D k : ℤ}
    (ht : D-k ≤ b-1) (hf : 2*b ≤ k) : 2*(D-k) < k := by
  omega

theorem odd_block_bound {b D k : ℤ}
    (ht : D-k ≤ b-1) (hf : 3*b ≤ k) : 3*(D-k) < k := by omega

theorem high_transitivity_range {D M E : ℤ}
    (hD : M-E+2 ≤ D) (hm : 5*E ≤ 2*M+4) : E ≤ 2*(D-E) := by omega

theorem leading_high_transitivity {n m N M K : ℤ}
    (hn : 1 ≤ n) (hm : 4 ≤ m) (hu : N ≤ 2*m-2)
    (hl : n*m^2 ≤ M) (hk : K=N*n+1) : 7*K ≤ 3*M+6 := by
  have hb : 7*N+6 ≤ 3*m^2 := by nlinarith [sq_nonneg (m-4)]
  have hp := mul_le_mul_of_nonneg_left hb (show 0 ≤ n by omega)
  nlinarith

theorem relative_difference {a b c u d x y z : ℤ}
    (h1 : a+b-c=d) (h2 : u+c-b=d)
    (h3 : x-y=a-d) (h4 : y-z=b-d) :
    a+u=2*d ∧ x-z=c-d := by constructor <;> omega

theorem relative_gauge {s t a b u v : ℤ} (h : (a-b)-(u-v)=s-t) :
    s+u-a=t+v-b := by omega

end Blocks


section RotationalOrbits

theorem scale_denominator {d φ g A B u : ℕ} (hg : 0 < g)
    (eq : g=A*B) (hB : u ∣ B) (h : g*φ ∣ u*d) : A*φ ∣ d := by
  have hp : 0 < B := by
    by_contra! hu
    have : B = 0 := by omega
    rw [this, mul_zero] at eq
    omega
  have ha : g*φ ∣ B*d := dvd_trans h (Nat.mul_dvd_mul_right hB d)
  rw [eq, show A*B*φ = B*(A*φ) by ring] at ha
  exact Nat.dvd_of_mul_dvd_mul_left hp ha

theorem fixed_orbit_term {b l r d m : ℕ} (he : b=l*r) (hr : r ∣ d) :
    b ∣ l*d*m := by
  rw [he]
  exact dvd_mul_of_dvd_left (Nat.mul_dvd_mul_left l hr) _

theorem orbit_sum {b : ℕ} {s : Finset ℕ} {f : ℕ → ℕ}
    (hf : ∀ i ∈ s, b ∣ f i) : b ∣ ∑ i ∈ s, f i := by
  exact Finset.dvd_sum hf

theorem fixed_direction {b A φ N d M V : ℕ}
    (hN : b ∣ A*N) (hv : b ∣ V) (hm : b ∣ d*M)
    (he : N=φ+d*M+V) (ho : A*φ ∣ d) : b ∣ d := by
  rw [he, mul_add, mul_add] at hN
  have ht := (Nat.dvd_add_left (dvd_mul_of_dvd_right hv A)).mp hN
  exact dvd_trans ((Nat.dvd_add_left (dvd_mul_of_dvd_right hm A)).mp ht) ho

theorem orbit_row {q t b A N L B : ℕ}
    (hb : 0 < b) (hq : q=b*t) (hd : b ∣ A*N)
    (he : B*(A*N)=q*L) : B ∣ t*L := by
  obtain ⟨r,hr⟩ := hd
  use r
  apply Nat.eq_of_mul_eq_mul_left hb
  rw [hr,hq] at he
  calc b*(t*L) = b*t*L := by ring
       _ = B*(b*r) := he.symm
       _ = b*(B*r) := by ring

theorem reduced_period {u v w t : ℕ} (hw : 0 < w) (hc : Nat.Coprime u v)
    (h : w*u ∣ t*(w*v)) : u ∣ t := by
  rw [show t*(w*v) = w*(t*v) by ring] at h
  exact hc.dvd_of_dvd_mul_right (Nat.dvd_of_mul_dvd_mul_left hw h)

theorem fixed_leaf_length {b q t c l : ℕ} (hb : 0 < b)
    (h : q=b*c) (he : q=l*t) (hl : b ∣ l) (hc : c ∣ t) : t = c := by
  have hd : t ∣ c := by
    obtain ⟨k,hk⟩ := hl
    use k
    apply Nat.eq_of_mul_eq_mul_left hb
    rw [← h,he,hk]
    ring
  exact Nat.dvd_antisymm hd hc

theorem attained_minimum {s : Finset ℕ} {t : ℕ → ℕ} {c i : ℕ}
    (hi : i ∈ s) (he : t i=c) (ha : ∀ j ∈ s, c ∣ t j)
    (hp : ∀ j ∈ s, 0 < t j) :
    (∃ j ∈ s, t j = c) ∧ (∀ j ∈ s, c ≤ t j) ∧
    (∀ a : ℕ, (∀ j ∈ s, a ∣ t j) ↔ a ∣ c) := by
  refine ⟨⟨i,hi,he⟩,fun j hj => Nat.le_of_dvd (hp j hj) (ha j hj),?_⟩
  intro a
  exact ⟨fun h => he ▸ h i hi,fun h j hj => dvd_trans h (ha j hj)⟩

end RotationalOrbits


section AxisTree

theorem subtree_extremes {N e t φ d R : ℤ}
    (hφ : φ = N-t*d) (hr : N=e+(t-1)*d+R)
    (hp : 0 ≤ R) (hu : φ ≤ d) :
    e ≤ 2*d := by nlinarith

theorem branching_bound {N e d t R : ℤ}
    (ht : 1 ≤ t) (hn : N=e+(t-1)*d+R)
    (hd : e ≤ 2*d) (hr : 0 ≤ R) : (t+1)*e ≤ 2*N := by
  nlinarith [mul_le_mul_of_nonneg_left hd (by omega : 0 ≤ t-1)]

theorem contact_update {N φ L d M h : ℤ}
    (he : N=φ+d*M+L) : N-(L+h*d)=φ+d*(M-h) := by
  rw [he]; ring

theorem recover_orders {N L D M φ d : ℚ}
    (he : N=φ+d*M+L) (hd : d=D*φ)
    (hp : 0 < D) (hm : 0 < M) : φ=(N-L)/(1+D*M) := by
  apply (eq_div_iff (by positivity : 1+D*M ≠ 0)).mpr
  rw [he,hd]; ring

theorem children_size {φ d M s w : ℤ}
    (he : M=s*w) : φ+d*M=s*(φ+d*w)-(s-1)*φ := by
  rw [he]; ring

theorem cycle_lift {φ D w r s : ℤ} (hr : r=1+D*w) :
    φ*(1+D*(s*w))=φ*(s*(r-1)+1) := by rw [hr]; ring

theorem min_bound {t E N : ℤ} (ht : 4 ≤ t) (he : 0 ≤ E)
    (hb : (t+1)*E ≤ 2*N) : 5*E ≤ 2*N := by
  nlinarith [mul_nonneg (show 0 ≤ t-4 by omega) he]

theorem scale_divisibility {d φ L N M x : ℕ}
    (hφ : x ∣ φ) (hd : φ ∣ d) (hL : x ∣ L)
    (he : N=φ+d*M+L) : x ∣ N := by
  rw [he]
  exact dvd_add (dvd_add hφ (dvd_mul_of_dvd_left (dvd_trans hφ hd) M)) hL

theorem recover_divisibility {d φ L N M x : ℕ}
    (hN : x ∣ N) (hd : x ∣ d) (hL : x ∣ L)
    (he : N=φ+d*M+L) : x ∣ φ := by
  rw [he] at hN
  exact (Nat.dvd_add_left (dvd_mul_of_dvd_left hd M)).mp ((Nat.dvd_add_left hL).mp hN)

theorem fixed_point_count {u E n t : ℤ}
    (h1 : u = n-E) (h2 : n=1+t*(E-1)) :
    u=(t-1)*(E-1) := by rw [h1,h2]; ring

theorem strict_period {a b c : ℕ} (ha : a>0) (hb : b>1) (hc : c=a*b) :
    a < c := by rw [hc]; nlinarith

theorem derivative_order {k ν M d h j : ℚ}
    (hν : 0 < ν) (hh : 0 < h) (he : k*h=d*j) :
    k*(M/ν)=j*(d/(ν*h))*M := by
  field_simp
  nlinarith [congrArg (fun x => x*M) he]

end AxisTree


section PolynomialReduction

open Polynomial

variable {K : Type*} [Field K]

theorem ramified_pullback {P Q : Polynomial K} {a x : K}
    (hc : eval a (derivative P)=0) (hx : eval x Q=a) :
    eval x (derivative (P.comp Q))=0 := by
  rw [derivative_comp, eval_mul, eval_comp, hx, hc, mul_zero]

theorem critical_fiber_singleton {P Q : Polynomial K} {a x y : K}
    (hi : ∀ s t : K, eval s (derivative (P.comp Q)) = 0 →
          eval t (derivative (P.comp Q)) = 0 →
          eval s (P.comp Q) = eval t (P.comp Q) → s=t)
    (hc : eval a (derivative P)=0) (hx : eval x Q=a) (hy : eval y Q=a) :
    x=y := by
  apply hi x y (ramified_pullback hc hx) (ramified_pullback hc hy)
  rw [eval_comp,eval_comp,hx,hy]

theorem pure_power_regular {Q : Polynomial K} {a b c x : K}
    {n : ℕ} (hp : c ≠ 0) (hc : (n : K) ≠ 0)
    (hQ : Q=C a + C c*(X-C b)^n)
    (hx : x ≠ b) : eval x (derivative Q) ≠ 0 := by
  rw [hQ, derivative_add, derivative_C, zero_add, derivative_mul, derivative_C, zero_mul,
      zero_add, derivative_pow, derivative_sub, derivative_X, derivative_C, sub_zero,
      mul_one, eval_mul, eval_C, eval_mul, eval_C, eval_pow, eval_sub, eval_X, eval_C]
  exact mul_ne_zero hp (mul_ne_zero hc (pow_ne_zero _ (sub_ne_zero.mpr hx)))

theorem incompatible_ramification {P Q : Polynomial K} {x y a b : K}
    (hi : ∀ s t : K, eval s (derivative (P.comp Q)) = 0 →
          eval t (derivative (P.comp Q)) = 0 →
          eval s (P.comp Q) = eval t (P.comp Q) → s=t)
    (hc : eval a (derivative P)=0) (hb : eval b Q=a)
    (ho : ∀ z : K, eval z (derivative (P.comp Q))=0 → z ≠ b →
          eval (eval z Q) (derivative P)=0)
    (hs : ∀ u : K, eval u (derivative P)=0 → u=a)
    (hx : eval x (derivative (P.comp Q))=0)
    (hy : eval y (derivative (P.comp Q))=0)
    (hne : x≠y) : False := by
  have obtain_eq (z : K) (hz : eval z (derivative (P.comp Q))=0) : z=b := by
    by_cases h : z=b
    · exact h
    · exact critical_fiber_singleton hi hc (hs _ (ho z hz h)) hb
  exact hne ((obtain_eq x hx).trans (obtain_eq y hy).symm)

end PolynomialReduction


section Indecomposability
open Polynomial
variable {K : Type*} [Field K] [CharZero K] [IsAlgClosed K]

omit [CharZero K] in
theorem one_point_fiber {Q : Polynomial K} {a b : K} (hq : 0 < Q.natDegree)
    (hs : ∀ z : K, eval z Q=a → z=b) :
    ∃ c : K, c ≠ 0 ∧ Q=C a + C c*(X-C b)^Q.natDegree := by
  have hpos : 0 < (Q-C a).natDegree := by rw [natDegree_sub_C]; exact hq
  have hn := ne_zero_of_natDegree_gt hpos
  have hspl := IsAlgClosed.splits (Q-C a)
  have he := hspl.eq_prod_roots
  have hm : ∀ z ∈ (Q-C a).roots, z=b := by
    intro z hz
    have hh : eval z (Q-C a) = 0 := (mem_roots hn).mp hz
    rw [eval_sub,eval_C] at hh
    exact hs z (sub_eq_zero.mp hh)
  rw [Multiset.eq_replicate_of_mem hm, Multiset.map_replicate, Multiset.prod_replicate,
      ← hspl.natDegree_eq_card_roots, natDegree_sub_C] at he
  exact ⟨(Q-C a).leadingCoeff,leadingCoeff_ne_zero.mpr hn,by rw [← he]; ring⟩

theorem exists_critical (P : Polynomial K) (h : 1 < P.natDegree) :
    ∃ x : K, eval x (derivative P) = 0 := by
  have hp : 0 < (derivative P).natDegree := by rw [natDegree_derivative]; omega
  exact IsAlgClosed.exists_root _ (natDegree_pos_iff_degree_pos.mp hp).ne'

theorem critical_inner_shape {P Q : Polynomial K} {a : K}
    (hi : ∀ s t : K, eval s (derivative (P.comp Q)) = 0 →
       eval t (derivative (P.comp Q)) = 0 →
       eval s (P.comp Q) = eval t (P.comp Q) → s=t)
    (hq : 1 < Q.natDegree) (ha : eval a (derivative P)=0) :
    ∃ b : K, eval b Q=a ∧ ∀ z : K, eval z (derivative Q)=0 → z=b := by
  have hp : 0 < (Q-C a).natDegree := by rw [natDegree_sub_C]; omega
  obtain ⟨b,hb⟩ := IsAlgClosed.exists_root _ (natDegree_pos_iff_degree_pos.mp hp).ne'
  change eval b (Q-C a)=0 at hb
  rw [eval_sub,eval_C,sub_eq_zero] at hb
  have hs : ∀ z : K, eval z Q=a → z=b :=
    fun _ hz => critical_fiber_singleton hi ha hz hb
  obtain ⟨c,hc,he⟩ := one_point_fiber (by omega : 0 < Q.natDegree) hs
  refine ⟨b,hb,?_⟩
  intro z hz
  by_contra hn
  exact pure_power_regular hc (Nat.cast_ne_zero.mpr (by omega)) he hn hz

theorem no_composition_of_distinct_critical_values
    {P Q : Polynomial K} {x y : K}
    (hi : ∀ s t : K, eval s (derivative (P.comp Q)) = 0 →
       eval t (derivative (P.comp Q)) = 0 →
       eval s (P.comp Q) = eval t (P.comp Q) → s=t)
    (hp : 1 < P.natDegree) (hq : 1 < Q.natDegree)
    (hx : eval x (derivative (P.comp Q))=0)
    (hy : eval y (derivative (P.comp Q))=0) (hne : x≠y) : False := by
  obtain ⟨a,ha⟩ := exists_critical P hp
  obtain ⟨w,hw⟩ := exists_critical Q hq
  obtain ⟨b,hb,hzero⟩ := critical_inner_shape hi hq ha
  have hs (u : K) (hu : eval u (derivative P)=0) : u=a := by
    obtain ⟨b',hb',hz⟩ := critical_inner_shape hi hq hu
    have eb : b'=b := (hz w hw).symm.trans (hzero w hw)
    rw [← hb',eb,hb]
  have ho (z : K) (hz : eval z (derivative (P.comp Q))=0) (hn : z≠b) :
      eval (eval z Q) (derivative P)=0 := by
    rw [derivative_comp,eval_mul,eval_comp] at hz
    exact (mul_eq_zero.mp hz).resolve_left (fun h => hn (hzero z h))
  exact incompatible_ramification hi ha hb ho hs hx hy hne

end Indecomposability


section IntegralCritical

open Polynomial
variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem product_derivative (N n : ℕ) (hN : 0 < N) :
    derivative ((X : K[X]) * (1-X^N)^(n+1)) =
    (1 + C (((n+1 : ℕ) : K)*(N : K))) * (1-X^N)^(n+1) -
    C (((n+1 : ℕ) : K)*(N : K)) * (1-X^N)^n := by
  rw [derivative_mul, derivative_X, derivative_pow, derivative_sub, derivative_one,
      derivative_X_pow, Nat.add_sub_cancel, map_mul, pow_succ]
  have hx : X * (X : K[X])^(N-1) = X^N := by
    rw [← pow_succ',Nat.sub_add_cancel hN]
  linear_combination -(C (((n+1 : ℕ) : K)) * C (N : K) * (1-X^N)^n) * hx

theorem integral_separates (N n : ℕ) (hN : 0 < N) {P : Polynomial K}
    {x y c : K} (hc : c ≠ 0) (hd : derivative P = C c * (1-X^N)^n)
    (hx : x^N=1) (hy : y^N=1) (he : eval x P=eval y P) : x=y := by
  induction n generalizing P c with
  | zero =>
    rw [pow_zero,mul_one] at hd
    have hh : derivative (P-C c*X)=0 := by
      rw [derivative_sub,derivative_mul,derivative_C,derivative_X,hd]; ring
    have hq := eq_C_of_derivative_eq_zero hh
    have hx' := congrArg (eval x) hq
    have hy' := congrArg (eval y) hq
    simp only [eval_sub,eval_mul,eval_C,eval_X] at hx' hy'
    apply mul_left_cancel₀ hc
    rw [he] at hx'
    exact sub_right_inj.mp (hx'.trans hy'.symm)
  | succ n ih =>
    let t : K := ((n+1 : ℕ) : K) * (N : K)
    have ht : t ≠ 0 := mul_ne_zero (Nat.cast_ne_zero.mpr (by omega))
      (Nat.cast_ne_zero.mpr (by omega))
    let Q := (1+C t)*P - C c*(X*(1-X^N)^(n+1))
    have hQ : derivative Q=C (c*t)*(1-X^N)^n := by
      dsimp [Q]
      rw [derivative_sub, derivative_mul, derivative_add, derivative_one, derivative_C,
          derivative_mul, derivative_C, hd, product_derivative N n hN, map_mul]
      dsimp [t]; simp only [map_mul]; ring
    apply ih (mul_ne_zero hc ht) hQ
    simp [Q,hx,hy,he]

variable [IsAlgClosed K]

theorem another_root_of_unity (N : ℕ) (hn : 1 < N) :
    ∃ z : K, z^N=1 ∧ z≠1 := by
  by_contra! hall
  have hdeg : 0 < ((X : K[X])^N).natDegree := by rw [natDegree_X_pow]; omega
  have h : ∀ z : K, eval z ((X : K[X])^N) = 1 → z=1 := by
    simpa only [eval_pow,eval_X] using hall
  obtain ⟨c,hc,he⟩ := one_point_fiber hdeg h
  rw [natDegree_X_pow] at he
  have hreg := pure_power_regular hc (Nat.cast_ne_zero.mpr (by omega)) he zero_ne_one
  rw [derivative_X_pow,eval_mul,eval_pow,eval_X,zero_pow (by omega),mul_zero] at hreg
  exact hreg rfl

theorem integral_indecomposable {P Q : Polynomial K} {N n : ℕ}
    (hN : 1 < N) (hn : 0 < n)
    (hd : derivative (P.comp Q) = (1-X^N)^n) :
    P.natDegree ≤ 1 ∨ Q.natDegree ≤ 1 := by
  by_contra! h
  have eq (z : K) : eval z (derivative (P.comp Q)) = 0 ↔ z^N=1 := by
    rw [hd,eval_pow,eval_sub,eval_one,eval_pow,eval_X]
    constructor
    · intro hz
      exact (sub_eq_zero.mp (by_contra fun h' => pow_ne_zero n h' hz)).symm
    · intro hz
      rw [hz,sub_self,zero_pow hn.ne']
  have hw : derivative (P.comp Q) = C (1:K) * (1-X^N)^n := by simp [hd]
  obtain ⟨z,hz,hnz⟩ := another_root_of_unity (K:=K) N hN
  exact no_composition_of_distinct_critical_values
    (fun x y hx hy he => integral_separates N n (by omega) one_ne_zero hw
      ((eq x).mp hx) ((eq y).mp hy) he)
    h.1 h.2 ((eq z).mpr hz) ((eq 1).mpr (one_pow N)) hnz

end IntegralCritical

#print axioms order_to_zero
#print axioms weight_lower
#print axioms strict_order
#print axioms enough_rotations
#print axioms incompatible_norm
#print axioms rotation_obstruction
#print axioms odd_length
#print axioms three_forces_three
#print axioms weaker_order_factor
#print axioms weaker_order_norm
#print axioms remaining_ramification
#print axioms too_little_ramification
#print axioms uniform_fiber_cost
#print axioms no_extra_fiber
#print axioms covering_gap
#print axioms proper_divisor_bound
#print axioms odd_block_bound
#print axioms high_transitivity_range
#print axioms leading_high_transitivity
#print axioms relative_difference
#print axioms relative_gauge
#print axioms scale_denominator
#print axioms fixed_orbit_term
#print axioms orbit_sum
#print axioms fixed_direction
#print axioms orbit_row
#print axioms reduced_period
#print axioms fixed_leaf_length
#print axioms attained_minimum
#print axioms subtree_extremes
#print axioms branching_bound
#print axioms contact_update
#print axioms recover_orders
#print axioms children_size
#print axioms cycle_lift
#print axioms min_bound
#print axioms scale_divisibility
#print axioms recover_divisibility
#print axioms fixed_point_count
#print axioms strict_period
#print axioms derivative_order
#print axioms ramified_pullback
#print axioms critical_fiber_singleton
#print axioms pure_power_regular
#print axioms incompatible_ramification
#print axioms one_point_fiber
#print axioms exists_critical
#print axioms critical_inner_shape
#print axioms no_composition_of_distinct_critical_values
#print axioms product_derivative
#print axioms integral_separates
#print axioms another_root_of_unity
#print axioms integral_indecomposable

end MixedTraces
