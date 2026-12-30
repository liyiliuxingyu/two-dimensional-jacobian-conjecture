import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Polynomial

namespace NegativeAxis



def negativeRoots (p : ℂ[X]) : Prop := ∀ z : ℂ, p.eval z=0 → z.im=0 ∧ z.re<0

def slope (z w : ℂ) : Prop := w.im*z.im ≤ 0 ∧ (0≤z.re → 0≤w.re)

theorem addSlope (z w u : ℂ) (hw : slope z w) (hu : slope z u) :
    slope z (w+u) := by
  constructor
  · rw [Complex.add_im,add_mul]
    exact add_nonpos hw.1 hu.1
  · intro h
    rw [Complex.add_re]
    exact add_nonneg (hw.2 h) (hu.2 h)

theorem poleSlope (z w : ℂ) (hi : w.im=0) (hr : w.re<0) :
    slope z (z-w)⁻¹ := by
  constructor
  · rw [Complex.inv_im,Complex.sub_im,hi,sub_zero,div_mul_eq_mul_div,neg_mul]
    exact div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (mul_self_nonneg _))
      (Complex.normSq_nonneg _)
  · intro h
    rw [Complex.inv_re,Complex.sub_re]
    exact div_nonneg (by linarith) (Complex.normSq_nonneg _)

theorem logFactor (p : ℂ[X]) (w z : ℂ) (h : ((X-C w)*p).eval z≠0) :
    (derivative ((X-C w)*p)).eval z / ((X-C w)*p).eval z =
        (z-w)⁻¹ + (derivative p).eval z / p.eval z := by
  rw [eval_mul,eval_sub,eval_X,eval_C] at h
  obtain ⟨h1,h2⟩ := mul_ne_zero_iff.mp h
  rw [derivative_mul,derivative_X_sub_C,one_mul,eval_add,eval_mul,eval_mul,
      eval_sub,eval_X,eval_C]
  field_simp

theorem logSlope (p : ℂ[X]) (h : negativeRoots p) (z : ℂ) (hz : p.eval z ≠ 0) :
    slope z ((derivative p).eval z / p.eval z) := by
  suffices ∀ n : ℕ, ∀ f : ℂ[X], f.natDegree ≤ n → negativeRoots f → f.eval z ≠ 0 →
        slope z ((derivative f).eval z / f.eval z) from this _ p le_rfl h hz
  intro n
  induction n with
  | zero =>
    intro f hn _ _
    rw [derivative_of_natDegree_zero (Nat.eq_zero_of_le_zero hn)]
    simp [slope]
  | succ n ih =>
    intro f hn hf hne
    by_cases hd : f.natDegree=0
    · rw [derivative_of_natDegree_zero hd]
      simp [slope]
    have h0 : f≠0 := by rintro rfl; simp at hne
    have hD : f.degree≠0 := by
      rw [degree_eq_natDegree h0]
      exact_mod_cast hd
    obtain ⟨w,hw⟩ := IsAlgClosed.exists_root f hD
    obtain ⟨g,hg⟩ := dvd_iff_isRoot.mpr hw
    obtain ⟨hwi,hwr⟩ := hf w hw
    have hg0 : g≠0 := by
      intro hg0
      rw [hg,hg0,mul_zero] at h0
      contradiction
    have hgn : g.natDegree ≤ n := by
      rw [hg,natDegree_mul (X_sub_C_ne_zero w) hg0,natDegree_X_sub_C] at hn
      omega
    have hgneg : negativeRoots g := by
      intro t ht
      apply hf
      rw [hg,eval_mul,ht,mul_zero]
    have hgz : g.eval z ≠ 0 := by
      intro he
      apply hne
      rw [hg,eval_mul,he,mul_zero]
    rw [hg] at hne ⊢
    rw [logFactor _ _ _ hne]
    exact addSlope z _ _ (poleSlope z w hwi hwr) (ih g hgn hgneg hgz)

