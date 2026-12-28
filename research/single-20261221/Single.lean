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
namespace Single

section Center
variable {K : Type*} [Field K] [CharZero K]
open Polynomial

-- G882: diagonal projection of a power of a linear form.
omit [CharZero K] in
theorem diagonal_binomial (a b : K) (m : ℕ) :
    ((C a * X + C b) ^ (2*m)).coeff m =
      (a*b)^m * (Nat.choose (2*m) m : K) := by
  rw [add_pow, finsetSum_coeff, Finset.sum_eq_single m]
  · rw [mul_pow, show 2*m-m=m by omega, ← map_pow, ← map_pow, mul_pow a b]
    simp only [coeff_mul_natCast, coeff_mul_C, coeff_C_mul, coeff_X_pow, ite_true]
    ring
  · intro i _ hi
    rw [mul_pow, ← map_pow, ← map_pow]
    simp only [coeff_mul_natCast, coeff_mul_C, coeff_C_mul_X_pow, ite_eq_right (Ne.symm hi), zero_mul]
  · intro h
    exact (h (mem_range.mpr (by omega))).elim

theorem diagonal_kernel (F : K[X]) (m : ℕ) :
    (X * derivative F - C (m : K) * F).coeff m = 0 := by
  cases m with
  | zero => simp
  | succ j =>
    rw [coeff_sub, coeff_X_mul, coeff_derivative, coeff_C_mul]
    push_cast
    ring

theorem diagonal_resonance (W : K[X]) {a b r c : K}
    (hc : c ≠ 0) (m : ℕ)
    (he : r • (X * derivative W - C (m : K) * W) =
      c • ((C a * X + C b) ^ (2*m) + (C b * X + C a) ^ (2*m))) :
    a*b=0 := by
  have eq := congrArg (fun T : K[X] => T.coeff m) he
  simp only [Polynomial.smul_eq_C_mul, coeff_C_mul, diagonal_kernel, mul_zero, coeff_add, diagonal_binomial,
    mul_comm b a] at eq
  have hn : (Nat.choose (2*m) m : K) ≠ 0 := by
    exact_mod_cast (Nat.ne_of_gt (Nat.choose_pos (by omega : m ≤ 2*m)))
  by_contra h
  have nz := mul_ne_zero (pow_ne_zero m h) hn
  rw [← two_mul] at eq
  exact mul_ne_zero hc (mul_ne_zero two_ne_zero nz) eq.symm

omit [CharZero K] in
theorem quadratic_residue (H g P r : K) (hr : r ≠ 0)
    (hg : g = -2*P*r^2) (hd : (1+H/r)*(1-H/r)=0) :
    g = -2*P*H^2 := by
  field_simp at hd
  rw [hg]
  linear_combination -2*P*hd

end Center

section PoleBudget
variable {K : Type*} [Field K]

-- G879: pP'Q - 2PQ' and the coefficient below it.
theorem next_term (p P Pt Q Qt B Bt D Dt : K)
    (h : p*Bt*Q - B*Qt + (p-1)*Pt*D - 2*P*Dt = 0) :
    p*(Bt*Q+B*Qt)-2*(Pt*D+P*Dt) = -(p+1)*(Pt*D-B*Qt) := by
  linear_combination h

theorem center_decomposition (p P Pt Q Qt B D c : K)
    (h : p*Pt*Q-2*P*Qt=c) :
    Pt*(p*B*Q-2*P*D)+2*P*(Pt*D-B*Qt)=c*B := by
  linear_combination B*h

-- G880: evaluate at a simple pole.  u and v are logarithmic derivatives.
theorem zero_at_pole (L u v b H K₀ : K)
    (hh : H ≠ 0)
    (he : 2*K₀ = H*(b*v+u+L))
    (hr : H^2*u+2*H*K₀=0) :
    L+2*u+b*v = 0 := by
  apply mul_left_cancel₀ (pow_ne_zero 2 hh)
  rw [mul_zero]
  linear_combination hr - H * he

theorem infinity_coeff (p s d : ℚ) (hp : 3 ≤ p)
    (hs : 0 ≤ s) (hd : 2*s+2 ≤ d) :
    s+1 ≤ 2*d-(2+4/(p+1))*(s+1) := by
  have hp0 : 0 < p+1 := by linarith
  have hr : 4/(p+1) ≤ 1 := by
    rw [div_le_iff₀ hp0]
    linarith
  have hh := mul_le_mul_of_nonneg_right hr (show 0 ≤ s+1 by linarith)
  linarith

theorem order_ascent (m b l j e r : ℤ) (hl : l < 2*b-1+e)
    (h : (2*m-2*j+2)*b-l-1+e ≤ r) :
    (2*m-2*j)*b < r := by
  linear_combination h + hl

theorem small_critical (b l e : ℤ) (hb : 1 ≤ b) (he : 0 ≤ e)
    (hl : 2*b-1+e ≤ l) (h : l ≤ 2) : b=1 ∧ (l=1 ∧ e=0 ∨ l=2) := by
  omega

