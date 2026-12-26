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
namespace Remainders

section Widths

theorem single_fiber_total (n : ℤ) :
    (n-1)*(n-2)+n = (n-1)^2+1 := by ring

theorem automatic_long_chains (n : ℤ) :
    (n-2)*n+1 ≤ (n-1)^2+1 := by nlinarith

theorem automatic_two_step (n : ℤ) (hn : 4 ≤ n) :
    2*n+1 ≤ (n-1)^2+1 := by nlinarith

theorem all_terminal_preimages (n j : ℤ) (hn : 5 ≤ n) (hj : j < n) :
    2*n+j ≤ (n-1)^2+1 := by nlinarith

theorem terminal_degrees (n j : ℤ) (hn : 3 ≤ n) (hj : j < n) :
    n+j-2 ≤ (n-1)^2+1-2 := by nlinarith

theorem root_cost (p q L d : ℚ) (hp : 0 < p) (hq : 0 < q)
    (hd : 0 < d) (he : d+(p+q)*L=1) :
    p*L < p/(p+q) := by
  apply (lt_div_iff₀ (add_pos hp hq)).2
  nlinarith [mul_pos hp hd, congrArg (fun t => p*t) he]

theorem strict_growth (p q : ℚ) (hp : 0 < p) (hq : 0 < q) :
    p/(p+q) < 1 := by
  rw [div_lt_iff₀ (add_pos hp hq)]
  linarith

theorem interpolation_cost (n j t β : ℚ) (hb : β < 1)
    (ht : t ≤ n-2-j+2*β) : t < n-j := by linarith

theorem shorter_cost (n j t β : ℚ) (hb : β < 1/2)
    (ht : t ≤ n-2-j+2*β) : t < n-1-j := by linarith

theorem x_interpolation (a b h ε δ : ℚ) (hh : h ≤ b-1)
    (he : 0 < ε) (hd : 0 ≤ δ) :
    a-1-ε-(b-1-h)*(1+δ) < a-b+h := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hh) hd]

theorem high_terms (a b t h δ : ℚ) (hh : h ≤ b) (ht : b ≤ t)
    (hd : 0 ≤ δ) : a+b-1-t-(t-h)*(1+δ) < a-b+h := by
  nlinarith [mul_nonneg (sub_nonneg.mpr (hh.trans ht)) hd]

theorem high_support (a b t i : ℤ) (ht : b ≤ t) (hi : i+t ≤ a+b-1) :
    i-t ≤ a-b-1 ∧ i < a := by omega

theorem low_support (a b t i : ℤ) (ht : t < b) (hi : i < a-b+t) :
    i-t ≤ a-b-1 ∧ i < a-1 := by omega

theorem support_total (a b t i : ℤ) (ht : t ≤ b) (hi : i-t ≤ a-b-1) :
    i+t < a+b ∧ i < a := by omega

theorem difference_product (a b i h i' h' : ℤ)
    (h₁ : i-h ≤ a-b) (h₂ : i'-h' < a-b) :
    (i+i'-1)-(h+h'-1) ≤ 2*(a-b)-1 := by omega

theorem residual_degree (a b i h : ℤ)
    (h₁ : b+h ≤ 2*b-1) (h₂ : (a-b)+(i-h) ≤ 2*(a-b)-1) :
    h < b ∧ i-h < a-b ∧ i ≤ a-2 := by omega

theorem leading_y_impossible (a b h i : ℤ) (ha : 0 < a)
    (hb : 0 < b) (hh : 0 < h) (hi : i < 0) :
    b*i ≠ h*a := by
  exact ne_of_lt ((mul_neg_of_pos_of_neg hb hi).trans (mul_pos hh ha))

theorem leading_delta_nonzero (b c h d : ℤ) (hb : 0 < b) (hc : 0 < c)
    (hd : 0 ≤ d) (hi : d+h < 0) : c*h-b*d ≠ 0 := by
  have hh : h < 0 := by omega
  have hn := mul_neg_of_pos_of_neg hc hh
  have hp := mul_nonneg hb.le hd
  omega

end Widths

section Fractions