theorem forbidden (b : ℝ) (hb : 0<b) (z : ℂ) (hz : z ≠ 0)
    (h : slope z (- (b:ℂ) / z)) : z.im=0 ∧ z.re <0 := by
  have hp := Complex.normSq_pos.mpr hz
  obtain ⟨h1,h2⟩ := h
  rw [Complex.div_im,Complex.neg_im,Complex.ofReal_im,neg_zero,zero_mul,
      zero_div,Complex.neg_re,Complex.ofReal_re,neg_mul,neg_div,sub_neg_eq_add,
      zero_add,div_mul_eq_mul_div,mul_assoc] at h1
  have hi : z.im=0 := by
    by_contra hn
    exact (not_le_of_gt (div_pos (mul_pos hb (mul_self_pos.mpr hn)) hp)) h1
  refine ⟨hi,?_⟩
  by_contra! hn
  have hr : 0<z.re := lt_of_le_of_ne hn (fun he => hz (Complex.ext he.symm hi))
  have ht := h2 hn
  rw [Complex.div_re,Complex.neg_re,Complex.ofReal_re,hi,mul_zero,zero_div,
      add_zero] at ht
  exact (not_le_of_gt (div_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (by linarith) hr) hp)) ht

theorem linearMultiplier (b : ℝ) (hb : 0<b) (p : ℂ[X]) (h : negativeRoots p) :
    negativeRoots (C (b:ℂ)*p+X*derivative p) := by
  intro z hz
  rw [eval_add,eval_mul,eval_mul,eval_C,eval_X] at hz
  by_cases he : p.eval z=0
  · exact h z he
  have hn : z≠0 := by
    rintro rfl
    rw [zero_mul,add_zero] at hz
    exact mul_ne_zero (Complex.ofReal_ne_zero.mpr hb.ne') he hz
  apply forbidden b hb z hn
  have hw : (derivative p).eval z / p.eval z = -(b:ℂ)/z := by
    rw [div_eq_div_iff he hn]
    linear_combination hz
  rw [← hw]
  exact logSlope p h z he

theorem linearCoeff (b : ℝ) (p : ℂ[X]) (n : ℕ) :
    (C (b:ℂ)*p+X*derivative p).coeff n = ((b:ℂ)+n)*p.coeff n := by
  cases n with
  | zero => simp
  | succ n =>
    rw [coeff_add,coeff_C_mul,coeff_X_mul,coeff_derivative,Nat.cast_succ]
    ring

open Complex
open Filter Topology

theorem separated (z : ℂ) (hz : ¬(z.im=0 ∧ z.re<0)) :
    ∃ a : ℝ, 0<a ∧ a≤1 ∧
      ∀ w : ℂ, w.im=0 → w.re<0 → a*normSq w ≤ normSq (z-w) := by
  by_cases hr : 0≤z.re
  · refine ⟨1,by norm_num,le_rfl,?_⟩
    intro w hi hw
    simp only [normSq_apply,sub_re,sub_im,hi]
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hr hw.le,sq_nonneg z.im,sq_nonneg z.re]
  have hne : z.im≠0 := fun h => hz ⟨h,lt_of_not_ge hr⟩
  have hp : 0<normSq z := normSq_pos.mpr (fun he => hne (by rw [he,zero_im]))
  refine ⟨z.im^2/normSq z, div_pos (sq_pos_of_ne_zero hne) hp,?_,?_⟩
  · rw [div_le_iff₀ hp,normSq_apply]
    nlinarith [sq_nonneg z.re]
  intro w hi _
  rw [div_mul_eq_mul_div,div_le_iff₀ hp]
  simp only [normSq_apply,sub_re,sub_im,hi]
  nlinarith [sq_nonneg (z.re^2+z.im^2-z.re*w.re)]

