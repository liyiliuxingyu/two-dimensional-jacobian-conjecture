import Mathlib.LinearAlgebra.Lagrange
import Mathlib.RingTheory.Valuation.Basic
import Mathlib.Algebra.Order.GroupWithZero.WithZero
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Polynomial

namespace Rulings

section Interpolation

variable {K ι : Type*} [Field K] [DecidableEq ι]
    (v : AddValuation K (WithTop ℤ))

theorem orderProd (s : Finset ι) (g : ι → K) :
    v (∏ j ∈ s, g j) = ∑ j ∈ s, v (g j) := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.prod_insert hi, v.map_mul, ih, Finset.sum_insert hi]

theorem orderRatio {a b : K} {B D : ℤ} (ha : ↑B ≤ v a) (hb : v b ≤ ↑D) :
    ↑(B-D) ≤ v (a/b) := by
  have hn : b ≠ 0 := fun h => by
    rw [h, v.map_zero] at hb
    exact WithTop.coe_ne_top (top_le_iff.mp hb)
  apply (WithTop.add_le_add_iff_right (v.ne_top_iff.mpr hn)).mp
  rw [← v.map_mul, div_mul_cancel₀ a hn]
  refine (add_le_add_right hb _).trans ?_
  rw [← WithTop.coe_add, sub_add_cancel]
  exact ha

variable {s : Finset ι} {z : ι → K} {P : K[X]} {B D : ℤ}

theorem leadingBound (hz : Set.InjOn z ↑s) (hdeg : (s.card : WithBot ℕ) = P.degree + 1)
    (hv : ∀ i ∈ s, ↑B ≤ v (P.eval (z i)))
    (hd : ∀ i ∈ s, ∑ j ∈ s.erase i, v (z i-z j) ≤ ↑D) :
    ↑(B-D) ≤ v P.leadingCoeff := by
  rw [Lagrange.leadingCoeff_eq_sum hz hdeg]
  apply v.map_le_sum
  intro i hi
  apply orderRatio v (hv i hi)
  rw [orderProd]
  exact hd i hi

theorem valueBound (hz : Set.InjOn z ↑s) (hdeg : P.degree < s.card)
    (hv : ∀ i ∈ s, ↑B ≤ v (P.eval (z i)))
    (hd : ∀ i ∈ s, ∑ j ∈ s.erase i, v (z i-z j) ≤ ↑D)
    (y : K) (hy : ∀ i ∈ s, 0 ≤ v (y - z i)) :
    ↑(B-D) ≤ v (P.eval y) := by
  conv_rhs => rw [Lagrange.eq_interpolate hz hdeg, Lagrange.interpolate_apply, eval_finsetSum]
  apply v.map_le_sum
  intro i hi
  rw [eval_mul, eval_C, Lagrange.basis, eval_prod]
  simp only [Lagrange.basisDivisor, eval_mul, eval_sub, eval_X, eval_C,
    Finset.prod_mul_distrib, Finset.prod_inv_distrib]
  rw [← mul_assoc, ← div_eq_mul_inv, v.map_mul]
  refine le_add_of_le_of_nonneg (orderRatio v (hv i hi) ?_) ?_
  · rw [orderProd]
    exact hd i hi
  · rw [orderProd]
    exact Finset.sum_nonneg fun j hj => hy j (Finset.mem_of_mem_erase hj)