theorem rational_moment (L h d θ d' : ℚ)
    (ht : -1 < θ) (hd : d < d')
    (he : 1-h+(L-1)*d ≤ (1+θ)*(1-d')) :
    L*d < h+θ*(1-d) := by
  nlinarith [mul_pos (show 0 < 1+θ by linarith) (sub_pos.mpr hd)]

theorem pole_scale (L h d θ A : ℚ)
    (hd : 0 < d) (ha : 1 ≤ A*d)
    (hh : 0 < h+θ) (he : L*d < h+θ*(1-d)) :
    L < h*A+θ*(A-1) := by
  apply lt_of_mul_lt_mul_right _ hd.le
  nlinarith [mul_le_mul_of_nonneg_left ha hh.le]

theorem zero_row (L d θ : ℚ) (hL : 1 ≤ L) (hd : 0 < d)
    (hd' : d < 1) (ht : θ ≤ 0) : ¬ L*d < θ*(1-d) := by
  have hp := mul_pos (show 0 < L by linarith) hd
  have hn := mul_nonpos_of_nonpos_of_nonneg ht (by linarith : 0 ≤ 1-d)
  linarith

theorem finite_contribution (h L d A : ℚ) (hL : 1 ≤ L) (hA : 0 < A)
    (hd : 1 ≤ d*A) (he : 1+(L-1)*d < h) :
    L-1 < (h-1)*A := by
  have hu := mul_lt_mul_of_pos_right he hA
  nlinarith [mul_le_mul_of_nonneg_left hd (by linarith : 0 ≤ L-1)]

theorem cover_finite (A h θ : ℚ) (ha : 1 < A) (ht : -1 < θ) :
    1+(h-1)*A < h*A+θ*(A-1) := by
  nlinarith [mul_pos (by linarith : 0 < 1+θ) (sub_pos.mpr ha)]

theorem cap_first_edge (A B C lam d S : ℚ)
    (hl : 0 < lam) (hS : 1 < S*(B-C))
    (he : B-A*d ≤ (B-C)*(1-d)-(S*(B-C)-1)*lam) :
    C < (A-B+C)*d := by
  nlinarith [mul_pos (sub_pos.mpr hS) hl]

theorem improve_first_edge (C Δ h θ d L : ℚ)
    (hc : 0 < C) (hd : 0 < d) (hh : 0 < h+θ)
    (h₁ : C < (Δ+C)*d) (h₂ : L*d < h+θ*(1-d)) :
    L < h + (h+θ)*Δ/C := by
  rw [← sub_lt_iff_lt_add',lt_div_iff₀ hc]
  apply lt_of_mul_lt_mul_right _ hd.le
  nlinarith [mul_lt_mul_of_pos_left h₁ hh, mul_lt_mul_of_pos_left h₂ hc]

theorem short_side_contradiction (m A θ : ℚ)
    (ha : 1 < A) (ht : θ < 0) :
    ¬ m*A < m*A+θ*(A-1) := by
  have hn := mul_neg_of_neg_of_pos ht (sub_pos.mpr ha)
  linarith

theorem first_face_filter (m h b : ℤ)
    (hm : 0 < m) (hh : h < b) : m*(h-b) ≠ 0 := by
  exact mul_ne_zero hm.ne' (sub_ne_zero.mpr hh.ne)

theorem strict_power (a b h A B : ℤ)
    (h₁ : a = h*A) (h₂ : b = h*B) (ht : A > B) (hh : 0 < h) :
    a-b > 0 := by
  nlinarith [mul_pos hh (sub_pos.mpr ht)]

theorem derivative_row (a b h p g dg dp : ℚ)
    (h₁ : a = h*dp*g+b*p*dg) (h₂ : p ≠ 0) :
    a/p=h*(dp/p)*g+b*dg := by
  rw [h₁]
  field_simp

end Fractions

section Coefficients

abbrev Coeff := ℤ → ℤ → ℚ

def partialX (f : Coeff) (i j : ℤ) : ℚ := (i+1 : ℤ)*f (i+1) j
def partialY (f : Coeff) (i j : ℤ) : ℚ := (j+1 : ℤ)*f i (j+1)

theorem residue_divergence (f g : Coeff) :
    partialX f (-1) (-1) + partialY g (-1) (-1) = 0 := by
  simp [partialX,partialY]

theorem residue_jacobian (w f g : Coeff)
    (he : ∀ i j, w i j = partialY f i j - partialX g i j) :
    w (-1) (-1) = 0 := by
  rw [he]
  simp [partialX, partialY]

theorem triangle_loss (u v w z : ℤ) (hu : 0 < u) (hv : 0 ≤ v)
    (hw : w = -v-u) (hz : z = -v) :
    w < 0 ∧ w-z < 0 ∧ z ≤ 0 := by omega

theorem residue_columns (A B g j : ℤ) (ha : B < A) (hb : 0 < B)
    (hj : 1 ≤ j) (hg : j < g) :
    0 ≤ j*A-1 ∧ 0 ≤ j*B-1 ∧ j*B-1 < g*B-1 ∧
    (j*A-1)-(j*B-1) < g*A-g*B := by
  have ht := mul_pos (show 0 < j by omega) hb
  have hi := mul_pos (show 0 < j by omega) (show 0 < A by omega)
  have hs := mul_lt_mul_of_pos_right hg hb
  have hd := mul_lt_mul_of_pos_right hg (sub_pos.mpr ha)
  rw [mul_sub,mul_sub] at hd
  omega

theorem triangular_last (M : ℕ → ℕ → ℚ) (v : ℕ → ℚ) (n : ℕ)
    (hdiag : M n n=1)
    (hlo : ∀ j, j < n → M n j = 0)
    (hrow : (∑ j ∈ range (n+1), M n j * v j)=0) : v n=0 := by
  have hl : (∑ j ∈ range n, M n j * v j)=0 := by
    apply sum_eq_zero
    intro i hi
    rw [hlo i (mem_range.mp hi),zero_mul]
  rw [sum_range_succ, hl, hdiag, one_mul, zero_add] at hrow
  exact hrow

theorem triangular_injective (M : ℕ → ℕ → ℚ) (v : ℕ → ℚ) (n : ℕ)
    (hdiag : ∀ i, i < n → M i i = 1)
    (hlo : ∀ i j, i < n → j < i → M i j = 0)
    (hrow : ∀ i, i < n → (∑ j ∈ range n, M i j * v j)=0) :
    ∀ j, j < n → v j=0 := by
  induction n with
  | zero => intro j hj; omega
  | succ n ih =>
    have hn : v n=0 :=
      triangular_last M v n (hdiag n (by omega))
        (fun j hj => hlo n j (by omega) hj) (hrow n (by omega))
    intro j hj
    by_cases he : j=n
    · exact he.symm ▸ hn
    · apply ih (fun i hi => hdiag i (by omega))
        (fun i k hi hk => hlo i k (by omega) hk) _ j (by omega)
      intro i hi
      have h := hrow i (by omega)
      rwa [sum_range_succ,hn,mul_zero,add_zero] at h

end Coefficients

section SeparatedGroups

theorem lost_constant (D S a b e f d l : ℚ)
    (hd : d < f) (hl : 1 ≤ l) (hD : D < S)
    (hab : a < b) (hef : S*(b-a) ≤ e-f) (he : d < e) :
    D*b-(f-d)-l*(e-d) < D*a := by
  nlinarith [mul_pos (sub_pos.mpr hD) (sub_pos.mpr hab),
    mul_nonneg (sub_nonneg.mpr hl) (sub_pos.mpr he).le]

theorem smaller_group (D a b e f d l : ℚ)
    (h : 0 < D) (hb : b ≤ a) (hf : d < f) (he : d < e) (hl : 0 ≤ l) :
    D*b-(f-d)-l*(e-d) < D*a := by
  nlinarith [mul_le_mul_of_nonneg_left hb h.le,
    mul_nonneg hl (sub_pos.mpr he).le]

theorem split_bound (m n a b e f d S : ℚ)
    (hm : 0 < m) (h₁ : a + m*(e-d) ≤ b + n*(f-d))
    (h₂ : S*(b-a) ≤ e-f) :
    (S*m-1)*(b-a) ≤ (n-m)*(f-d) := by
  nlinarith [mul_le_mul_of_nonneg_left h₂ hm.le]

theorem split_margin (m n a b e f d S : ℚ)
    (hm : 0 < m) (h₁ : a + m*(e-d) ≤ b + n*(f-d))
    (h₂ : S*(b-a) ≤ e-f) (h₃ : n-m < S*m-1)
    (h₄ : m < n) (h₅ : a < b) :
    b-a < f-d := by
  have ht := split_bound m n a b e f d S hm h₁ h₂
  apply lt_of_mul_lt_mul_left _ (sub_pos.mpr h₄).le
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_right h₃ (sub_pos.mpr h₅)) ht

theorem early_margin (B C e d b S : ℚ)
    (hB : C < B) (hc : 1 ≤ C) (hb : 0 < b)
    (h₁ : (B-C)*(e-d) ≥ C-b)
    (h₂ : S*b < 1) (h₃ : B-C ≤ S-1) :
    b < e-d := by
  apply lt_of_mul_lt_mul_left _ (sub_pos.mpr hB).le
  nlinarith [mul_le_mul_of_nonneg_right h₃ hb.le]

theorem nested_margin (B C S m n : ℤ)
    (hB : B-C ≤ S-1) (hn : n ≤ B-C)
    (hs : 1 ≤ S) (hm : 1 ≤ m) : n-m < S*m-1 := by
  nlinarith [mul_nonneg (show 0 ≤ S by omega) (show 0 ≤ m-1 by omega)]

theorem lower_pair (p q m a b : ℕ) (ha : a+b ≤ m) :
    (p+q-1)*m ≤ (p*m-a)+(q*m-b) := by
  by_cases hz : p+q = 0
  · simp [hz]
  have he : (p+q-1)*m + m = p*m+q*m := by
    calc
      _ = ((p+q-1)+1)*m := by ring
      _ = _ := by rw [show p+q-1+1=p+q by omega, add_mul]
  omega

end SeparatedGroups

section RationalObstruction

theorem positive_order (i a d : ℕ) (hi : 1 ≤ i) (hd : d < a) :
    d < i*a := by
  have h := Nat.mul_le_mul_right a hi
  omega

theorem pole_order_test (i a d L : ℚ)
    (hi : 1 ≤ i) (ha : 0 < a) (hd : d < a) (hl : 0 < L) :
    0 < (i*a-d)*L := by
  apply mul_pos _ hl
  nlinarith [mul_le_mul_of_nonneg_right hi ha.le]

theorem rational_weight (n m d β : ℤ)
    (hd : 0 < d) (hb : d < β) (hw : (n-m)*d = β) :
    m+1 < n := by
  apply lt_of_mul_lt_mul_right _ hd.le
  nlinarith

/-- If H-b = u^k f and the derivation kills u, only u^k Df remains. -/
theorem transverse_product {R : Type*} [CommRing R] (D : R → R)
    (h₁ : D 1 = 0) (h₂ : ∀ x y, D (x*y) = x*D y + D x*y)
    (u : R) (hu : D u = 0) (f : R) (k : ℕ) :
    D (u^k*f) = u^k*D f := by
  have hp : D (u^k)=0 := by
    induction k with
    | zero => simpa using h₁
    | succ k ih => rw [pow_succ, h₂, hu, ih, mul_zero, zero_mul, add_zero]
  rw [h₂,hp,zero_mul,add_zero]

theorem transverse_nonzero (G : ℤ → ℚ) (k : ℤ) (h : G 0 ≠ 0) :
    (fun i => G (i-k)) k ≠ 0 := by simpa using h

/-- Termwise derivative of a Laurent expression at a prospective finite pole. -/
def diffLaurent (a : ℤ → ℚ) (i : ℤ) : ℚ := ((i+1 : ℤ) : ℚ)*a (i+1)

theorem derivative_residue (a : ℤ → ℚ) :
    diffLaurent a (-1) = 0 := by simp [diffLaurent]

theorem exclude_simple (a : ℤ → ℚ) (t c : ℚ) (hc : c ≠ 0)
    (h : t*diffLaurent a (-1) = c) : False := by
  rw [derivative_residue,mul_zero] at h
  exact hc h.symm

theorem derivative_leading_pole (a : ℤ → ℚ) (d : ℕ) (hd : 0 < d)
    (h : a (-(d:ℤ)) ≠ 0) : diffLaurent a (-(d:ℤ)-1) ≠ 0 := by
  rw [diffLaurent, sub_add_cancel]
  apply mul_ne_zero _ h
  simp [hd.ne']

theorem extension_bound (degree p h e : ℕ)
    (hu : 2 ≤ e) (hb : p*(e*h) ≤ degree) : 2*p*h ≤ degree := by
  have hm := Nat.mul_le_mul_left p (Nat.mul_le_mul_right h hu)
  rw [show 2*p*h = p*(2*h) by ring]
  exact hm.trans hb

end RationalObstruction

section UniformBound

theorem maximum_group (a b e d Λ : ℚ)
    (ha : a ≤ Λ) (hb : b ≤ Λ) (hd : d < e) :
    max a (b-(e-d)) ≤ Λ := by
  apply max_le ha
  linarith

theorem strict_max_group (a b e d Λ : ℚ)
    (ha : a < Λ) (hb : b ≤ Λ) (hd : d < e) :
    max a (b-(e-d)) < Λ := by
  apply max_lt ha
  linarith

theorem total_bound (a b S H : ℚ)
    (ha : 0 < a) (hs : 0 < S)
    (hb : b*S < 1) (he : 2*H ≤ a*b) :
    2*H*S < a := by
  nlinarith [mul_le_mul_of_nonneg_right he hs.le, mul_lt_mul_of_pos_left hb ha]

theorem lower_line (B C L S d : ℚ)
    (hC : 1 ≤ C) (hd : 0 < 1-S*L-d)
    (he : C ≤ L+(B-C)*(1-S*L-d)) :
    1 ≤ L+(B-1)*(1-S*L-d) := by
  have h := mul_le_mul_of_nonneg_right (show B-C ≤ B-1 by linarith) hd.le
  linarith

theorem maximum_root_cap (A B S L d : ℚ)
    (ha : 0 < A) (hb : 1 ≤ B)
    (hd : 1 ≤ A*d)
    (he : 1 ≤ L+(B-1)*(1-S*L-d)) :
    (S*(B-1)-1)*(A*L) ≤ A*(B-2)-(B-1) := by
  nlinarith [mul_le_mul_of_nonneg_left he ha.le,
    mul_le_mul_of_nonneg_left hd (sub_nonneg.mpr hb)]

theorem uniform_integer_input (A B S L q h : ℚ)
    (hs : 1 ≤ S*(B-1)) (hq : 0 < q)
    (h₁ : 2*h ≤ q*A*L)
    (h₂ : (S*(B-1)-1)*(A*L) ≤ A*(B-2)-(B-1)) :
    2*h*(S*(B-1)-1) ≤ q*(A*(B-2)-(B-1)) := by
  nlinarith [mul_le_mul_of_nonneg_right h₁ (sub_nonneg.mpr hs),
     mul_le_mul_of_nonneg_left h₂ hq.le]

theorem first_obstruction (A q d l e : ℤ)
    (ha : 1 < A) (hq : 1 < q) (he : e=q*l-d)
    (hp : 1 ≤ e) (hl : 0 ≤ d*A-l*(q*A-1)) :
    q*A-1 ≤ d := by
  have ht : e*A ≤ l := by
    rw [he]
    nlinarith
  have hu : 0 ≤ q*A-1 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left ht (show 0 ≤ q by omega),
             mul_le_mul_of_nonneg_right hp hu]

theorem chain_threshold (q A B k r : ℤ)
    (he : k+1 < (q-r)*(A-B)) :
    k+r*A-(r*B-1) < q*(A-B) := by nlinarith

end UniformBound

#print axioms single_fiber_total
#print axioms automatic_long_chains
#print axioms automatic_two_step
#print axioms all_terminal_preimages
#print axioms terminal_degrees
#print axioms root_cost
#print axioms strict_growth
#print axioms interpolation_cost
#print axioms shorter_cost
#print axioms x_interpolation
#print axioms high_terms
#print axioms high_support
#print axioms low_support
#print axioms support_total
#print axioms difference_product
#print axioms residual_degree
#print axioms leading_y_impossible
#print axioms leading_delta_nonzero
#print axioms rational_moment
#print axioms pole_scale
#print axioms zero_row
#print axioms finite_contribution
#print axioms cover_finite
#print axioms cap_first_edge
#print axioms improve_first_edge
#print axioms short_side_contradiction
#print axioms first_face_filter
#print axioms strict_power
#print axioms derivative_row
#print axioms residue_divergence
#print axioms residue_jacobian
#print axioms triangle_loss
#print axioms residue_columns
#print axioms triangular_last
#print axioms triangular_injective
#print axioms lost_constant
#print axioms smaller_group
#print axioms split_bound
#print axioms split_margin
#print axioms early_margin
#print axioms nested_margin
#print axioms lower_pair
#print axioms positive_order
#print axioms pole_order_test
#print axioms rational_weight
#print axioms transverse_product
#print axioms transverse_nonzero
#print axioms derivative_residue
#print axioms exclude_simple
#print axioms derivative_leading_pole
#print axioms extension_bound
#print axioms maximum_group
#print axioms strict_max_group
#print axioms total_bound
#print axioms lower_line
#print axioms maximum_root_cap
#print axioms uniform_integer_input
#print axioms first_obstruction
#print axioms chain_threshold

end Remainders