theorem evalBound (z : ℂ) (a : ℝ) (ha : 0<a) (ha1 : a≤1)
    (hh : ∀ w : ℂ, w.im=0 → w.re<0 → a*normSq w ≤ normSq (z-w))
    (N : ℕ) (p : ℂ[X]) (hp : negativeRoots p) (hd : p.natDegree≤N) :
    a^N * normSq (p.eval 0) ≤ normSq (p.eval z) := by
  induction N generalizing p with
  | zero =>
    have he := eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_le_zero hd)
    rw [he,eval_C,eval_C,pow_zero,one_mul]
  | succ N ih =>
    by_cases hn : p.natDegree=0
    · rw [eq_C_of_natDegree_eq_zero hn,eval_C,eval_C]
      exact mul_le_of_le_one_left (normSq_nonneg _) (pow_le_one₀ ha.le ha1)
    have h0 : p≠0 := by rintro rfl; simp at hn
    have hD : p.degree≠0 := by
      rw [degree_eq_natDegree h0]
      exact_mod_cast hn
    obtain ⟨w,hw⟩ := IsAlgClosed.exists_root p hD
    obtain ⟨g,hg⟩ := dvd_iff_isRoot.mpr hw
    obtain ⟨hwi,hwr⟩ := hp w hw
    have hg0 : g≠0 := by
      intro h
      rw [hg,h,mul_zero] at h0
      contradiction
    have hgn : g.natDegree ≤ N := by
      rw [hg,natDegree_mul (X_sub_C_ne_zero w) hg0,natDegree_X_sub_C] at hd
      omega
    have hgp : negativeRoots g := by
      intro t ht
      apply hp
      rw [hg,eval_mul,ht,mul_zero]
    have h1 := hh w hwi hwr
    have h2 := ih g hgp hgn
    rw [hg,eval_mul,eval_mul,eval_sub,eval_sub,eval_X,eval_X,eval_C,eval_C,
      zero_sub,normSq_mul,normSq_neg,normSq_mul,pow_succ]
    calc
      _ = a*normSq w * (a^N*normSq (g.eval 0)) := by ring
      _ ≤ _ := mul_le_mul h1 h2 (mul_nonneg (pow_nonneg ha.le _) (normSq_nonneg _))
        (normSq_nonneg _)

theorem closedLimit (p : ℕ → ℂ[X]) (P : ℂ[X]) (N : ℕ)
    (hd : ∀ n, (p n).natDegree≤N) (hp : ∀ n, negativeRoots (p n))
    (h0 : P.eval 0≠0) (h : ∀ z : ℂ, Tendsto (fun n => (p n).eval z) atTop (𝓝 (P.eval z))) :
    negativeRoots P := by
  intro z he
  by_contra hz
  obtain ⟨a,ha,ha1,hh⟩ := separated z hz
  have hb := le_of_tendsto_of_tendsto
    (tendsto_const_nhds (x:=a^N) |>.mul ((continuous_normSq.tendsto _).comp (h 0)))
    ((continuous_normSq.tendsto _).comp (h z))
    (Eventually.of_forall fun n => evalBound z a ha ha1 hh N (p n) (hp n) (hd n))
  rw [he,map_zero] at hb
  exact (not_le_of_gt (mul_pos (pow_pos ha N) (normSq_pos.mpr h0))) hb

noncomputable def rising (b : ℂ) : ℕ → ℂ
  | 0 => 1
  | n+1 => (b+n)*rising b n