omit [DecidableEq ι] in
theorem groupBound {u : Finset ι} {g : ι → K} {same : ι → Prop}
    [DecidablePred same] {A C : ℤ}
    (hs : ∀ j ∈ u, same j → v (g j) ≤ ↑A)
    (ho : ∀ j ∈ u, ¬ same j → v (g j) ≤ ↑C) :
    ∑ j ∈ u, v (g j) ≤
      ↑((u.card : ℤ)*C + ((u.filter same).card : ℤ)*(A-C)) := by
  have h : ∀ j ∈ u, v (g j) ≤ (↑C : WithTop ℤ) +
        (if same j then ↑(A-C) else 0) := by
    intro j hj
    split
    · rename_i h
      rw [← WithTop.coe_add, add_sub_cancel]
      exact hs j hj h
    · rename_i h
      rw [add_zero]
      exact ho j hj h
  refine (Finset.sum_le_sum h).trans ?_
  rw [Finset.sum_add_distrib, ← Finset.sum_filter, Finset.sum_const, Finset.sum_const]
  have smulCast (n : ℕ) (x : ℤ) : n • (↑x : WithTop ℤ) = ↑((n:ℤ)*x) := by
    induction n with
    | zero => simp
    | succ n h =>
      rw [succ_nsmul, h, ← WithTop.coe_add, Nat.cast_succ, add_mul, one_mul]
  rw [smulCast, smulCast, ← WithTop.coe_add]

end Interpolation

-- The denominator exponent with n other points and u in the same group.
theorem balanceTwo (n u : ℤ) (h : 2*u ≤ n) :
    n*(-1) + u*(1-(-1)) ≤ 0 := by omega

theorem reducedRatio (r q g : ℤ) (h : 2 ≤ q) (hq : q < r) (hg : 1 ≤ g) :
    g*r + 1 ≤ (r-1)*(g*q) := by
  have h0 : r+1 ≤ (r-1)*q := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h0 (show 0 ≤ g by omega)]

theorem twoPoles (a b r n u : ℤ) (h : a+1 ≤ (r-1)*b)
    (h₁ : r*u ≤ n) (hu : 0 ≤ u) (hb : 0 ≤ b) :
    n*(-b)+u*(a+1-(-b)) ≤ 0 := by
  nlinarith [mul_le_mul_of_nonneg_left h hu, mul_le_mul_of_nonneg_right h₁ hb]

theorem zeroAndPole (a b g n u : ℤ) (hb : 1 ≤ b) (h : g ≤ a-b)
    (hn : 0 ≤ n) (hu : 0 ≤ u) (h₁ : a*u ≤ g*n) :
    n*b+u*(a+1-b) ≤ a*n := by
  nlinarith [mul_le_mul_of_nonneg_right h hn]

theorem strictDegree (dx dy a : ℤ) (ha : 1 ≤ a) (h : 1-a*dy ≤ -a*dx) : dx < dy := by
  by_contra! h'
  nlinarith

theorem conjugateOrder (n u e : ℤ) :
    n*(-e-1)+u*((1-e)-(-e-1)) = -(e+1)*n+2*u := by ring

theorem conjugateSupport (n u e b p : ℤ) (h : b+(e+1)*n-2*u ≤ e*p) :
    b+2*(n-u) ≤ e*p + (1-e)*n := by linarith

-- Strict growth propagates along a shortest chain of coordinate pencils.
theorem convexChain (d : ℕ → ℤ) (k : ℕ) (first : d 0 < d 1)
    (step : ∀ i, i < k → 2*d (i+1) ≤ d i + d (i+2)) :
    d k < d (k+1) := by
  induction k with
  | zero => exact first
  | succ k ih =>
    have h := ih (fun i hi => step i (by omega))
    have b := step k (by omega)
    change d (k+1) < d (k+2)
    omega

theorem uniqueMinimum (d : ℕ → ℤ) (k : ℕ) (first : d 0 < d 1)
    (last : d (k+1) < d k)
    (step : ∀ i, i < k → 2*d (i+1) ≤ d i + d (i+2)) : False :=
  (not_lt_of_ge (convexChain d k first step).le) last

theorem leaf (z h r : ℤ) (neg : z < 0) (adj : z = -2+2*h+r)
    (hh : 0 ≤ h) (hr : 0 ≤ r) (touch : 1 ≤ h+r) :
    z = -1 ∧ h = 0 ∧ r = 1 := by omega

theorem oneException (a b n : ℤ) (ha : n ≤ 2*a) (hb : n ≤ 2*b)
    (h : a+b ≤ n-1) : False := by omega

