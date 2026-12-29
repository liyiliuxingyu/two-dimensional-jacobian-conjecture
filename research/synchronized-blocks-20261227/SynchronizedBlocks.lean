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
namespace SynchronizedBlocks

section JointCycles

variable {X : Type*} {m n : ℕ}

/-- The image of each iterate, with the boundary cycle written additively. -/
theorem step_iterate (T : X → X) (f : X → ZMod n) (u : ZMod n)
    (h : ∀ x, f (T x) = f x + u) (x : X) (r : ℕ) :
    f (T^[r] x) = f x + (r : ZMod n) * u := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [Function.iterate_succ_apply', h, ih, Nat.cast_succ]
    ring

theorem steps_from_zero (T : X → X) (f : X → ZMod n) (u : ZMod n)
    (h : ∀ x, f (T x) = f x + u) (x y : X) (h0 : f x = 0)
    (r : ℕ) (hy : T^[r] x = y) : (r : ZMod n) * u = f y := by
  rw [← hy, step_iterate T f u h x r, h0, zero_add]

theorem rectangular_obstruction {A : Type*} [CommRing A] (r s u v : A)
    (h₁ : r*u = 1) (h₂ : r*v = 0) (h₃ : s*u = 0) (h₄ : s*v = 1) :
    (1 : A) = 0 := by
  calc
    1 = (r*u)*(s*v) := by rw [h₁, h₄, mul_one]
    _ = (r*v)*(s*u) := by ring
    _ = 0 := by rw [h₂, h₃, mul_zero]

theorem common_divisor_trivial (u : ZMod n) (v : ZMod m) (r s d : ℕ)
    (dn : d ∣ n) (dm : d ∣ m)
    (h₁ : (r : ZMod n)*u = 1) (h₂ : (r : ZMod m)*v = 0)
    (h₃ : (s : ZMod n)*u = 0) (h₄ : (s : ZMod m)*v = 1) : d = 1 := by
  let p := ZMod.castHom dn (ZMod d)
  let q := ZMod.castHom dm (ZMod d)
  have hz : (1 : ZMod d) = 0 :=
    rectangular_obstruction r s (p u) (q v)
      (by simpa using congrArg p h₁) (by simpa using congrArg q h₂)
      (by simpa using congrArg p h₃) (by simpa using congrArg q h₄)
  exact Nat.dvd_one.mp ((ZMod.natCast_eq_zero_iff 1 d).mp (by simpa using hz))

/-- G2646. No smallness condition is imposed on X. -/
theorem simultaneous_labels_coprime (T : X → X)
    (orbit : ∀ x y, ∃ r : ℕ, T^[r] x = y)
    (f : X → ZMod n) (g : X → ZMod m) (u : ZMod n) (v : ZMod m)
    (hf : ∀ x, f (T x) = f x + u) (hg : ∀ x, g (T x) = g x + v)
    (onto : ∀ a b, ∃ x, f x = a ∧ g x = b) : n.Coprime m := by
  obtain ⟨x,fx,gx⟩ := onto 0 0
  obtain ⟨y,fy,gy⟩ := onto 1 0
  obtain ⟨z,fz,gz⟩ := onto 0 1
  obtain ⟨r,hr⟩ := orbit x y
  obtain ⟨s,hs⟩ := orbit x z
  exact Nat.coprime_iff_gcd_eq_one.mpr
    (common_divisor_trivial u v r s (n.gcd m) (Nat.gcd_dvd_left n m) (Nat.gcd_dvd_right n m)
      ((steps_from_zero T f u hf x y fx r hr).trans fy)
      ((steps_from_zero T g v hg x y gx r hr).trans gy)
      ((steps_from_zero T f u hf x z fx s hs).trans fz)
      ((steps_from_zero T g v hg x z gx s hs).trans gz))

end JointCycles


section Kernel

variable {G A C : Type*} [Group G] [Group A] [Group C]

theorem commutator_image_one (π : G →* A) (g b : G) :
    π (g*b*g⁻¹*b⁻¹) = 1 ↔ π g * π b = π b * π g := by
  rw [map_mul, map_mul, map_mul, map_inv, map_inv, mul_inv_eq_one,
      mul_inv_eq_iff_eq_mul]

/-- The centralizer condition on the simple section detects the full kernel. -/
theorem kernel_via_section (π : G →* A) (B : Set G) (g : G)
    (trivial : ∀ y : A, (∀ b ∈ B, y * π b = π b * y) → y = 1) :
    π g = 1 ↔ ∀ b ∈ B, π (g*b*g⁻¹*b⁻¹) = 1 := by
  constructor
  · intro e b _
    rw [commutator_image_one, e, one_mul, mul_one]
  · intro h
    exact trivial (π g) fun b hb => (commutator_image_one π g b).mp (h b hb)

theorem same_section_same_kernel (π : G →* A) (q : G →* C) (B : Set G)
    (trivA : ∀ y : A, (∀ b ∈ B, y * π b = π b * y) → y = 1)
    (trivC : ∀ y : C, (∀ b ∈ B, y * q b = q b * y) → y = 1)
    (normal : ∀ g, ∀ b ∈ B, g*b*g⁻¹*b⁻¹ ∈ B)
    (agree : ∀ b ∈ B, π b = 1 ↔ q b = 1) (g : G) : π g = 1 ↔ q g = 1 := by
  rw [kernel_via_section π B g trivA, kernel_via_section q B g trivC]
  exact forall_congr' fun b => forall_congr' fun hb => agree _ (normal g b hb)

/-- Invariance of the section kernel under conjugation implies invariance on G. -/
theorem normalizes_whole_kernel (π : G →* A) (B : Set G) (T : G ≃* G)
    (trivA : ∀ y : A, (∀ b ∈ B, y * π b = π b * y) → y = 1)
    (normal : ∀ g, ∀ b ∈ B, g*b*g⁻¹*b⁻¹ ∈ B)
    (stable : ∀ b ∈ B, T.symm b ∈ B)
    (agree : ∀ b ∈ B, π b = 1 ↔ π (T b) = 1) (g : G) :
    π g = 1 ↔ π (T g) = 1 := by
  apply same_section_same_kernel π (π.comp T.toMonoidHom) B trivA _ normal agree g
  intro y hy
  apply trivA
  intro b hb
  simpa using hy (T.symm b) (stable b hb)

theorem agrees_up_to_centralizer (x y : A) (image : Set A)
    (trivial : ∀ z : A, (∀ b ∈ image, z*b = b*z) → z = 1)
    (agree : ∀ b ∈ image, x*b*x⁻¹ = y*b*y⁻¹) : x = y := by
  symm
  apply inv_mul_eq_one.mp
  exact trivial _ (by
    intro b hb
    rw [mul_assoc, inv_mul_eq_iff_eq_mul]
    have hh := (mul_inv_eq_iff_eq_mul.mp (agree b hb))
    simpa [mul_assoc] using hh)

end Kernel


section Rotation

/-- Identity on an edge before reducing the rotation exponents modulo the degrees. -/
theorem parent_child_twist (J m s d e h k A z w b : ℤ)
    (hj : 0 < J) (hm : 0 < m)
    (hz : h*A-1 = J*(s*m)*z) (hw : k*A-1 = J*m*w)
    (hd : h*(1+d*m) = k*(1+e*m)) (hb : e-d = J*b) :
    s*(1+d*m)*z = b+(1+e*m)*w := by
  apply mul_left_cancel₀ (show J*m ≠ 0 by positivity)
  linear_combination -(1+d*m)*hz + (1+e*m)*hw + A*hd + m*hb

theorem root_twist (J t d h A z y : ℤ)
    (hz : h*A-1 = J*t*z) (hy : d = J*y) :
    J*t*(y+(1+d*t)*z) = (h*(1+d*t))*A-1 := by
  linear_combination -(1+d*t)*hz - t*hy

theorem edge_decrease (H K u v w M : ℤ) (h : H-K=w*(v-u)) :
    H+u*M - (K+v*w) = (M-w)*u := by
  linear_combination h

theorem twist_restriction (s a b m : ℤ) (h : m ∣ a-b) :
    m ∣ s*a-s*b := by
  rw [← mul_sub]
  exact dvd_mul_of_dvd_right h s

theorem return_arithmetic {R : Type*} [CommRing R] (a K r J t : R)
    (h : K*a=1) (g : a*J*t^2=r) : r*K=J*t^2 := by
  linear_combination J*t^2*h - K*g

theorem coprime_from_inverse (n a K : ℕ)
    (h : (K : ZMod n)*(a : ZMod n) = 1) : n.Coprime K := by
  let d := n.gcd K
  let p := ZMod.castHom (Nat.gcd_dvd_left n K) (ZMod d)
  have hzero : (K : ZMod d) = 0 :=
    (ZMod.natCast_eq_zero_iff K d).mpr (Nat.gcd_dvd_right n K)
  have h₁ : (K : ZMod d)*(a : ZMod d) = 1 := by simpa using congrArg p h
  rw [hzero, zero_mul] at h₁
  exact Nat.coprime_iff_gcd_eq_one.mpr
    (Nat.dvd_one.mp ((ZMod.natCast_eq_zero_iff 1 d).mp (by simpa using h₁.symm)))

theorem strong_step (n h r b z : ℕ)
    (bs : b=h*r) (prime : r.Coprime n) (hz : b ∣ n*h*z) (hh : 0<h) :
    n*b ∣ n*h*z := by
  rw [bs] at hz ⊢
  have hm : h*r ∣ h*(n*z) := by simpa [mul_assoc, mul_left_comm, mul_comm] using hz
  have hdiv := prime.dvd_of_dvd_mul_left (Nat.dvd_of_mul_dvd_mul_left hh hm)
  simpa [mul_assoc] using Nat.mul_dvd_mul_left (n*h) hdiv

end Rotation


section Multiplicity

theorem winding_nonnegative (E J B z : ℤ)
    (hE : J < E) (hJ : 0 < J) (hB : 0 < B) (h : B-J = E*z) : 0 ≤ z := by
  by_contra! hz
  have h1 : z ≤ -1 := by omega
  have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ E by omega)
  linarith

