import Mathlib.RingTheory.PowerSeries.Order
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open PowerSeries
namespace TraceCompose

variable {K : Type*} [Field K] {m : ℕ}

def grid (m : ℕ) (f : K⟦X⟧) : Prop := ∀ i : ℕ, ¬ m ∣ i → coeff i f = 0

theorem gridAdd {f g : K⟦X⟧} (hf : grid m f) (hg : grid m g) :
    grid m (f+g) := by
  intro i hi
  rw [map_add,hf i hi,hg i hi,add_zero]

theorem gridMul {f g : K⟦X⟧} (hf : grid m f) (hg : grid m g) :
    grid m (f*g) := by
  intro i hi
  rw [coeff_mul]
  apply Finset.sum_eq_zero
  intro p hp
  have he := Finset.mem_antidiagonal.mp hp
  by_cases h : m ∣ p.1
  · have h' : ¬ m ∣ p.2 := fun d => hi (he ▸ dvd_add h d)
    rw [hg _ h',mul_zero]
  · rw [hf _ h,zero_mul]

noncomputable def step (a : ℕ → K) (m : ℕ) (u : K⟦X⟧) : ℕ → K⟦X⟧
  | 0 => C (a 0)
  | i+1 => step a m u i*u + C (a (i+1))*X^(m*(i+1))

theorem gridStep (a : ℕ → K) {u : K⟦X⟧} (hu : grid m u) (i : ℕ) :
    grid m (step a m u i) := by
  induction i with
  | zero =>
    intro k hk
    rw [step,coeff_C,ite_eq_right (show k ≠ 0 by rintro rfl; exact hk (dvd_zero m))]
  | succ i ih =>
    rw [step]
    apply gridAdd (gridMul ih hu)
    intro k hk
    have hn : k ≠ m*(i+1) := by rintro rfl; exact hk (dvd_mul_right m _)
    rw [coeff_C_mul,coeff_X_pow,ite_eq_right hn,mul_zero]

theorem stepHead (a : ℕ → K) (hm : 0<m) (u : K⟦X⟧) (i : ℕ) :
    constantCoeff (step a m u i) = a 0*(constantCoeff u)^i := by
  induction i with
  | zero => simp [step]
  | succ i ih =>
    have h := Nat.mul_pos hm (Nat.succ_pos i)
    rw [step,map_add,map_mul,ih,map_mul,map_pow,constantCoeff_X,zero_pow h.ne',
      mul_zero,add_zero,pow_succ,mul_assoc]

theorem stepDiff (a : ℕ → K) (hm : 0<m) (u v : K⟦X⟧)
    (hc : constantCoeff u=constantCoeff v) (i : ℕ) :
    ∃ d : K⟦X⟧, step a m u (i+1)-step a m v (i+1)=(u-v)*d ∧
       constantCoeff d=(i+1 : ℕ)*a 0*(constantCoeff v)^i := by
  induction i with
  | zero => exact ⟨C (a 0),by simp [step]; ring,by simp⟩
  | succ i ih =>
    obtain ⟨d,hd,hd0⟩ := ih
    refine ⟨d*u+step a m v (i+1),?_,?_⟩
    · conv => lhs; lhs; rw [step]
      conv => lhs; rhs; rw [step]
      rw [add_sub_add_right_eq_sub]
      rw [show step a m u (i+1)=(u-v)*d+step a m v (i+1) by exact sub_eq_iff_eq_add.mp hd]
      ring
    · rw [map_add,map_mul,hd0,hc,stepHead a hm]
      push_cast
      ring

theorem preserve [CharZero K] (a : ℕ → K) (ha : a 0≠0) (hm : 0<m) (u v : K⟦X⟧)
    (hv : constantCoeff v≠0) (hc : constantCoeff u=constantCoeff v) (i : ℕ) :
    (step a m u (i+1)-step a m v (i+1)).order=(u-v).order := by
  obtain ⟨d,hd,h0⟩ := stepDiff a hm u v hc i
  have hu : d.order = ↑(0:ℕ) := by
    apply order_eq_nat.mpr
    refine ⟨?_,fun j hj => False.elim (Nat.not_lt_zero _ hj)⟩
    rw [coeff_zero_eq_constantCoeff,h0]
    exact mul_ne_zero (mul_ne_zero (Nat.cast_ne_zero.mpr (Nat.succ_ne_zero i)) ha) (pow_ne_zero i hv)
  rw [hd,order_mul,hu,Nat.cast_zero,add_zero]

theorem obstruction [CharZero K] (a : ℕ → K) (ha : a 0≠0) (hm : 0<m) (u v : K⟦X⟧)
    (hv : constantCoeff v≠0) (gv : grid m v) (i k : ℕ) (hk : ¬ m ∣ k)
    (ho : (u-v).order=↑k) (hu : step a m u (i+1)=1) : False := by
  have hn : k≠0 := by rintro rfl; exact hk (dvd_zero m)
  have hc : constantCoeff u=constantCoeff v := by
    have q := (order_eq_nat.mp ho).2 0 (Nat.pos_of_ne_zero hn)
    rw [coeff_zero_eq_constantCoeff,map_sub] at q
    exact sub_eq_zero.mp q
  have e := (preserve a ha hm u v hv hc i).trans ho
  have h := (order_eq_nat.mp e).1
  rw [hu,map_sub,coeff_one,ite_eq_right hn,gridStep a gv _ k hk,sub_zero] at h
  exact h rfl

theorem firstDiff (k : ℕ) (u v d : K⟦X⟧) (h : u-v=X^k*d) (hd : constantCoeff d≠0) :
    (u-v).order=↑k := by
  have e : d.order = ↑(0:ℕ) := order_eq_nat.mpr
    ⟨by rw [coeff_zero_eq_constantCoeff]; exact hd,fun j hj => False.elim (Nat.not_lt_zero _ hj)⟩
  rw [h,order_mul,order_X_pow,e,Nat.cast_zero,add_zero]

theorem samePrefix (a b : ℕ → K) (u : K⟦X⟧) (m h : ℕ)
    (he : ∀ i ≤ h, a i=b i) : step a m u h=step b m u h := by
  induction h with
  | zero => simp [step,he 0 le_rfl]
  | succ h ih =>
    have e := ih (fun i hi => he i (by omega))
    conv => lhs; rw [step]
    conv => rhs; rw [step]
    rw [he (h+1) le_rfl,e]

def change (a : ℕ → K) (j : ℕ) (d : K) (i : ℕ) : K :=
  a i + if i=j then d else 0

theorem changed (a : ℕ → K) (u : K⟦X⟧) (m j h : ℕ) (hj : j≤h) (d : K) :
    step (change a j d) m u h = step a m u h + C d*X^(m*j)*u^(h-j) := by
  induction h with
  | zero =>
    have e : j=0 := by omega
    subst j
    simp [step,change]
  | succ h ih =>
    conv => lhs; rw [step]
    conv => rhs; lhs; rw [step]
    by_cases e : h+1=j
    · subst j
      rw [samePrefix (change a (h+1) d) a u m h (by
        intro i hi
        simp [change,show i≠h+1 by omega])]
      simp [change]
      ring
    · rw [ih (by omega),show h+1-j=h-j+1 by omega,pow_succ]
      simp only [change,ite_eq_right e,add_zero]
      ring

theorem fit (hm : 0<m) (u : K⟦X⟧) (hu : constantCoeff u≠0) (h j : ℕ) (hj : j ≤ h) :
    ∃ a : ℕ → K, ∀ i ≤ j, coeff (m*i) (step a m u h)=coeff (m*i) 1 := by
  induction j with
  | zero =>
    refine ⟨fun _ => ((constantCoeff u)^h)⁻¹,?_⟩
    intro i hi
    have e : i=0 := by omega
    subst i
    rw [mul_zero,coeff_zero_eq_constantCoeff,stepHead _ hm,map_one,inv_mul_cancel₀ (pow_ne_zero _ hu)]
  | succ j ih =>
    obtain ⟨a,ha⟩ := ih (by omega)
    let z := coeff (m*(j+1)) (1:K⟦X⟧) - coeff (m*(j+1)) (step a m u h)
    let d := z/(constantCoeff u)^(h-(j+1))
    refine ⟨change a (j+1) d,?_⟩
    intro i hi
    rw [changed a u m (j+1) h hj d,map_add,mul_assoc,coeff_C_mul]
    by_cases e : i=j+1
    · subst i
      have h0 := coeff_X_pow_mul (u^(h-(j+1))) (m*(j+1)) 0
      rw [zero_add,coeff_zero_eq_constantCoeff,map_pow] at h0
      rw [h0,show d*(constantCoeff u)^(h-(j+1))=z from div_mul_cancel₀ _ (pow_ne_zero _ hu)]
      unfold z
      ring
    · have hl := Nat.mul_lt_mul_of_pos_left (show i < j+1 by omega) hm
      have hc : coeff (m*i) (X^(m*(j+1))*u^(h-(j+1))) = 0 := by
        apply coeff_of_lt_order
        rw [order_mul,order_X_pow]
        exact lt_of_lt_of_le (ENat.natCast_lt_natCast.mpr hl) le_self_add
      rw [hc,mul_zero,add_zero,ha i (by omega)]

theorem approximation (hm : 0<m) (v : K⟦X⟧) (hv : constantCoeff v≠0) (gv : grid m v) (h : ℕ) :
    ∃ a : ℕ → K, a 0≠0 ∧ ∀ i ≤ m*h, coeff i (step a m v h) = coeff i 1 := by
  obtain ⟨a,ha⟩ := fit hm v hv h h le_rfl
  have hh := ha 0 (Nat.zero_le h)
  rw [mul_zero,coeff_zero_eq_constantCoeff,stepHead _ hm,map_one] at hh
  have ha0 : a 0 ≠ 0 := by
    intro e
    rw [e,zero_mul] at hh
    exact zero_ne_one hh
  refine ⟨a,ha0,?_⟩
  intro i hi
  by_cases he : m ∣ i
  · obtain ⟨j,rfl⟩ := he
    exact ha j (Nat.le_of_mul_le_mul_left hi hm)
  · have hn : i≠0 := by rintro rfl; exact he (dvd_zero m)
    rw [gridStep a gv _ i he,coeff_one,ite_eq_right hn]

theorem impossible [CharZero K] (hm : 0<m) (u v : K⟦X⟧)
    (hv : constantCoeff v≠0) (gv : grid m v) (i k : ℕ) (hk : ¬ m ∣ k)
    (hbig : m*(i+1)<k) (ho : (u-v).order=↑k)
    (hp : ∀ a : ℕ → K, (∀ j ≤ m*(i+1), coeff j (step a m u (i+1))=coeff j 1) →
      step a m u (i+1)=1) : False := by
  obtain ⟨a,ha,happ⟩ := approximation hm v hv gv (i+1)
  apply obstruction a ha hm u v hv gv i k hk ho
  apply hp
  have hc : constantCoeff u=constantCoeff v := by
    have q := (order_eq_nat.mp ho).2 0 (by omega)
    rw [coeff_zero_eq_constantCoeff,map_sub] at q
    exact sub_eq_zero.mp q
  intro j hj
  have h := (order_eq_nat.mp ((preserve a ha hm u v hv hc i).trans ho)).2 j (by omega)
  rw [map_sub] at h
  exact (sub_eq_zero.mp h).trans (happ j hj)

theorem noDivide (s y m k : ℕ) (hs : 1<s) (hc : Nat.Coprime s y)
    (hs2 : Nat.Coprime s 2) (hm : s ∣ m) (hk : k=4*y) : ¬ m ∣ k := by
  intro hd
  have he : Nat.Coprime s k := by
    rw [hk,show 4=2*2 by rfl]
    exact (hs2.mul_right hs2).mul_right hc
  have e := he.gcd_eq_one
  rw [Nat.gcd_eq_left (dvd_trans hm hd)] at e
  omega

#print axioms gridAdd
#print axioms gridMul
#print axioms gridStep
#print axioms stepHead
#print axioms stepDiff
#print axioms preserve
#print axioms obstruction
#print axioms firstDiff
#print axioms samePrefix
#print axioms changed
#print axioms fit
#print axioms approximation
#print axioms impossible
#print axioms noDivide

end TraceCompose