theorem minimalDegree (e l m : ℤ) (hm : 0 < m) (h : l*m ≤ e*m) : l ≤ e := by
  nlinarith


-- Two groups in G239, including the equality case when the degree is even.
theorem atDegenerateEnd {K ι : Type*} [Field K] [DecidableEq ι]
    (v : AddValuation K (WithTop ℤ)) {s : Finset ι}
    {z : ι → K} {P : K[X]} {B : ℤ} (same : ι → ι → Prop)
    [∀ i, DecidablePred (same i)] (hz : Set.InjOn z ↑s)
    (hdeg : (s.card : WithBot ℕ) = P.degree + 1)
    (hv : ∀ i ∈ s, ↑B ≤ v (P.eval (z i)))
    (hs : ∀ i ∈ s, ∀ j ∈ s.erase i, same i j → v (z i-z j) ≤ ↑(1 : ℤ))
    (ho : ∀ i ∈ s, ∀ j ∈ s.erase i, ¬same i j → v (z i-z j) ≤ ↑(-1 : ℤ))
    (hc : ∀ i ∈ s, 2*((s.erase i).filter (same i)).card ≤ (s.erase i).card) :
    ↑B ≤ v P.leadingCoeff := by
  have H : ∀ i ∈ s, ∑ j ∈ s.erase i, v (z i - z j) ≤ (↑(0:ℤ) : WithTop ℤ) := by
    intro i hi
    refine (groupBound v (same := same i) (g := fun j => z i - z j)
              (hs i hi) (ho i hi)).trans ?_
    apply WithTop.coe_le_coe.mpr
    apply balanceTwo
    exact_mod_cast hc i hi
  simpa only [sub_zero] using leadingBound v hz hdeg hv H


-- G243b. Iterating in a second affine fiber coordinate.
theorem drift (w : ℕ → ℤ) (a : ℤ) (n : ℕ)
    (h : ∀ i, i < n → w (i+1) ≤ w i + a) :
    w n ≤ w 0 + n*a := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h₀ := ih fun i hi => h i (by omega)
    have h₁ := h n (by omega)
    push_cast
    linarith

theorem uniqueness (n : ℕ) (w : ℕ → ℤ) (d : ℤ) (hn : 0 < (n:ℤ))
    (hd : (n:ℤ) ≤ d) (hw : w 0 = 0) (last : w n = n*d)
    (h : ∀ i, i < n → w (i+1) ≤ w i + ((n:ℤ)-1)) : False := by
  have H := drift w ((n:ℤ)-1) n h
  nlinarith

-- G244c–d. No upper end with a pole of t once d ≥ n.
theorem noPole (q c n d : ℤ) (hq : 0 < q) (hc : 1 < c)
    (hn : 0 < n) (hd : n ≤ d) (h : d*q ≤ n*(q+1-c)) : False := by
  nlinarith [mul_le_mul_of_nonneg_right hd (show 0 ≤ q by omega),
    mul_pos hn (show 0 < c-1 by omega)]

theorem forcedRoot (q c n a : ℤ) (hq : 0 < q) (hc : 1 < c)
    (hn : 0 < n) (h : -a*q ≤ n*(-q+1-c)) :
    n < a ∧ n*(c-1) ≤ (a-n)*q := by
  have h₀ : n*(c-1) ≤ (a-n)*q := by linarith
  constructor
  · by_contra! h₁
    have h₂ := mul_nonpos_of_nonpos_of_nonneg (show a-n ≤ 0 by omega) hq.le
    nlinarith [mul_pos hn (show 0 < c-1 by omega)]
  · exact h₀

theorem axisCost (r e n d : ℤ) (hr : 0 < r) (hd : n < d)
    (h : d*r ≤ n*(r+e)) : 0 < (d-n)*r ∧ (d-n)*r ≤ n*e :=
  ⟨mul_pos (by omega) hr, by linarith⟩

