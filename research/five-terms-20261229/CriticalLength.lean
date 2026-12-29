import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.RingTheory.Adjoin.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Data.Nat.Prime.Basic

namespace CriticalLength

variable {K A ι : Type*} [Field K] [CommRing A] [Algebra K A] [Fintype ι]

theorem omit_one (z : ι → A) (k : ι → K) (i : ι) (hk : k i ≠ 0)
    (rel : ∑ j, k j • z j = 0) (hs : Submodule.span K (Set.range z) = ⊤) :
    Module.Finite K A ∧ Module.finrank K A ≤ Fintype.card ι - 1 := by
  classical
  let s := Finset.univ.erase i
  let U := Submodule.span K (↑(s.image z) : Set A)
  have hmem (j : ι) (hj : j ∈ s) : z j ∈ U :=
    Submodule.subset_span (Finset.mem_image_of_mem z hj)
  have hsum : ∑ j ∈ s, k j • z j ∈ U :=
    U.sum_mem fun j hj => U.smul_mem _ (hmem j hj)
  have he : k i • z i + ∑ j ∈ s, k j • z j = 0 :=
    (Finset.add_sum_erase _ _ (Finset.mem_univ i)).trans rel
  have hi : z i ∈ U := by
    apply (U.smul_mem_iff hk).mp
    rw [eq_neg_of_add_eq_zero_left he]
    exact U.neg_mem hsum
  have hu : U = ⊤ := by
    apply top_unique
    rw [← hs]
    apply Submodule.span_le.mpr
    rintro _ ⟨j,rfl⟩
    by_cases h : j = i
    · subst j
      exact hi
    · exact hmem j (Finset.mem_erase.mpr ⟨h,Finset.mem_univ _⟩)
  constructor
  · apply Module.Finite.of_fg_top
    rw [← hu]
    exact Submodule.fg_span (Finset.finite_toSet _)
  · have hb : Module.finrank K U ≤ (s.image z).card :=
      finrank_span_finset_le_card _
    rw [hu,finrank_top] at hb
    have he' : s.card = Fintype.card ι - 1 := by
      dsimp [s]
      rw [Finset.card_erase_of_mem (Finset.mem_univ i),Finset.card_univ]
    exact (hb.trans Finset.card_image_le).trans he'.le

omit [Fintype ι] in
theorem span_stable (z : ι → A) (x : A)
    (h : ∀ i, x * z i ∈ Submodule.span K (Set.range z)) :
    ∀ y ∈ Submodule.span K (Set.range z), x * y ∈ Submodule.span K (Set.range z) := by
  let U := Submodule.span K (Set.range z)
  intro y hy
  refine Submodule.span_induction (p := fun y _ => x * y ∈ U) ?_ ?_ ?_ ?_ hy
  · rintro _ ⟨j,rfl⟩
    exact h j
  · rw [mul_zero]
    exact U.zero_mem
  · intro a b _ _ ha hb
    rw [mul_add]
    exact U.add_mem ha hb
  · intro r a _ ha
    rw [mul_smul_comm]
    exact U.smul_mem _ ha

omit [Fintype ι] in
theorem mixed (z : ι → A) (r d : ι → K) (b : A)
    (hr : Function.Injective r)
    (hb : ∀ i, b*z i=r i • z i + d i • (1:A))
    (i j : ι) (hne : i ≠ j) :
    z i * z j ∈ Submodule.span K (Set.range z) := by
  let U := Submodule.span K (Set.range z)
  have hz (l : ι) : z l ∈ U := Submodule.subset_span (Set.mem_range_self l)
  have e : (r i-r j) • (z i * z j) = d j • z i - d i • z j := by
    simp only [Algebra.smul_def,map_sub,mul_one] at hb ⊢
    linear_combination z i * hb j - z j * hb i
  apply (U.smul_mem_iff (sub_ne_zero.mpr (hr.ne hne))).mp
  rw [e]
  exact U.sub_mem (U.smul_mem _ (hz i)) (U.smul_mem _ (hz j))