theorem risingNZ (b : ℝ) (hb : 0<b) (n : ℕ) : rising b n≠0 := by
  induction n with
  | zero => exact one_ne_zero
  | succ n ih =>
    rw [rising]
    have hn : 0<b+n := by positivity
    exact mul_ne_zero (by simpa using (ofReal_ne_zero.mpr hn.ne')) ih

theorem risingAdd (b : ℂ) (m n : ℕ) :
    rising (b+m) n * rising b m = rising b (m+n) := by
  induction n with
  | zero => simp [rising]
  | succ n ih =>
    rw [rising,mul_assoc,ih,Nat.add_succ,rising,Nat.cast_add,add_assoc]

theorem risingSwitch (b : ℂ) (m n : ℕ) :
    rising (b+n) m * rising b n = rising (b+m) n * rising b m := by
  rw [risingAdd,risingAdd,Nat.add_comm n m]

noncomputable def shifts (b : ℝ) (p : ℂ[X]) : ℕ → ℂ[X]
  | 0 => p
  | n+1 => C ((b+(n:ℝ) : ℝ) : ℂ)*shifts b p n + X * derivative (shifts b p n)

theorem shiftsRoots (b : ℝ) (hb : 0<b) (p : ℂ[X]) (hp : negativeRoots p) (n : ℕ) :
    negativeRoots (shifts b p n) := by
  induction n with
  | zero => exact hp
  | succ n ih =>
    rw [shifts]
    exact linearMultiplier _ (by positivity) _ ih

theorem shiftsCoeff (b : ℝ) (p : ℂ[X]) (m n : ℕ) :
    (shifts b p m).coeff n = rising ((b:ℂ)+n) m * p.coeff n := by
  induction m with
  | zero => simp [shifts,rising]
  | succ m ih =>
    rw [shifts,linearCoeff,ih,rising,ofReal_add,ofReal_natCast]
    ring

theorem shiftsDegree (b : ℝ) (p : ℂ[X]) (m : ℕ) :
    (shifts b p m).natDegree ≤ p.natDegree := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro n hn
  rw [shiftsCoeff,coeff_eq_zero_of_natDegree_lt hn,mul_zero]

theorem risingLimit (b : ℂ) (j : ℕ) :
    Tendsto (fun m : ℕ => rising (b+m) j / ((m:ℂ)+1)^j) atTop (𝓝 1) := by
  induction j with
  | zero => simp [rising]
  | succ j ih =>
    have hzero : Tendsto (fun m : ℕ => 1 / ((m:ℂ)+1)) atTop (𝓝 0) :=
      tendsto_one_div_add_atTop_nhds_zero_nat
    have hh := ((hzero.const_mul (b+j-1)).const_add 1).mul ih
    rw [mul_zero,add_zero,one_mul] at hh
    refine hh.congr' (Eventually.of_forall fun m => ?_)
    have hn : (m:ℂ)+1≠0 := by exact_mod_cast Nat.succ_ne_zero m
    dsimp
    rw [rising,pow_succ]
    field_simp
    ring

theorem scaleRoots (p : ℂ[X]) (hp : negativeRoots p) (a : ℝ) (ha : 0<a) :
    negativeRoots (p.comp (C (a:ℂ)*X)) := by
  intro z hz
  rw [eval_comp,eval_mul,eval_C,eval_X] at hz
  obtain ⟨hi,hr⟩ := hp _ hz
  simp only [mul_re,mul_im,ofReal_re,ofReal_im,zero_mul,sub_zero,add_zero] at hi hr
  exact ⟨(mul_eq_zero.mp hi).resolve_left ha.ne',neg_of_mul_neg_right hr ha.le⟩

noncomputable def approximant (b : ℝ) (p : ℂ[X]) (m : ℕ) : ℂ[X] :=
  C (rising (b:ℂ) m)⁻¹ *
    (shifts b p m).comp (C (((m:ℂ)+1)⁻¹)*X)

theorem approximateRoots (b : ℝ) (hb : 0<b) (p : ℂ[X]) (hp : negativeRoots p) (m : ℕ) :
    negativeRoots (approximant b p m) := by
  intro z hz
  rw [approximant,eval_mul,eval_C] at hz
  have h := (mul_eq_zero.mp hz).resolve_left (inv_ne_zero (risingNZ b hb m))
  have h1 := scaleRoots _ (shiftsRoots b hb p hp m)
    ((m:ℝ)+1)⁻¹ (by positivity)
  rw [ofReal_inv,ofReal_add,ofReal_natCast,ofReal_one] at h1
  exact h1 _ h

theorem approximateDegree (b : ℝ) (hb : 0<b) (p : ℂ[X]) (m : ℕ) :
    (approximant b p m).natDegree ≤ p.natDegree := by
  have hm : (m:ℂ)+1≠0 := by exact_mod_cast Nat.succ_ne_zero m
  rw [approximant,natDegree_C_mul (inv_ne_zero (risingNZ b hb m)),natDegree_comp,
      natDegree_C_mul (inv_ne_zero hm),natDegree_X,mul_one]
  exact shiftsDegree b p m

theorem approximateTerm (b : ℝ) (hb : 0<b) (p : ℂ[X]) (m j : ℕ) (z : ℂ) :
    (rising (b:ℂ) m)⁻¹ *
       ((shifts b p m).coeff j * (((m:ℂ)+1)⁻¹*z)^j) =
    (rising ((b:ℂ)+m) j / ((m:ℂ)+1)^j) * (p.coeff j / rising (b:ℂ) j * z^j) := by
  have hm : (m:ℂ)+1≠0 := by exact_mod_cast Nat.succ_ne_zero m
  have h1 := risingNZ b hb m
  have h2 := risingNZ b hb j
  rw [shiftsCoeff,mul_pow,inv_pow]
  field_simp
  linear_combination (p.coeff j*z^j)*risingSwitch (b:ℂ) m j

theorem approxEval (b : ℝ) (hb : 0<b) (p : ℂ[X]) (m : ℕ) (z : ℂ) :
    (approximant b p m).eval z = ∑ j ∈ Finset.range (p.natDegree+1),
    (rising ((b:ℂ)+m) j / ((m:ℂ)+1)^j) * (p.coeff j / rising (b:ℂ) j * z^j) := by
  have hh : (shifts b p m).natDegree < p.natDegree+1 :=
    Nat.lt_add_one_of_le (shiftsDegree b p m)
  rw [approximant,eval_mul,eval_C,eval_comp,eval_mul,eval_C,eval_X,
      eval_eq_sum_range' hh,Finset.mul_sum]
  exact Finset.sum_congr rfl (fun j _ => approximateTerm b hb p m j z)

theorem reciprocalRising (b : ℝ) (hb : 0<b) (p P : ℂ[X]) (hp : negativeRoots p)
    (hP : ∀ j, P.coeff j = p.coeff j / rising (b:ℂ) j) : negativeRoots P := by
  have hd : P.natDegree ≤ p.natDegree := by
    apply natDegree_le_iff_coeff_eq_zero.mpr
    intro j hj
    rw [hP,coeff_eq_zero_of_natDegree_lt hj,zero_div]
  have h0 : P.eval 0 ≠ 0 := by
    have hnon : p.eval 0 ≠ 0 := by
      intro he
      exact (lt_irrefl (0:ℝ)) (hp 0 he).2
    rw [← coeff_zero_eq_eval_zero,hP 0,rising,div_one,coeff_zero_eq_eval_zero]
    exact hnon
  refine closedLimit (approximant b p) P p.natDegree
      (approximateDegree b hb p) (approximateRoots b hb p hp) h0 ?_
  intro z
  rw [eval_eq_sum_range' (Nat.lt_add_one_of_le hd)]
  simp_rw [approxEval b hb,hP]
  apply tendsto_finsetSum
  intro j _
  simpa only [one_mul] using (risingLimit (b:ℂ) j).mul_const
    (p.coeff j / rising (b:ℂ) j * z^j)

#print axioms addSlope
#print axioms poleSlope
#print axioms logFactor
#print axioms logSlope
#print axioms forbidden
#print axioms linearMultiplier
#print axioms linearCoeff
#print axioms separated
#print axioms evalBound
#print axioms closedLimit
#print axioms risingNZ
#print axioms risingAdd
#print axioms risingSwitch
#print axioms shiftsRoots
#print axioms shiftsCoeff
#print axioms shiftsDegree
#print axioms risingLimit
#print axioms scaleRoots
#print axioms approximateRoots
#print axioms approximateDegree
#print axioms approximateTerm
#print axioms approxEval
#print axioms reciprocalRising

end NegativeAxis