-- G245–246. A nonzero leading coefficient at exponent 1-n kills all rotations.
theorem allConjugates {K : Type*} [Field K] (u c : K) (n : ℕ)
    (hc : c ≠ 0) (h : u^n = 1) (h₁ : c*u = c*u^n) : u = 1 := by
  rw [h] at h₁
  exact mul_left_cancel₀ hc h₁

theorem excess (n N M h a : ℤ) (h₀ : h < a)
    (hp : 0 < h) (lo : a-h ≤ M) (hi : M*h ≤ (a-h)*(n-N)) :
    N ≤ n-h := by
  by_contra! h₁
  nlinarith [mul_le_mul_of_nonneg_right lo hp.le,
    mul_pos (show 0 < a-h by omega) (show 0 < h-(n-N) by omega)]

theorem indexAtInfinity (l e n : ℤ) (he : 2 ≤ e) (hn : 0 < n)
    (h : n*l-n ≤ n*e) (flat : e ≤ l-1) : l=e+1 ∧ 3 ≤ l := by
  have h₁ : l ≤ e+1 := by nlinarith
  omega

-- G250. Keep the original line and eliminate the excess in two orders.
theorem endInequalities (B C D S k t Z W : ℚ)
    (h₁ : C*(k+S*t+Z) ≤ W) (h₂ : B*(k+S*t+Z)-(B+D)*k ≤ W)
    (h₃ : W ≤ t+(B-C)*Z) :
    C*k+(S*C-1)*t ≤ (B-2*C)*Z ∧ (S*B-1)*t+C*Z ≤ D*k :=
  ⟨by linarith, by linarith⟩

theorem endEliminate (B C D S k t Z : ℚ) (hC : 0 ≤ C) (hB : 0 ≤ B-2*C)
    (h₁ : C*k+(S*C-1)*t ≤ (B-2*C)*Z) (h₂ : (S*B-1)*t+C*Z ≤ D*k) :
    (B-C)*(S*(B-C)-1)*t ≤ (D*(B-2*C)-C^2)*k := by
  linarith only [mul_le_mul_of_nonneg_left h₁ hC, mul_le_mul_of_nonneg_left h₂ hB]

theorem sumEliminate (B C D T F E M L : ℚ) (hC : 0 ≤ C) (hB : 0 ≤ B-2*C)
    (h₁ : E*M ≤ L*((B-2*C)*(D+T-F)-C*(B-T)))
    (h₂ : E*M ≤ L*(D*(B-T-C)+C*(F-T))) :
    (B-C)*E*M ≤ L*(D*(B-2*C)-C^2)*(B-T) := by
  linarith only [mul_le_mul_of_nonneg_left h₁ hC, mul_le_mul_of_nonneg_left h₂ hB]

theorem monotoneCost (B C S : ℚ) :
    (B-2)*(S*(B-C)-1)-(B-2*C)*(S*(B-1)-1) = (C-1)*(S*B-2) := by
  ring

-- G251. The two endpoint coordinates use one and the same weight.
theorem inverseVertex (a b D L W K R l : ℚ) (hK : K ≠ 0) (hl : l ≠ 0)
    (h₁ : W=R*D-K*a) (h₂ : W=R*L-K*b) (h₃ : l*W=D*(R-K)) :
    (a-D)*(l*L-D)=(b-L)*D*(l-1) := by
  apply mul_left_cancel₀ hK
  have f : K*(a-D)*l = (R-K)*D*(l-1) := by
    linarith only [congrArg (fun t : ℚ => l*t) h₁, h₃]
  have g : K*(b-L)*l = (R-K)*(l*L-D) := by
    linarith only [congrArg (fun t : ℚ => l*t) h₂, h₃]
  apply mul_left_cancel₀ hl
  linarith only [congrArg (fun t : ℚ => t*(l*L-D)) f, congrArg (fun t : ℚ => t*D*(l-1)) g]

-- G253. Denominator changes multiply the new degree only.
theorem dropFormula (a b f N d E : ℚ) :
    N*(a*(1-d)-E)-f*N*(b*(1-d)-E) =
      (a-f*b)*N*(1-d)+(f-1)*N*E := by ring