theorem products (z : ι → A) (k : ι → K) (hk : ∀ i, k i ≠ 0)
    (rel : ∑ j, k j • z j = 0)
    (hm : ∀ i j, i ≠ j → z i * z j ∈ Submodule.span K (Set.range z)) (i j : ι) :
    z i * z j ∈ Submodule.span K (Set.range z) := by
  classical
  by_cases hij : i = j
  · subst j
    let U := Submodule.span K (Set.range z)
    have e : ∑ j, k j • (z i * z j) = 0 := by
      simp only [← mul_smul_comm,← Finset.mul_sum,rel,mul_zero]
    have h := (Finset.add_sum_erase Finset.univ
      (fun j => k j • (z i * z j)) (Finset.mem_univ i)).trans e
    apply (U.smul_mem_iff (hk i)).mp
    rw [eq_neg_of_add_eq_zero_left h]
    apply U.neg_mem
    apply U.sum_mem
    intro j hj
    exact U.smul_mem _ (hm i j (Finset.mem_erase.mp hj).1.symm)
  · exact hm i j hij

theorem intersection_bound (z w : ι → A) (k r d : ι → K) (b : A)
    (i₀ : ι) (hk : ∀ i, k i ≠ 0) (hd : ∀ i, d i ≠ 0)
    (hr : Function.Injective r)
    (unit : ∀ i, z i * w i = 1)
    (rel : ∑ i, k i • z i = 0)
    (plane : ∑ i, z i = -1)
    (hb : ∀ i, b*z i=r i • z i + d i • (1:A))
    (gen : Algebra.adjoin K (Set.range z ∪ Set.range w) = ⊤) :
    Module.Finite K A ∧ Module.finrank K A ≤ Fintype.card ι - 1 := by
  let U := Submodule.span K (Set.range z)
  have hz (j : ι) : z j ∈ U := Submodule.subset_span (Set.mem_range_self j)
  have h1 : (1:A) ∈ U := by
    have h : ∑ i, z i ∈ U := U.sum_mem fun j _ => hz j
    rw [plane] at h
    simpa only [neg_neg] using U.neg_mem h
  have stable (x : A) (hx : x ∈ Algebra.adjoin K (Set.range z ∪ Set.range w)) :
      ∀ y ∈ U, x * y ∈ U := by
    refine Algebra.adjoin_induction (p := fun x _ => ∀ y ∈ U, x * y ∈ U)
      ?_ ?_ ?_ ?_ hx
    · intro a ha
      apply span_stable z
      rcases ha with ⟨i,rfl⟩|⟨i,rfl⟩
      · exact products z k hk rel (mixed z r d b hr hb) i
      · intro j
        have hwi : d i • w i = b - r i • (1:A) := by
          have h := congrArg (fun t => t*w i) (hb i)
          rw [mul_assoc,unit,mul_one,add_mul,smul_mul_assoc,
              smul_mul_assoc,unit,one_mul] at h
          exact eq_sub_of_add_eq' h.symm
        apply (U.smul_mem_iff (hd i)).mp
        rw [← smul_mul_assoc,hwi,sub_mul,smul_mul_assoc,one_mul,hb]
        exact U.sub_mem (U.add_mem (U.smul_mem _ (hz j)) (U.smul_mem _ h1))
          (U.smul_mem _ (hz j))
    · intro t y hy
      rw [← Algebra.smul_def]
      exact U.smul_mem _ hy
    · intro a c _ _ ha hc y hy
      rw [add_mul]
      exact U.add_mem (ha y hy) (hc y hy)
    · intro a c _ _ ha hc y hy
      rw [mul_assoc]
      exact ha _ (hc y hy)
  apply omit_one z k i₀ (hk i₀) rel
  apply top_unique
  intro x _
  have hx : x ∈ Algebra.adjoin K (Set.range z ∪ Set.range w) := by
    rw [gen]
    exact Algebra.mem_top
  simpa only [mul_one] using stable x hx 1 h1

theorem gradient_bound (z w : ι → A) (k m : ι → K) (b : A) (M : K)
    (i₀ : ι) (hk : ∀ i, k i ≠ 0) (hm : ∀ i, m i ≠ 0)
    (hM : M ≠ 0) (diff : Function.Injective k)
    (unit : ∀ i, z i * w i = 1)
    (rel : ∑ i, k i • z i = 0)
    (plane : ∑ i, z i = -1)
    (grad : ∀ i, M • z i + k i • (b*z i) = m i • (1:A))
    (gen : Algebra.adjoin K (Set.range z ∪ Set.range w) = ⊤) :
    Module.Finite K A ∧ Module.finrank K A ≤ Fintype.card ι - 1 := by
  let r := fun i => (k i)⁻¹ * (-M)
  let d := fun i => (k i)⁻¹ * m i
  have hr : Function.Injective r := by
    intro i j he
    exact diff (inv_injective (mul_right_cancel₀ (neg_ne_zero.mpr hM) he))
  have hd (i : ι) : d i ≠ 0 := mul_ne_zero (inv_ne_zero (hk i)) (hm i)
  apply intersection_bound z w k r d b i₀ hk hd hr unit rel plane _ gen
  intro i
  have e : k i • (b*z i) = (-M) • z i + m i • (1:A) := by
    rw [neg_smul,← grad i,neg_add_cancel_left]
  have he := congrArg (fun t => (k i)⁻¹ • t) e
  rw [inv_smul_smul₀ (hk i),smul_add,smul_smul,smul_smul] at he
  exact he