theorem winding_jump (E J B : ℤ) (hE : J < E) (hJ : 0 < J)
    (hB : 0 < B) (h : E ∣ B-J) : B = J ∨ J+E ≤ B := by
  obtain ⟨z,hz⟩ := h
  have hn := winding_nonnegative E J B z hE hJ hB hz
  rcases hn.eq_or_lt with h0 | hp
  · left
    rw [← h0,mul_zero] at hz
    linarith
  · right
    have h1 : 1 ≤ z := by omega
    have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ E by omega)
    linarith

/-- y is the solution on a selected row, with denominators cleared. -/
theorem selected_row (n E J B z y : ℚ)
    (h : n*J*y = n*J-B*(n-E)) (hb : B = J+E*z) :
    n*J*y = E*(J-(n-E)*z) := by
  rw [h,hb]
  ring

theorem selected_row_sign (n E J z y : ℚ)
    (hJ : 0 < J) (hE : 0 < E) (hn : J ≤ n-E)
    (hz : z = 0 ∨ 1 ≤ z)
    (h : n*J*y = E*(J-(n-E)*z)) : 0 < y ↔ z = 0 := by
  have hn' : 0 < n := by linarith
  constructor
  · intro hy
    rcases hz with h0|h1
    · exact h0
    have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ n-E by linarith)
    have h3 : J-(n-E)*z ≤ 0 := by linarith
    have h4 := mul_nonpos_of_nonneg_of_nonpos hE.le h3
    have h5 := mul_pos (mul_pos hn' hJ) hy
    linarith
  · intro h0
    rw [h0] at h
    by_contra! hh
    have h1 := mul_nonpos_of_nonneg_of_nonpos (mul_pos hn' hJ).le hh
    have h2 := mul_pos hE hJ
    linarith

variable {ι : Type*}

/-- A finite-set form of G2660b. Each rotation truncation is counted once. -/
theorem positive_leaf_count (S : Finset ι) (y : ι → ℚ) (t h : ℚ)
    (hh : 0 < h) (total : ∑ i ∈ S, y i = t*h)
    (row : ∀ i ∈ S, 0 < y i → y i = h) :
    t ≤ ((S.filter fun i => 0 < y i).card : ℚ) := by
  have h1 : (∑ i ∈ S, y i) ≤ ∑ i ∈ S, if 0 < y i then h else 0 := by
    apply Finset.sum_le_sum
    intro i hi
    split
    · exact (row i hi (by assumption)).le
    · exact le_of_not_gt (by assumption)
  rw [total, ← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul] at h1
  exact le_of_mul_le_mul_right h1 hh

theorem mass_lower_bound (S : Finset ι) (m y : ι → ℚ) (t h b : ℚ)
    (hh : 0 < h) (hb : 0 < b) (total : ∑ i ∈ S, y i = t*h)
    (row : ∀ i ∈ S, 0 < y i → y i = h ∧ m i = b)
    (hm : ∀ i ∈ S, 0 < m i) : t*b ≤ ∑ i ∈ S, m i := by
  have hh' := positive_leaf_count S y t h hh total fun i hi hy => (row i hi hy).1
  calc
    t*b ≤ ((S.filter fun i => 0 < y i).card : ℚ)*b :=
      mul_le_mul_of_nonneg_right hh' hb.le
    _ = ∑ i ∈ S, if 0 < y i then b else 0 := by
      rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i hi
      split
      · exact (row i hi (by assumption)).2.symm.le
      · exact (hm i hi).le

theorem equal_mass_all_positive (S : Finset ι) (m y : ι → ℚ) (t h b : ℚ)
    (hh : 0 < h) (hb : 0 < b) (total : ∑ i ∈ S, y i = t*h)
    (row : ∀ i ∈ S, 0 < y i → y i = h ∧ m i = b)
    (hm : ∀ i ∈ S, 0 < m i) (eq : ∑ i ∈ S, m i = t*b) :
    ∀ i ∈ S, 0 < y i := by
  intro i hi
  by_contra! hy
  have cnt := positive_leaf_count S y t h hh total fun j hj h' => (row j hj h').1
  have strict : (∑ j ∈ S, if 0 < y j then b else 0) < ∑ j ∈ S, m j := by
    apply Finset.sum_lt_sum
    · intro j hj
      split
      · exact (row j hj (by assumption)).2.symm.le
      · exact (hm j hj).le
    · exact ⟨i,hi,by rw [ite_eq_right (not_lt_of_ge hy)]; exact hm i hi⟩
  rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, eq] at strict
  exact not_lt_of_ge (mul_le_mul_of_nonneg_right cnt hb.le) strict