theorem poles_insufficient (s d t a : ℤ)
    (hd : 2*s+2 ≤ d) (ht : 2*d-s-1 ≤ t)
    (ha : 3*(a-s-1) ≤ 2*t-2) : a<t := by
  omega

end PoleBudget

section SecondCount

theorem shortage {ι : Type*} (T : Finset ι) (b l : ι → ℤ) (s t : ℤ)
    (h : ∀ i ∈ T, 2*b i-1 ≤ l i)
    (hb : ∑ i ∈ T, b i = t+s)
    (hl : ∑ i ∈ T, l i ≤ 2*t-2) :
    2*s+2 ≤ ((T.filter (fun i => l i = 2*b i-1)).card : ℤ) := by
  have ha : ∑ i ∈ T, (2*b i - l i) ≤
      ∑ i ∈ T, if l i = 2*b i-1 then (1:ℤ) else 0 := by
    refine sum_le_sum ?_
    intro i hi
    specialize h i hi
    split <;> omega
  rw [sum_sub_distrib, ← mul_sum, hb, ← sum_filter, sum_const, nsmul_eq_mul, mul_one] at ha
  linarith

theorem second_poles (s n z : ℤ) (hs : 0 ≤ s)
    (hn : n ≤ s+1) (hz : z ≤ n+max 0 (s-1)) :
    z < 2*s+2 := by omega

end SecondCount

section BaseOperator
open Polynomial
variable {K : Type*} [Field K]

noncomputable def op (F R : K[X]) (v : K) : K[X] :=
  F * derivative R - C v * (derivative F * R)

theorem base_shift (F R : K[X]) (v : K) :
    op F (F*R) (v+1) = F * op F R v := by
  simp only [op, derivative_mul, map_add, map_one]
  ring

theorem base_subtract (F U V : K[X]) (a v : K) (h : op F U v = 1) :
    op F (V-C a*(F*U)) (v+1) = op F V (v+1) - C a * F := by
  have hx : op F (F*U) (v+1) = F := by rw [base_shift, h, mul_one]
  calc
    _ = op F V (v+1) - C a * op F (F*U) (v+1) := by
      simp only [op, map_sub, derivative_mul, derivative_C]
      ring
    _ = _ := by rw [hx]

theorem eval_at_root (F R : K[X]) (v b : K) (hb : F.eval b = 0) :
    (op F R v).eval b = -v * (derivative F).eval b * R.eval b := by
  simp only [op, eval_sub, eval_mul, eval_C, hb]
  ring

variable [CharZero K]