theorem reduced_equality (U V T E : ℕ)
    (hu : V < U) (ht : E < T) (gu : U.Coprime V) (gt : T.Coprime E)
    (eq : (U-V)^2*T=(T-E)^2*U) :
    U=T ∧ U-V=T-E ∧ V=E := by
  have cu : U.Coprime ((U-V)^2) :=
    (((Nat.coprime_self_sub_right hu.le).mpr gu).symm.pow_left 2).symm
  have ct : T.Coprime ((T-E)^2) :=
    (((Nat.coprime_self_sub_right ht.le).mpr gt).symm.pow_left 2).symm
  have ut : U ∣ T := cu.dvd_of_dvd_mul_left (by rw [eq]; exact dvd_mul_left _ _)
  have tu : T ∣ U := ct.dvd_of_dvd_mul_left (by rw [← eq]; exact dvd_mul_left _ _)
  have same := Nat.dvd_antisymm ut tu
  subst T
  have sq := Nat.mul_right_cancel (show 0<U by omega) eq
  have e := (Nat.pow_left_inj (by decide : (2:ℕ)≠0)).mp sq
  exact ⟨rfl,e,by omega⟩

theorem degree_shortfall (U V T E : ℤ) (hu : V < U) (ht : E < T) :
    V+T+max (U-V-(T-E)) 0 < U+T := by omega

theorem cost_identity (U T B p q I : ℤ)
    (bezout : I+p+q=U*T)
    (left : (U+T-B)*p=(U-B)*T*U)
    (right : (U+T-B)*q=U*(T-B)*T) :
    (U+T-B)*(I-B^2) = B*(U-B)*(T-B) := by
  linear_combination (U+T-B)*bezout - left - right

theorem interior_lower (U T B p q I : ℤ)
    (hB : 2≤B) (hU : B≤U) (hT : B≤T)
    (bezout : I+p+q=U*T)
    (left : (U+T-B)*p=(U-B)*T*U)
    (right : (U+T-B)*q=U*(T-B)*T) : 4≤I := by
  have e := cost_identity U T B p q I bezout left right
  have h : 0 ≤ (U+T-B)*(I-B^2) := by
    rw [e]
    exact mul_nonneg (mul_nonneg (by omega) (by omega)) (by omega)
  have sq : 4 ≤ B^2 := by nlinarith
  by_contra bad
  exact (not_lt_of_ge h) (mul_neg_of_pos_of_neg (by omega) (by omega))

theorem split_impossible (z w : ι → A) (k m : ι → K) (b : A) (M : K)
    (i₀ : ι) (hk : ∀ i, k i ≠ 0) (hm : ∀ i, m i ≠ 0)
    (hM : M ≠ 0) (diff : Function.Injective k)
    (unit : ∀ i, z i * w i = 1)
    (rel : ∑ i, k i • z i = 0)
    (plane : ∑ i, z i = -1)
    (grad : ∀ i, M • z i + k i • (b*z i) = m i • (1:A))
    (gen : Algebra.adjoin K (Set.range z ∪ Set.range w) = ⊤)
    (size : Fintype.card ι = 4)
    (U T B p q : ℤ) (hB : 2≤B) (hU : B≤U) (hT : B≤T)
    (bezout : (Module.finrank K A:ℤ)+p+q=U*T)
    (left : (U+T-B)*p=(U-B)*T*U)
    (right : (U+T-B)*q=U*(T-B)*T) : False := by
  have ub := (gradient_bound z w k m b M i₀ hk hm hM diff unit rel plane grad gen).2
  have lb := interior_lower U T B p q _ hB hU hT bezout left right
  omega

#print axioms omit_one
#print axioms span_stable
#print axioms mixed
#print axioms products
#print axioms intersection_bound
#print axioms gradient_bound
#print axioms reduced_equality
#print axioms degree_shortfall
#print axioms cost_identity
#print axioms interior_lower
#print axioms split_impossible

end CriticalLength