end Multiplicity


section Path

variable {ι : Type*}

/-- Cleared form of the selected row weight. -/
theorem selected_weight (B n p E σ y : ℚ)
    (hn : n ≠ 0) (hy : n*σ*y = n*σ - B*(n-E))
    (hp : n*E*p = E*B-n*σ*y) : E*p=B-σ := by
  apply mul_left_cancel₀ hn
  linear_combination hp - hy

theorem path_formula (U V l P B Y E σ n : ℚ)
    (hE : E ≠ 0) (hn : n ≠ 0)
    (hp : n*E*P = E*B - n*σ*Y) (hu : U=l-P) (hv : V=n*l-B) :
    U = V/n + σ*Y/E := by
  field_simp
  linear_combination n*E*hu - E*hv - hp

theorem edge_constant (a b p q d : ℚ) :
    (-p)*(b-q*d) - (a-p*d)*(-q) = a*q-b*p := by ring

theorem increasing_ratio (a b p q d e : ℚ) (h : 0 < a*q-b*p)
    (h₁ : 0 < b-q*d) (h₂ : 0 < b-q*e) (hde : d < e) :
    (a-p*d)/(b-q*d) < (a-p*e)/(b-q*e) := by
  rw [div_lt_div_iff₀ h₁ h₂]
  nlinarith only [mul_pos h (sub_pos.mpr hde)]