theorem chargeStrict (a b f N d E : ℚ) (hN : 0 < N) (hE : 0 < E)
    (hd : d < 1) (hf : 1 ≤ f) (hab : f*b ≤ a) (hlt : b < a) :
    f*N*(b*(1-d)-E) < N*(a*(1-d)-E) := by
  apply sub_pos.mp
  rw [dropFormula]
  rcases hf.eq_or_lt with he | he
  · subst f
    simp only [one_mul, sub_self, zero_mul, add_zero]
    exact mul_pos (mul_pos (sub_pos.mpr hlt) hN) (sub_pos.mpr hd)
  · exact add_pos_of_nonneg_of_pos
      (mul_nonneg (mul_nonneg (sub_nonneg.mpr hab) hN.le) (sub_nonneg.mpr hd.le))
      (mul_pos (mul_pos (sub_pos.mpr he) hN) hE)

theorem lastCharge (p q v m s J : ℤ) (hq : 2 ≤ q) (hv : 1 ≤ v) (hm : 1 ≤ m)
    (hs : 1 ≤ s) (hsp : s ≤ p) (h : s*J=((p+q)*m-1)*v) :
    m < J := by
  have e : s*m < (p+q)*m-1 := by
    nlinarith [mul_le_mul_of_nonneg_right hsp (show 0 ≤ m by omega)]
  have e' : 0 ≤ (p+q)*m-1 := by
    have z : 0 ≤ s*m := mul_nonneg (by omega) (by omega)
    omega
  by_contra! le
  nlinarith only [e, h, mul_le_mul_of_nonneg_left hv e',
    mul_le_mul_of_nonneg_left le (show 0 ≤ s by omega)]

theorem firstCharge (μ m J j : ℤ) (hμ : 2 ≤ μ) (hm : 1 ≤ m)
    (hlast : m < j) (h : j ≤ J) (hd : m < μ → j < J) : 3 ≤ J := by omega

-- G256. An internal split forces a common factor.
theorem cannotSplit (m J l : ℕ) (hc : Nat.Coprime m J)
    (hd : m ∣ l*J) (hn : ¬ m ∣ l) : False :=
  hn (hc.dvd_of_dvd_mul_right hd)

theorem splitComparison (a b D T S : ℚ) (hab : b ≤ a) (ht : D ≤ S*T) :
    (b*D-T)*(S*a-1) ≤ (a*D-T)*(S*b-1) := by
  linarith only [mul_nonneg (sub_nonneg.mpr hab) (sub_nonneg.mpr ht)]

theorem splitLoss (m f D T : ℚ) (hD : 0 < D) (hT : 0 < T)
    (hm : 0 ≤ m) (hf : 1 ≤ f) (hs : 0 < m ∨ 1 < f) :
    0 < m*D+(f-1)*T := by
  rcases hs with h | h
  · exact add_pos_of_pos_of_nonneg (mul_pos h hD) (mul_nonneg (sub_nonneg.mpr hf) hT.le)
  · exact add_pos_of_nonneg_of_pos (mul_nonneg hm hD.le) (mul_pos (sub_pos.mpr h) hT)

-- G257–258. A small divisor above the halfway point.
theorem divisorAboveHalf (a s : ℕ) (hd : s ∣ a) (ha : 0 < a) (hs : a < 2*s) : a=s := by
  rcases hd with ⟨k,h⟩
  rcases k with _ | _ | k
  · simp_all
  · simpa using h
  · nlinarith

theorem shortFour (p q s v : ℤ) (hp : q < p) (hq : 2 ≤ q) (hv : 1 ≤ v)
    (ht : s ≤ p) (eq : 5*s=(3*(p+q)-1)*v) :
    v=1 ∧ p < 2*s := by
  have h : v=1 := by
    by_contra! h
    have h' : 2 ≤ v := by omega
    nlinarith
  subst v
  omega

