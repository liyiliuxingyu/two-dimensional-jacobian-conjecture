import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace LogGap

open Set Real

theorem segmentBound (f g : ℝ → ℝ) (a b C : ℝ)
    (h : ∀ t, HasDerivAt f (g t) t)
    (h2 : ∀ t, HasDerivAt g (deriv g t) t)
    (lo : ∀ t ∈ Icc a b, -C ≤ deriv g t)
    (ha : f a = 0) (hb : f b = 0)
    (z : ℝ) (hz : z ∈ Icc a b) : f z ≤ C/2 * ((z-a)*(b-z)) := by
  let u := fun x => f x - C/2 * ((x-a)*(b-x))
  let v := fun x => g x - C/2 * (1*(b-x)+(x-a)*(-1))
  have hu : ∀ x, HasDerivAt u (v x) x := by
    intro x
    exact (h x).fun_sub ((((hasDerivAt_id' x).sub_const a).fun_mul
      ((hasDerivAt_id' x).const_sub b)).const_mul (C/2))
  have hv : ∀ x, HasDerivAt v (deriv g x + C) x := by
    intro x
    have hv1 := (((hasDerivAt_id' x).const_sub b).const_mul 1).fun_add
      (((hasDerivAt_id' x).sub_const a).mul_const (-1))
    have hv2 := (h2 x).fun_sub (hv1.const_mul (C/2))
    convert hv2 using 1
    ring
  have du : deriv u = v := funext (fun x => (hu x).deriv)
  have hc : ConvexOn ℝ (Icc a b) u := by
    apply convexOn_of_deriv2_nonneg' (convex_Icc a b)
    · exact fun x _ => (hu x).differentiableAt.differentiableWithinAt
    · rw [du]
      exact fun x _ => (hv x).differentiableAt.differentiableWithinAt
    · intro x hx
      change 0 ≤ deriv (deriv u) x
      rw [du,(hv x).deriv]
      linarith [lo x hx]
  have ab := hz.1.trans hz.2
  have bound := hc.le_max_of_mem_Icc (left_mem_Icc.mpr ab) (right_mem_Icc.mpr ab) hz
  simpa [u,ha,hb,sub_nonpos] using bound

theorem oscillation (f g V : ℝ → ℝ) (a b K : ℝ)
    (h : ∀ t, HasDerivAt f (g t) t)
    (h2 : ∀ t, HasDerivAt g (-V t * f t) t)
    (lo : ∀ t, V t ≤ K)
    (ha : f a = 0) (hb : f b = 0)
    (pos : ∀ t ∈ Icc a b, 0 ≤ f t)
    (nz : ∃ z ∈ Icc a b, 0 < f z) :
    8 ≤ K*(b-a)^2 := by
  obtain ⟨z,hz,hzp⟩ := nz
  obtain ⟨x,hx,hxm⟩ := isCompact_Icc.exists_isMaxOn ⟨z,hz⟩
    (f:=f) (fun t _ => (h t).continuousAt.continuousWithinAt)
  have xp := hzp.trans_le (hxm hz)
  have hk : 0 ≤ K := by
    by_contra! hneg
    have hh : ∀ t ∈ Icc a b, -(0:ℝ) ≤ deriv g t := by
      intro t ht
      rw [neg_zero,(h2 t).deriv]
      exact mul_nonneg (neg_nonneg.mpr ((lo t).trans hneg.le)) (pos t ht)
    have eq := segmentBound f g a b 0 h
      (fun t => by rw [(h2 t).deriv]; exact h2 t) hh ha hb x hx
    linarith
  have hh : ∀ t ∈ Icc a b, -(K*f x) ≤ deriv g t := by
    intro t ht
    rw [(h2 t).deriv,neg_mul,neg_le_neg_iff]
    exact mul_le_mul (lo t) (hxm ht) (pos t ht) hk
  have eq := segmentBound f g a b (K*f x) h
    (fun t => by rw [(h2 t).deriv]; exact h2 t) hh ha hb x hx
  have hbnd : 4*((x-a)*(b-x)) ≤ (b-a)^2 := by
    nlinarith [sq_nonneg (a+b-2*x)]
  apply le_of_mul_le_mul_right _ xp
  linarith [mul_le_mul_of_nonneg_left hbnd (mul_nonneg hk xp.le)]

noncomputable def potential (l α x : ℝ) :=
  (l+α/2)*x - x^2/4 - (α-1)^2/4

noncomputable def cap (l α : ℝ) := l^2 + (l+1/2)*α - 1/4

theorem capBound (l α x : ℝ) : potential l α x ≤ cap l α := by
  unfold potential cap
  nlinarith [sq_nonneg (2*l+α-x)]

noncomputable def weight (α t : ℝ) := exp (((α-1)*t-exp t)/2)
noncomputable def factor (α t : ℝ) := (α-1-exp t)/2

theorem weightD (α t : ℝ) :
    HasDerivAt (weight α) (weight α t * factor α t) t := by
  have h := (((((hasDerivAt_id' t).const_mul (α-1)).fun_sub
    (Real.hasDerivAt_exp t))).div_const 2).exp
  unfold weight factor
  simpa only [mul_one] using h

theorem factorD (α t : ℝ) :
    HasDerivAt (factor α) (-exp t/2) t := by
  exact ((Real.hasDerivAt_exp t).const_sub (α-1)).div_const 2

noncomputable def normY (α : ℝ) (Y : ℝ → ℝ) (t : ℝ) := weight α t * Y (exp t)
noncomputable def normG (α : ℝ) (Y Z : ℝ → ℝ) (t : ℝ) :=
  weight α t * (factor α t * Y (exp t) + Z (exp t)*exp t)

theorem normYD (α : ℝ) (Y Z : ℝ → ℝ)
    (hy : ∀ x, HasDerivAt Y (Z x) x) (t : ℝ) :
    HasDerivAt (normY α Y) (normG α Y Z t) t := by
  have hz := (hy _).comp t (Real.hasDerivAt_exp t)
  have h := (weightD α t).fun_mul hz
  unfold normY normG
  convert h using 1
  · rfl
  simp only [Function.comp_apply]
  ring

theorem normGD (l α : ℝ) (Y Z H : ℝ → ℝ)
    (hy : ∀ x, HasDerivAt Y (Z x) x) (hz : ∀ x, HasDerivAt Z (H x) x)
    (ode : ∀ x, x * H x + (α-x)*Z x + l*Y x = 0) (t : ℝ) :
    HasDerivAt (normG α Y Z) (-potential l α (exp t) * normY α Y t) t := by
  have h := (weightD α t).fun_mul
    (((factorD α t).fun_mul ((hy _).comp t (Real.hasDerivAt_exp t))).fun_add
      (((hz _).comp t (Real.hasDerivAt_exp t)).fun_mul (Real.hasDerivAt_exp t)))
  unfold normY normG
  convert h using 1
  · rfl
  simp only [Function.comp_apply,factor,potential]
  linear_combination -(weight α t * exp t) * ode (exp t)

theorem laguerreInterval (l α a b : ℝ) (Y Z H : ℝ → ℝ)
    (hy : ∀ x, HasDerivAt Y (Z x) x) (hz : ∀ x, HasDerivAt Z (H x) x)
    (ode : ∀ x, x * H x + (α-x)*Z x + l*Y x = 0)
    (ha : Y (exp a) = 0) (hb : Y (exp b) = 0)
    (pos : ∀ t ∈ Icc a b, 0 ≤ Y (exp t))
    (nz : ∃ t ∈ Icc a b, 0 < Y (exp t)) :
    8 ≤ cap l α * (b-a)^2 := by
  refine oscillation (normY α Y) (normG α Y Z) (fun t => potential l α (exp t))
    a b (cap l α) (normYD α Y Z hy) (normGD l α Y Z H hy hz ode)
    (fun t => capBound l α (exp t)) ?_ ?_ ?_ ?_
  · simp [normY,ha]
  · simp [normY,hb]
  · exact fun t ht => mul_nonneg (exp_pos _).le (pos t ht)
  · obtain ⟨t,ht,he⟩ := nz
    exact ⟨t,ht,mul_pos (exp_pos _) he⟩

theorem stepBound (l α h : ℝ) (hl : 2 ≤ l)
    (hh : 0 < h) (hlh : l*h ≤ 2) (hhα : α*h ≤ 2-l*h+h) :
    cap l α * h^2 < 8 := by
  have hl0 : 0 < l := by linarith
  have hh1 : h ≤ 1 := by nlinarith
  have h1 : (l+1/2)*h ≤ 5/2 := by linarith
  have h2 : (l+1/2)*h*(2+h) ≤ 5/2*(2+1) :=
    mul_le_mul h1 (by linarith) (by positivity) (by norm_num)
  have h3 := mul_le_mul_of_nonneg_left hhα (show 0 ≤ (l+1/2)*h by positivity)
  unfold cap
  linarith [show 0 ≤ (l/2+1/4)*h^2 by positivity]

theorem laguerreGap (l α h a b : ℝ) (Y Z H : ℝ → ℝ)
    (hl : 2 ≤ l) (hh : 0 < h) (hlh : l*h ≤ 2) (hhα : α*h ≤ 2-l*h+h)
    (hy : ∀ x, HasDerivAt Y (Z x) x) (hz : ∀ x, HasDerivAt Z (H x) x)
    (ode : ∀ x, x * H x + (α-x)*Z x + l*Y x = 0)
    (ha : Y (exp a) = 0) (hb : Y (exp b) = 0)
    (pos : ∀ t ∈ Icc a b, 0 ≤ Y (exp t))
    (nz : ∃ t ∈ Icc a b, 0 < Y (exp t)) :
    h < b-a := by
  have h1 := laguerreInterval l α a b Y Z H hy hz ode ha hb pos nz
  have h2 := stepBound l α h hl hh hlh hhα
  obtain ⟨t,ht,_⟩ := nz
  have hab := ht.1.trans ht.2
  have hk : 0 < cap l α := by
    by_contra! hn
    linarith [mul_nonpos_of_nonpos_of_nonneg hn (sq_nonneg (b-a))]
  by_contra! h3
  have hs : (b-a)^2 ≤ h^2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_left hs hk.le]

open Polynomial

noncomputable def rising (α : ℝ) : ℕ → ℝ
  | 0 => 1
  | k+1 => rising α k * (α+k)

theorem risingPos (α : ℝ) (ha : 0 < α) (n : ℕ) : 0 < rising α n := by
  induction n with
  | zero => simp [rising]
  | succ k ih =>
    rw [rising]
    exact mul_pos ih (by positivity)

theorem binomReal (l k : ℕ) :
    (l.choose (k+1):ℝ)*(k+1) = (l.choose k:ℝ)*((l:ℝ)-k) := by
  by_cases hk : k ≤ l
  · rw [← Nat.cast_sub hk]
    exact_mod_cast Nat.choose_succ_right_eq l k
  rw [Nat.choose_eq_zero_of_lt (show l < k+1 by omega),
      Nat.choose_eq_zero_of_lt (show l < k by omega)]
  simp

theorem coefficientStep (l k : ℕ) (α r : ℝ) (ha : 0<α) :
    (k+1:ℝ)*(α+k)*(r*(-1)^(k+1)*(l.choose (k+1):ℝ)/rising α (k+1)) +
    ((l:ℝ)-k)*(r*(-1)^k*(l.choose k:ℝ)/rising α k) = 0 := by
  have hp := risingPos α ha k
  have hn : 0 < α+(k:ℝ) := by positivity
  rw [rising,pow_succ]
  field_simp
  linear_combination -(r*(-1)^k) * binomReal l k

theorem laguerreEquation (l : ℕ) (α r : ℝ) (ha : 0<α) (p : ℝ[X])
    (hp : ∀ k : ℕ, p.coeff k = r*(-1)^k*(l.choose k:ℝ)/rising α k) :
    X*derivative (derivative p)+(C α-X)*derivative p+C (l:ℝ)*p=0 := by
  have step : ∀ k : ℕ, (k+1:ℝ)*(α+k)*p.coeff (k+1)+((l:ℝ)-k)*p.coeff k = 0 := by
    intro k
    rw [hp,hp]
    exact coefficientStep l k α r ha
  ext k
  rw [sub_mul,coeff_add,coeff_add,coeff_sub,coeff_C_mul,coeff_C_mul,coeff_zero]
  cases k with
  | zero =>
    have vanish : ∀ q : ℝ[X], (X*q).coeff 0=0 := by
      intro q
      rw [coeff_zero_eq_eval_zero,eval_mul,eval_X,zero_mul]
    rw [vanish,vanish,coeff_derivative]
    linear_combination step 0
  | succ k =>
    rw [coeff_X_mul,coeff_X_mul,coeff_derivative,coeff_derivative,
        coeff_derivative,Nat.cast_succ]
    have hs := step (k+1)
    rw [Nat.cast_succ] at hs
    linear_combination hs

theorem polynomialGap (l : ℕ) (α h r a b : ℝ) (p : ℝ[X]) (hα : 0<α)
    (hl : 2 ≤ (l:ℝ)) (hh : 0 < h) (hlh : l*h ≤ 2) (hhα : α*h ≤ 2-l*h+h)
    (hp : ∀ k : ℕ, p.coeff k = r*(-1)^k*(l.choose k:ℝ)/rising α k)
    (ha : p.eval (exp a) = 0) (hb : p.eval (exp b) = 0)
    (pos : ∀ t ∈ Icc a b, 0 ≤ p.eval (exp t))
    (nz : ∃ t ∈ Icc a b, 0 < p.eval (exp t)) :
    h < b-a := by
  have eq := laguerreEquation l α r hα p hp
  refine laguerreGap l α h a b (fun x => p.eval x)
    (fun x => (derivative p).eval x) (fun x => (derivative (derivative p)).eval x)
    hl hh hlh hhα p.hasDerivAt (derivative p).hasDerivAt ?_ ha hb pos nz
  intro x
  have hx := congrArg (eval x) eq
  simpa only [eval_add,eval_mul,eval_sub,eval_X,eval_C,eval_zero] using hx

#print axioms segmentBound
#print axioms oscillation
#print axioms capBound
#print axioms weightD
#print axioms factorD
#print axioms normYD
#print axioms normGD
#print axioms laguerreInterval
#print axioms stepBound
#print axioms laguerreGap
#print axioms risingPos
#print axioms binomReal
#print axioms coefficientStep
#print axioms laguerreEquation
#print axioms polynomialGap

end LogGap