theorem flux_sum (S : Finset ι) (p q : ι → ℚ) (U V : ℚ) :
    ∑ i ∈ S, (U*q i - V*p i) =
      U*(∑ i ∈ S, q i) - V*(∑ i ∈ S, p i) := by
  rw [Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum]

theorem terminal_flux (u b p d σ E : ℚ)
    (hu : E*u = σ*d) : E*(u*b-0*p) = σ*d*b := by
  rw [zero_mul, sub_zero, ← mul_assoc, hu]

theorem normalized_path_relation (x d U V n M σ : ℚ)
    (hu : U ≠ 0) (hx : x=σ*d/U) (hv : n-M*x=V/U) :
    n*U=V+σ*M*d := by
  have ha := (div_eq_iff hu).mp hx.symm
  have hb := (div_eq_iff hu).mp hv.symm
  linear_combination -hb - M*ha

theorem constant_on_edge (C D p b n M σ d e : ℚ) (hne : d ≠ e)
    (h : n*(C-d*p) = D-d*b+σ*M*d)
    (k : n*(C-e*p) = D-e*b+σ*M*e) : b=n*p+σ*M := by
  apply mul_left_cancel₀ (sub_ne_zero.mpr hne)
  linear_combination h-k

theorem cannot_miss_split (p n m M w σ : ℚ) (hp : 0 ≤ p)
    (hσ : 0 < σ) (hn : m ≤ n) (hw : w < M) :
    m*p+σ*w < n*p+σ*M :=
  add_lt_add_of_le_of_lt (mul_le_mul_of_nonneg_right hn hp)
    (mul_lt_mul_of_pos_left hw hσ)

theorem branch_count (σ x s w H P F a : ℚ) (hw : w ≠ 0)
    (h : (H+s*w*x)*P+σ*(s*w)=(H+w*x)*(P-F)+a*σ*w+H*F) :
    σ*(a-s) = x*((s-1)*P+F) := by
  apply mul_left_cancel₀ hw
  linear_combination -h

theorem additional_directions (σ x s P F a : ℚ)
    (hσ : 0 < σ) (hx : 0 < x) (hs : 1 < s)
    (hp : 0 < P) (hf : 0 ≤ F) (hc : σ*(a-s)=x*((s-1)*P+F)) :
    s < a := by
  have h := mul_pos hx (add_pos_of_pos_of_nonneg (mul_pos (sub_pos.mpr hs) hp) hf)
  rw [← hc] at h
  exact sub_pos.mp (pos_of_mul_pos_right h hσ.le)

theorem extra_split (σ x P F a : ℚ)
    (h : σ*(a-1)=x*((1-1)*P+F)) (hσ : 0 < σ) (ha : 1 < a) (hx : 0 < x) :
    0 < F := by
  have h' := mul_pos hσ (sub_pos.mpr ha)
  rw [h, sub_self, zero_mul, zero_add] at h'
  exact pos_of_mul_pos_right h' hx.le

theorem local_multiplicities (σ x w H P B : ℚ)
    (h : B=(H+w*x)*P+σ*w) :
    σ*H+x*B=(H+x*w)*(σ+x*P) := by
  rw [h]
  ring

theorem active_sum (σ x s P F a : ℚ) (hσ : σ ≠ 0)
    (h : σ*(a-s) = x*((s-1)*P+F)) :
    a + x*(P-F)/σ = s*(1+x*P/σ) := by
  field_simp
  linear_combination h