-- G259. Projection of an off-diagonal term and the double-cover count.
theorem discardedTerm (m k d e : ℚ) (hm : 0 < m) (hk : m+1 ≤ k)
    (he : (m+1)*e < 5) (hd : m*(1+d) = 5-e) :
    5-k*(1+d) < 0 := by
  have h : 0 < 1+d := by
    by_contra! hn
    have hm' := mul_nonpos_of_nonneg_of_nonpos hm.le hn
    have h' : 0 ≤ e := by linarith
    nlinarith [mul_nonneg hm.le h']
  have he' : e < 1+d := by
    by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_left hn hm.le]
  linarith [mul_le_mul_of_nonneg_right hk h.le]

theorem boundedCluster (m k d L : ℚ)
    (h : 0 ≤ L) (hd : 0 ≤ 1+d) :
    -(k*d) - (m-k)*d + (5-m) - L*(1+d) ≤ 5-m*(1+d) := by
  linarith only [mul_nonneg h hd]

theorem fixedPointCount (q p b a : ℤ) (hq : 2 ≤ q) (h : p=2*q-1)
    (hz : 6*q-b ≤ a) (hp : a ≤ 2*p+4-b) : False := by omega

-- G260. Even a term with weight exactly equal to p must be checked.
theorem quadraticWeight (s r i k : ℤ) (hs : 2 ≤ s) (hr : 3*r=2*s-1)
    (hi : 0 ≤ i) (ht : i+k ≤ 5) (h : s*k-r*i ≤ 1) (hk : 2 ≤ k) :
    i=3 ∧ k=2 := by
  have h₀ : 0 < r := by omega
  have h₁ : s*2 ≤ s*k := mul_le_mul_of_nonneg_left hk (by omega)
  have h₂ : 3 ≤ i := by
    by_contra! h₂
    nlinarith [mul_le_mul_of_nonneg_left h₂.le h₀.le]
  omega

theorem oddObstruction {K : Type*} [Field K] [CharZero K] (e : K)
    (h : ∀ x : K, (e+x)^2 = -x^2) : False := by
  have he : e=0 := by
    have h₀ := h 0
    simp only [add_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, neg_zero] at h₀
    exact sq_eq_zero_iff.mp h₀
  have h₁ := h 1
  rw [he] at h₁
  norm_num at h₁

-- G261. The condition involving eta is precisely the third inverse coefficient.
theorem inverseThird (a b c d e : ℚ) :
    c*a*(b^2+a*c)+d*a^2*(2*b)+e*a^3 = a*(c*(b^2+a*c)+2*a*b*d+a^2*e) := by ring

#print axioms orderProd
#print axioms orderRatio
#print axioms leadingBound
#print axioms valueBound
#print axioms groupBound
#print axioms balanceTwo
#print axioms reducedRatio
#print axioms twoPoles
#print axioms zeroAndPole
#print axioms strictDegree
#print axioms conjugateOrder
#print axioms conjugateSupport
#print axioms convexChain
#print axioms uniqueMinimum
#print axioms leaf
#print axioms oneException
#print axioms minimalDegree
#print axioms atDegenerateEnd
#print axioms drift
#print axioms uniqueness
#print axioms noPole
#print axioms forcedRoot
#print axioms axisCost
#print axioms allConjugates
#print axioms excess
#print axioms indexAtInfinity
#print axioms endInequalities
#print axioms endEliminate
#print axioms sumEliminate
#print axioms monotoneCost
#print axioms inverseVertex
#print axioms dropFormula
#print axioms chargeStrict
#print axioms lastCharge
#print axioms firstCharge
#print axioms cannotSplit
#print axioms splitComparison
#print axioms splitLoss
#print axioms divisorAboveHalf
#print axioms shortFour
#print axioms discardedTerm
#print axioms boundedCluster
#print axioms fixedPointCount
#print axioms quadraticWeight
#print axioms oddObstruction
#print axioms inverseThird

end Rulings