theorem times_derivative (F R : K[X]) (hf : 0 < F.natDegree) (hr : 0 < R.natDegree) :
    (F * derivative R).coeff (F.natDegree+R.natDegree-1) =
      F.leadingCoeff * R.leadingCoeff * (R.natDegree : K) := by
  have hF : F ≠ 0 := by
    intro h
    simp [h] at hf
  have hR : R ≠ 0 := by
    intro h
    simp [h] at hr
  have hd : derivative R ≠ 0 := by
    have ha : (derivative R).leadingCoeff ≠ 0 := by
      rw [leadingCoeff_derivative]
      exact mul_ne_zero (leadingCoeff_ne_zero.mpr hR) (by exact_mod_cast hr.ne')
    exact leadingCoeff_ne_zero.mp ha
  rw [show F.natDegree+R.natDegree-1 = (F * derivative R).natDegree by
    rw [natDegree_mul hF hd, natDegree_derivative]
    omega]
  rw [coeff_natDegree, leadingCoeff_mul, leadingCoeff_derivative, mul_assoc]

theorem low_degree (F R : K[X]) (v : K) (hf : 0 < F.natDegree)
    (hr : (R.natDegree : K) ≠ v * (F.natDegree : K))
    (hb : (op F R v).natDegree ≤ F.natDegree) : R.natDegree ≤ 1 := by
  by_contra! h
  have hp : 0 < R.natDegree := by omega
  have hc := coeff_eq_zero_of_natDegree_lt (p := op F R v)
    (show (op F R v).natDegree < F.natDegree+R.natDegree-1 by omega)
  unfold op at hc
  rw [coeff_sub, coeff_C_mul, times_derivative F R hf hp, mul_comm (derivative F) R,
    add_comm F.natDegree R.natDegree, times_derivative R F hp hf] at hc
  have f : F ≠ 0 := by intro hx; simp [hx] at hf
  have r : R ≠ 0 := by intro hx; simp [hx] at hp
  apply mul_ne_zero (mul_ne_zero (leadingCoeff_ne_zero.mpr f) (leadingCoeff_ne_zero.mpr r))
    (sub_ne_zero.mpr hr)
  linear_combination hc

end BaseOperator

section ThreeRoots

-- G917: local check after clearing r*(r+1).
theorem real_recurrence (r s : ℚ) :
    (3*r+1)*r*(r+1) = (6*r+1)*(r+1-2*s)*r -
      3*r*(r+1-2*s)*(r-2*s) + 12*r*s*(s-1/3) := by ring

theorem small_invariant {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (t J : K) (h : 12+3*t < 6+6*t)
    (hj : J*(4+t*(t+3)^2) = 27) : 0 < J ∧ 2*J < 1 := by
  have ht : 0 < t-2 := by linarith
  have hprod : 0 < (t-2)*(t^2+8*t+25) :=
    mul_pos ht (by nlinarith [sq_nonneg t])
  have hd : 54 < 4+t*(t+3)^2 := by linarith
  have h0 : 0 < J := by
    by_contra! h0
    have := mul_nonpos_of_nonpos_of_nonneg h0 (show 0 ≤ 4+t*(t+3)^2 by linarith)
    linarith
  exact ⟨h0, by linarith [mul_lt_mul_of_pos_left hd h0]⟩

theorem valuation_threshold (n m p d D : ℚ) (hn : 5 ≤ n) (hm : m=2*n+3)
    (hp : 5 ≤ p) (hd : 0 < d) (he : n*D=m*d)
    (hb : min (1+d) (p*d) ≤ D) : 1 < (p-1)*d := by
  have h0 : 0 < n := by linarith
  have hm' : m < 3*n := by linarith
  have hh : D < 3*d := by
    apply lt_of_mul_lt_mul_left _ h0.le
    rw [he]
    nlinarith [mul_lt_mul_of_pos_right hm' hd]
  have hp' : 5*d ≤ p*d := mul_le_mul_of_nonneg_right hp hd.le
  rcases min_le_iff.mp hb with ha|ha <;> nlinarith

-- G920: two monomials of equal minimum valuation cannot coexist.
theorem no_odd_collision (n r x e l : ℤ) (hn : n=3*r-1)
    (hx : 0 < x) (hx' : x < n)
    (he : x*(n+3) = l*e*n) : False := by
  have hd : n ∣ x := by
    use r*l*e - (r+1)*x
    linear_combination r*he + x*hn
  exact (not_le.mpr hx') (Int.le_of_dvd hx hd)

-- G921: the denominator bound after removal of three rational roots.
theorem no_even_collision (n r x e l : ℤ) (hn : n=3*r-1)
    (hl : 0 < l) (hl' : l ≤ n-2)
    (he : x*n = l*(e*n+2*n+3)) : False := by
  have hd : n ∣ l := by
    use r*x - (r*(e+2)+1)*l
    linear_combination -r*he + l*hn
  have := Int.le_of_dvd hl hd
  omega

end ThreeRoots

section AdditionalBounds

theorem weight_cutoff (d r k : ℤ) (hd : 0 < d) (hr : 0 ≤ r)
    (h : 4*k*r < (d+1)^2) (hd' : d ≤ 2) (hk' : 3 ≤ k) :
    r=0 := by
  by_contra hne
  have hr' : 1 ≤ r := by omega
  have : 3 ≤ k*r := by nlinarith
  nlinarith

theorem two_clusters (s : ℤ) (h : 1 < 2*s) (h' : -1 ≤ 1-s) :
    s=1 ∨ s=2 := by omega

theorem three_clusters (s t : ℤ) (h : 1 ≤ s)
    (ha : 1-s < t) (hb : t < 2*s) (hc : t ≤ 4-2*s) :
    (s=1 ∧ t=1) ∨ (s=2 ∧ t=0) := by omega

theorem affine_bound (u h : ℕ) (hu : 2 ≤ u) (hh : 1 ≤ h)
    (hp : u*h ≤ 2*h+2) (ht : u*h ≠ 2) :
    (u=2 ∧ 2 ≤ h) ∨ (u=3 ∧ h ≤ 2) ∨ (u=4 ∧ h=1) := by
  have : u ≤ 4 := by nlinarith
  rcases show u=2 ∨ u=3 ∨ u=4 by omega with rfl|rfl|rfl <;> omega

theorem scale_identity {K : Type*} [Field K] (a b c L : K) (n u : ℕ)
    (h : a*b^n = c) (h' : b^u = a*L) :
    b^(n+u) = c*L := by rw [pow_add, h', ← h]; ring

end AdditionalBounds

#print axioms diagonal_binomial
#print axioms diagonal_kernel
#print axioms diagonal_resonance
#print axioms quadratic_residue
#print axioms next_term
#print axioms center_decomposition
#print axioms zero_at_pole
#print axioms infinity_coeff
#print axioms order_ascent
#print axioms small_critical
#print axioms poles_insufficient
#print axioms shortage
#print axioms second_poles
#print axioms base_shift
#print axioms base_subtract
#print axioms eval_at_root
#print axioms times_derivative
#print axioms low_degree
#print axioms real_recurrence
#print axioms small_invariant
#print axioms valuation_threshold
#print axioms no_odd_collision
#print axioms no_even_collision
#print axioms weight_cutoff
#print axioms two_clusters
#print axioms three_clusters
#print axioms affine_bound
#print axioms scale_identity

end Single