theorem intercept (C U d P σ x : ℚ) (hc : C=U+d*P) (hx : x*U=σ*d) :
    (σ+x*P)*U=σ*C := by
  linear_combination P*hx - σ*hc

theorem intercept_ratio (C C' U d P p σ x : ℚ)
    (hc : C=U+d*P) (hc' : C'=U+d*p) (hx : x*U=σ*d) :
    C'*(σ+x*P)=C*(σ+x*p) := by
  rw [hc,hc']
  linear_combination (P-p)*hx

end Path


section Gluing

variable {ι A : Type*} [CommGroup A]

theorem finite_power_sum (S : Finset ι) (L : A) (e : ι → ℤ) :
    L ^ (∑ i ∈ S, e i) = ∏ i ∈ S, L ^ (e i) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert a S ha ih => rw [sum_insert ha, prod_insert ha, zpow_add, ih]

/-- G2622, for arbitrary finite index sets and multiplicative abelian groups. -/
theorem recover_dilation (S : Finset ι) (n p : ℤ) (u c : ι → ℤ)
    (bez : n*p + ∑ i ∈ S, u i*c i = 1)
    (L a : A) (α : ι → A) (ha : a=L^n)
    (hα : ∀ i ∈ S, α i = L^(-u i)) :
    a^p * ∏ i ∈ S, (α i)^(-c i) = L := by
  have hx : (∏ i ∈ S, (α i)^(-c i)) = L^(∑ i ∈ S, u i*c i) := by
    rw [finite_power_sum]
    apply Finset.prod_congr rfl
    intro i hi
    rw [hα i hi, ← zpow_mul, neg_mul_neg]
  rw [hx,ha,← zpow_mul, ← zpow_add, bez, zpow_one]

theorem unique_dilation (S : Finset ι) (n p : ℤ) (u c : ι → ℤ)
    (bez : n*p + ∑ i ∈ S, u i*c i = 1)
    (L K a : A) (α : ι → A) (ha : a=L^n) (hb : a=K^n)
    (hα : ∀ i ∈ S, α i = L^(-u i)) (hβ : ∀ i ∈ S, α i = K^(-u i)) :
    L=K :=
  (recover_dilation S n p u c bez L a α ha hα).symm.trans
    (recover_dilation S n p u c bez K a α hb hβ)

theorem propagate_dilation (L U a : A) (n H u M w : ℤ)
    (hn : n=H+u*M) (hU : U=L^n) (ha : a=L^(-u)) :
    U*a^M = L^H ∧ U*a^(M-w) = L^(H+u*w) := by
  rw [ha,hU,hn, ← zpow_mul, ← zpow_add, ← zpow_mul, ← zpow_add]
  constructor <;> congr 1 <;> ring

theorem one_layer_dilation (L U a : A) (H M D : ℤ)
    (hu : L^H = U*a^M) (hk : a^(1+D*M)*U^D=1) :
    a * L^(D*H)=1 := by
  rw [mul_comm D H, zpow_mul, hu, mul_zpow, ← zpow_mul]
  rw [zpow_add, zpow_one, mul_comm D M] at hk
  rw [← hk]
  ac_rfl

theorem ratio_of_dilations (L K : A) (m : ℕ) (h : L^m=K^m) :
    (L/K)^m = 1 := by rw [div_pow, h, div_self']

end Gluing


section Rigidity

def factor (w x : ℚ) : ℚ := (1+w*x)/(1+(w+1)*x)

theorem factor_positive {w x : ℚ} (hw : 0 ≤ w) (hx : 0 ≤ x) :
    0 < factor w x := by
  unfold factor
  positivity

theorem factor_strict {w x y : ℚ} (hw : 0 ≤ w) (hx : 0 ≤ x) (hxy : x<y) :
    factor w y < factor w x := by
  have hy : 0 ≤ y := le_trans hx hxy.le
  unfold factor
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  linear_combination hxy

theorem product_rigidity {ι : Type*} (s : Finset ι) (w x y : ι → ℚ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i)
    (hle : ∀ i ∈ s, x i ≤ y i) :
    let X := ∏ i ∈ s, factor (w i) (x i)
    let Y := ∏ i ∈ s, factor (w i) (y i)
    0 < Y ∧ Y ≤ X ∧ (Y = X → ∀ i ∈ s, x i = y i) := by
  classical
  dsimp only
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have wa := hw a (mem_insert_self a s)
    have xa := hx a (mem_insert_self a s)
    have la := hle a (mem_insert_self a s)
    obtain ⟨p,q,r⟩ := ih (fun i h => hw i (mem_insert_of_mem h))
      (fun i h => hx i (mem_insert_of_mem h)) (fun i h => hle i (mem_insert_of_mem h))
    rw [prod_insert ha, prod_insert ha]
    have pa := factor_positive wa (xa.trans la)
    have qa : factor (w a) (y a) ≤ factor (w a) (x a) := by
      rcases la.eq_or_lt with e | e
      · rw [e]
      · exact (factor_strict wa xa e).le
    have q1 := mul_le_mul_of_nonneg_right qa p.le
    have q2 := mul_le_mul_of_nonneg_left q (factor_positive wa xa).le
    refine ⟨mul_pos pa p, q1.trans q2, ?_⟩
    intro h i hi
    have e : x a = y a := by
      by_contra ne
      exact (mul_lt_mul_of_pos_right (factor_strict wa xa (lt_of_le_of_ne la ne)) p).ne
        (le_antisymm q1 (q2.trans h.ge))
    rw [e] at h
    rcases mem_insert.mp hi with hia | his
    · exact hia ▸ e
    · exact r (mul_left_cancel₀ pa.ne' h) i his

end Rigidity


section Composition

open Polynomial

variable {K : Type*} [Field K]

theorem twisted_derivative {H : K[X]} (Q : K[X]) {t J k : ℕ}
    (h : derivative H = (X^t-1)^(J*k)) :
    derivative (H.comp Q) = derivative Q * ((Q^t-1)^J)^k := by
  rw [derivative_comp,h,pow_comp,sub_comp,pow_comp,X_comp,one_comp,pow_mul]

theorem derivative_descent {H P Q : K[X]} {t J k : ℕ} {c : K}
    (hk : k ≠ 0) (hc : c ≠ 0) (hq : Q^t-1 ≠ 0)
    (h : derivative H = (X^t-1)^(J*k)) :
    derivative (H.comp Q) = C c * P^k ↔
    ∃ A, P = A * (Q^t-1)^J ∧ derivative Q = C c * A^k := by
  rw [twisted_derivative Q h]
  constructor
  · intro he
    have hd : ((Q^t-1)^J)^k ∣ P^k := by
      refine ⟨C c⁻¹ * derivative Q, ?_⟩
      calc
        P^k = C c⁻¹ * (C c * P^k) := by
          rw [← mul_assoc, ← map_mul, inv_mul_cancel₀ hc, map_one, one_mul]
        _ = _ := by rw [← he]; ac_rfl
    obtain ⟨A, ha⟩ := (UniqueFactorizationMonoid.pow_dvd_pow_iff_dvd hk).mp hd
    rw [mul_comm] at ha
    refine ⟨A,ha,?_⟩
    rw [ha,mul_pow,← mul_assoc] at he
    exact mul_right_cancel₀ (pow_ne_zero _ (pow_ne_zero _ hq)) he
  · rintro ⟨A,rfl,hA⟩
    rw [hA,mul_pow,mul_assoc]

theorem monomial_family {H : K[X]} {t J k : ℕ} (ε : K) (a : ℕ)
    (h : derivative H = (X^t-1)^(J*k)) :
    let Q : K[X] := C ε + X^(a*k+1)
    derivative (H.comp Q) = C ((a*k+1:ℕ):K) * (X^a*(Q^t-1)^J)^k := by
  dsimp only
  rw [twisted_derivative _ h,derivative_add,derivative_C,zero_add,derivative_X_pow,
      Nat.add_sub_cancel,mul_pow,← mul_assoc,pow_mul]

end Composition


section Poles

open Polynomial
variable {K : Type*} [Field K]

theorem pole_at_direction {Q H P A : K[X]} {t J : ℕ} {z : K}
    (e : P = A * (Q^t-1)^J) (hj : J ≠ 0)
    (hr : (Q.eval z)^t = 1) (hv : H.eval (Q.eval z) ≠ 0) :
    ¬ (P ∣ H.comp Q) := by
  intro h
  have hz : P.eval z = 0 := by rw [e,eval_mul,eval_pow,eval_sub,eval_pow,eval_one,
    hr,sub_self,zero_pow hj,mul_zero]
  have h0 := eval_eq_zero_of_dvd_of_eval_eq_zero h hz
  rw [eval_comp] at h0
  exact hv h0

theorem two_distinct_values {H P : K[X]} {x y : K}
    (hx : P.eval x = 0) (hy : P.eval y = 0)
    (hne : H.eval x ≠ H.eval y) (B : K[X]) :
    ¬ P ∣ H + B.comp P := by
  intro hd
  have u := eval_eq_zero_of_dvd_of_eval_eq_zero hd hx
  have v := eval_eq_zero_of_dvd_of_eval_eq_zero hd hy
  rw [eval_add,eval_comp,hx] at u
  rw [eval_add,eval_comp,hy] at v
  exact hne (add_right_cancel (u.trans v.symm))

theorem power_obstruction {P : K[X]} {x : K} (n : ℕ) (hx : P.eval x = 0) :
    (derivative (P^(n+2))).eval x = 0 := by
  rw [derivative_pow, eval_mul, eval_mul, eval_pow, hx,
    show n+2-1 = n+1 from rfl, zero_pow (Nat.succ_ne_zero _)]
  simp

end Poles


section Pairing

variable {K : Type*} [Field K]

/-- G2699: a relation and its inverse-character companion, after reduction. -/
theorem reciprocal_sign {x y a b : K} (hx : x ≠ 0) (hy : y ≠ 0)
    (r : a*x + b*y = 0) (s : a*x⁻¹ + b*y⁻¹ = 0) :
    a=b ∨ a= -b := by
  have t : a*y+b*x = 0 := by
    field_simp at s
    linear_combination s
  have h : (a-b)*(a+b)*x=0 := by
    linear_combination a*r-b*t
  rcases mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hx) with e|e
  · exact Or.inl (sub_eq_zero.mp e)
  · exact Or.inr (eq_neg_of_add_eq_zero_left e)

theorem reciprocal_denominators {x y a b : K} (hx : x ≠ 0) (hy : y ≠ 0)
    (r : a⁻¹*x + b⁻¹*y = 0) (s : a⁻¹*x⁻¹ + b⁻¹*y⁻¹ = 0) :
    a=b ∨ a= -b := by
  rcases reciprocal_sign hx hy r s with e|e
  · exact Or.inl (inv_injective e)
  · rw [← inv_neg] at e
    exact Or.inr (inv_injective e)

/-- If the two denominators reduce to opposite or equal units, a square divides. -/
theorem sum_square {a b e : ℤ} (h : e ∣ a+b) :
    e^2 ∣ e*a + e*b := by
  obtain ⟨x,hx⟩ := h
  refine ⟨x,?_⟩
  rw [← mul_add,hx,pow_two,mul_assoc]

theorem diff_square {a b e : ℤ} (h : e ∣ a-b) :
    e^2 ∣ e*a - e*b := by
  obtain ⟨x,hx⟩ := h
  refine ⟨x,?_⟩
  rw [← mul_sub,hx,pow_two,mul_assoc]

theorem same_small_square {p a b : ℕ} [Fact p.Prime]
    (ha : 2*a < p) (hb : 2*b < p)
    (he : (a:ZMod p)^2 = (b:ZMod p)^2) : a = b := by
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp he with h|h
  · have H := congrArg ZMod.val h
    rw [ZMod.val_natCast_of_lt (by omega : a<p),
      ZMod.val_natCast_of_lt (by omega : b<p)] at H
    exact H
  · have hz : ((a+b:ℕ):ZMod p)=0 := by rw [Nat.cast_add,h,neg_add_cancel]
    have H := congrArg ZMod.val hz
    rw [ZMod.val_natCast_of_lt (by omega : a+b<p),ZMod.val_zero] at H
    omega

end Pairing


section Congruences

variable {R : Type*} [CommRing R]

theorem product_congruence {x y h e : R} (hx : x*e=1) (hh : h*e=x+y) (hy : y=0) :
    h=x^2 := by
  rw [hy,add_zero] at hh
  linear_combination x*hh-h*hx

theorem product_congruence_signed {x y h e s : R} (hy : y*e=1) (hh : h*e=x+s*y)
    (hx : x=0) : h=s*y^2 := by
  rw [hx,zero_add] at hh
  linear_combination y*hh-h*hy

theorem recover_cofactor {p a b : ℕ} [Fact p.Prime] {u h : ZMod p}
    (hu : u ≠ 0) (ha : 2*a<p) (hb : 2*b<p)
    (h1 : h=u*(a : ZMod p)^2) (h2 : h=u*(b : ZMod p)^2) : a=b :=
  same_small_square ha hb (mul_left_cancel₀ hu (h1.symm.trans h2))

theorem same_large_prime {p q a b c d : ℕ} [Fact p.Prime] [Fact q.Prime]
    {u : ZMod q} {v : ZMod p} (hu : u ≠ 0) (hv : v ≠ 0)
    (ha : 2*a<q) (hb : 2*b<p) (hc : 2*c<q) (hd : 2*d<p)
    {h s e f : ℤ} (hh : h ≠ 0)
    (qa : (h:ZMod q)=u*(a:ZMod q)^2) (qc : (h:ZMod q)=u*(c:ZMod q)^2)
    (pb : (h:ZMod p)=v*(b:ZMod p)^2) (pd : (h:ZMod p)=v*(d:ZMod p)^2)
    (he : h*e=p*a+s*(q*b)) (hf : h*f=p*c+s*(q*d)) : e=f := by
  have ac := recover_cofactor hu ha hc qa qc
  have bd := recover_cofactor hv hb hd pb pd
  rw [ac,bd] at he
  exact mul_left_cancel₀ hh (he.trans hf.symm)

theorem uniform_large_bound {s x : ℚ} (h : (11:ℚ) ≤ x)
    (h3 : s ≤ 3) (y : ℚ)
    (ym : (s-1)/2 ≤ y) :
    (745:ℚ)/100 < (1-s/9)*x + y - (23/10)*s/9 := by
  have hr : (0:ℚ) ≤ (1-s/9)*(x-11) :=
    mul_nonneg (by linarith) (by linarith)
  linarith

end Congruences


section LastTwo

theorem integer_gap {x h c : ℚ} (hc : 0<c) (hx : 2*c≤x)
    (caseh : h=1 ∨ h=2 ∧ c<2) :
    0 < c^2/(x-c) - c^2/(x+h-c) ∧
    c^2/(x-c) - c^2/(x+h-c)<1 := by
  have hp : 0<h := by rcases caseh with a|⟨a,_⟩ <;> linarith
  have hu : 0 < x-c := by linarith
  have hv : 0 < x+h-c := by linarith
  have hmul := mul_le_mul (show c ≤ x-c by linarith)
    (show c+h ≤ x+h-c by linarith) (show 0 ≤ c+h by linarith) hu.le
  have hs : h*c^2 < c*(c+h) := by
    rcases caseh with e|⟨e,f⟩
    · rw [e]; nlinarith
    · rw [e]; nlinarith
  rw [div_sub_div _ _ hu.ne' hv.ne']
  constructor
  · apply div_pos _ (mul_pos hu hv)
    convert mul_pos hp (sq_pos_of_pos hc) using 1
    ring
  · rw [div_lt_iff₀ (mul_pos hu hv), one_mul]
    linear_combination hs + hmul

theorem gap_contradiction {x h c b : ℚ} (hc : 0<c) (hx : 2*c≤x)
    (caseh : h=1 ∨ h=2 ∧ c<2) (m n : ℤ)
    (hm : (m:ℚ) = b+c^2/(x-c)) (hn : (n:ℚ) = b+c^2/(x+h-c)) : False := by
  obtain ⟨p,q⟩ := integer_gap hc hx caseh
  have h1 : (n:ℚ) < (m:ℚ) := by linarith
  have h2 : (m:ℚ) < (n:ℚ)+1 := by linarith
  have h3 : n<m := by exact_mod_cast h1
  have h4 : m<n+1 := by exact_mod_cast h2
  omega

theorem gap_rewrite {x c : ℚ} (hp : c<x) :
    x^2/(x-c) = x+c+c^2/(x-c) := by
  have h : x-c≠0 := (sub_pos.mpr hp).ne'
  field_simp
  ring

theorem extreme_zero {α c : ℚ} (h0 : 0 ≤ α) (h1 : α ≤ 1)
    (h : c ≤ α+α^2/2) :
    c<2 ∧ 2*c ≤ 2+α := by
  constructor <;> nlinarith

theorem extreme_one {α c : ℚ} (h0 : 0 ≤ α) (h1 : α ≤ 1)
    (h : c ≤ 1+α+(1+α)^2/4) :
    2*c ≤ 5+α := by
  nlinarith

end LastTwo

#print axioms step_iterate
#print axioms steps_from_zero
#print axioms rectangular_obstruction
#print axioms common_divisor_trivial
#print axioms simultaneous_labels_coprime
#print axioms commutator_image_one
#print axioms kernel_via_section
#print axioms same_section_same_kernel
#print axioms normalizes_whole_kernel
#print axioms agrees_up_to_centralizer
#print axioms parent_child_twist
#print axioms root_twist
#print axioms edge_decrease
#print axioms twist_restriction
#print axioms return_arithmetic
#print axioms coprime_from_inverse
#print axioms strong_step
#print axioms winding_nonnegative
#print axioms winding_jump
#print axioms selected_row
#print axioms selected_row_sign
#print axioms positive_leaf_count
#print axioms mass_lower_bound
#print axioms equal_mass_all_positive
#print axioms selected_weight
#print axioms path_formula
#print axioms edge_constant
#print axioms increasing_ratio
#print axioms flux_sum
#print axioms terminal_flux
#print axioms normalized_path_relation
#print axioms constant_on_edge
#print axioms cannot_miss_split
#print axioms branch_count
#print axioms additional_directions
#print axioms extra_split
#print axioms local_multiplicities
#print axioms active_sum
#print axioms intercept
#print axioms intercept_ratio
#print axioms finite_power_sum
#print axioms recover_dilation
#print axioms unique_dilation
#print axioms propagate_dilation
#print axioms one_layer_dilation
#print axioms ratio_of_dilations
#print axioms factor_positive
#print axioms factor_strict
#print axioms product_rigidity
#print axioms twisted_derivative
#print axioms derivative_descent
#print axioms monomial_family
#print axioms pole_at_direction
#print axioms two_distinct_values
#print axioms power_obstruction
#print axioms reciprocal_sign
#print axioms reciprocal_denominators
#print axioms sum_square
#print axioms diff_square
#print axioms same_small_square
#print axioms product_congruence
#print axioms product_congruence_signed
#print axioms recover_cofactor
#print axioms same_large_prime
#print axioms uniform_large_bound
#print axioms integer_gap
#print axioms gap_contradiction
#print axioms gap_rewrite
#print axioms extreme_zero
#print axioms extreme_one

end SynchronizedBlocks
