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
namespace Discriminant

section Lattice

theorem consecutive_plus (z : ℤ) : 0 ≤ z^2+z := by
  by_cases h : 0 ≤ z
  · nlinarith
  · have h₁ : z ≤ -1 := by omega
    nlinarith

theorem single_residue (z k : ℤ) (hk : 1 ≤ k) (t : ℤ) (ht : t=0 ∨ t=1) :
    0 ≤ (k*z+t)^2-(k*z+t) := by
  have hm : 0 ≤ k*z^2-z := by
    nlinarith [consecutive_plus (-z), mul_nonneg (sub_nonneg.mpr hk) (sq_nonneg z)]
  have hp : 0 ≤ k*z^2+z := by
    nlinarith [consecutive_plus z, mul_nonneg (sub_nonneg.mpr hk) (sq_nonneg z)]
  rcases ht with rfl|rfl
  · nlinarith [mul_nonneg (show 0 ≤ k by omega) hm]
  · nlinarith [mul_nonneg (show 0 ≤ k by omega) hp]

theorem finite_axis_sum {ι : Type*} (s : Finset ι) (n : ι → ℤ)
    (k m : ℤ) (h : m=k+2*(s.card : ℤ)) (hk : 1 ≤ k) :
    k * (∑ j ∈ s, n j) ≤ m*(∑ j ∈ s, (n j)^2)-2*(∑ j ∈ s, n j)^2 := by
  have ha : (∑ j ∈ s, n j) ≤ ∑ j ∈ s, (n j)^2 := by
    apply sum_le_sum
    intro j _
    nlinarith [consecutive_plus (-(n j))]
  have hb : 0 ≤ ∑ j ∈ s, ∑ l ∈ s, (n j - n l)^2 :=
    sum_nonneg (fun j _ => sum_nonneg (fun l _ => sq_nonneg _))
  simp only [sub_sq, sum_add_distrib, sum_sub_distrib, ← mul_sum, ← sum_mul,
      sum_const, nsmul_eq_mul] at hb
  rw [h]
  nlinarith [mul_le_mul_of_nonneg_left ha (show 0 ≤ k by omega)]

theorem finite_excluded (m A B s h q : ℚ) (hm : 0 < m)
    (hs : 0 < s) (hh : 0 < h) (hq : 0 < q)
    (hmin : m*A ≤ m*B) (he : A-B=(s/h)*q) : False := by
  have hpos : 0 < m*(A-B) := mul_pos hm (he.symm ▸ (mul_pos (div_pos hs hh) hq))
  linarith

theorem odd_nonneg (z k : ℤ) (hk : 3 ≤ k) : 0 ≤ k*z^2+3*z := by
  nlinarith [consecutive_plus z, mul_nonneg (sub_nonneg.mpr hk) (sq_nonneg z)]

theorem translated_energy (k l Z D : ℚ) (hk : 0 < k) :
    let m := k+2*l
    m*(D+2*Z/k+l/k^2)-2*(Z+l/k)^2+(Z+l/k)+m*(1-1/k)
    = m-1+k*D+3*Z+2*(l*D-Z^2) := by
  dsimp
  field_simp
  ring

theorem odd_spread (l k p β : ℚ) (hl : 2 ≤ l) (hk : 3 ≤ k)
    (hp : p ≤ 1/(k+1)) (hp₀ : 0 ≤ p)
    (hb : β ≤ l/k) (ht : 2*(l-1) < 1+(p+p^2)*β) : False := by
  have ha : 4*p ≤ 1 := by
    have ht₁ := (le_div_iff₀ (show 0 < k+1 by linarith)).mp hp
    nlinarith
  have ha₂ : p+p^2 ≤ 5/16 := by nlinarith
  have hb₂ : β ≤ l/3 := by
    apply le_trans hb
    rw [div_le_div_iff₀ (show 0 < k by linarith) (by norm_num : (0:ℚ)<3)]
    nlinarith
  have hle := mul_le_mul hb₂ ha₂ (by nlinarith) (show (0:ℚ) ≤ l/3 by linarith)
  nlinarith

theorem odd_weight (k n t : ℤ) (hk : 3 ≤ k) (hn : k+1 ≤ n)
    (ht : 0 < 1+k*t) (hw : n*(1+k*t)=1) : False := by
  have w : 1 ≤ 1+k*t := ht
  nlinarith

end Lattice

section Bounds

theorem node_plain (k j : ℚ) (hk : 0 < k) :
   -(k*j)/k+(j-1)-(k*j-1) = -(k*j) := by field_simp; ring

theorem node_special (ν l j : ℚ) (hl : 0 < l) (hv : 0 < ν) :
   -(ν*j)/(ν*l)+(j-1)/l-(ν*j-1) = -(ν*j)+1-1/l := by
  field_simp
  ring

theorem higher_plain (k j : ℚ) (hk : 0 < k) :
   k*j/2-k*j/(2*k)+(j-1)-(k*j-1) = -(k-1)/2*j := by
  field_simp
  ring

theorem higher_special (k : ℚ) (hk : 0 < k) :
   1/2-1/(2*k) = -(k-1)/(2*k)+(1-1/k) := by field_simp; ring

theorem rounding (l d q : ℚ) (hl : 0 < l) :
   (l-d)*q^2+d*(q+1)^2 - (l*q+d)^2/l = d*(l-d)/l := by
  field_simp
  ring

theorem equal_discriminant (μ a Z : ℚ) (ha : 0 < a) (hμ : 1 ≤ μ)
    (hb : μ ≤ a) (hi : μ*(1-μ/a) ≤ Z) (ho : 1 < μ → Z < 1-μ/a) :
    μ=1 := by
  by_contra h
  have hn : 0 ≤ 1-μ/a := by rw [sub_nonneg, div_le_iff₀ ha]; linarith
  have hh := ho (lt_of_le_of_ne hμ (Ne.symm h))
  nlinarith

theorem integer_gap (a k : ℤ) (hk : 1 ≤ k) (h : k ≤ a) :
    2*a ≤ 2*k*(a+1-k) := by nlinarith

theorem no_middle (a k : ℚ) (ha : 4 ≤ a) (h₁ : 2 ≤ k) (h₂ : k ≤ a-1)
    (hu : 2*k*(a+1-k) < 2*a+1+3*a/4) : False := by
  nlinarith

theorem small_middle (μ s : ℤ)
    (hμ : 1 ≤ μ) (hμ' : μ ≤ 3) (h : 2*μ ≤ s) (hs : s < 4*μ)
    (he : (2*s-3*μ)%7=0) : μ=3 ∧ s=8 := by
  have t : μ=1 ∨ μ=2 ∨ μ=3 := by omega
  rcases t with rfl|rfl|rfl <;> omega

theorem exceptional_middle (p : ℚ) (h : p=3/8)
    (he : 3*(2-3*p) < 1+3*p^2) : False := by rw [h] at he; norm_num at he

theorem dual_rank_one (k l a m : ℚ) (h : m=2*a+1) (ha : 0 ≤ a) :
    2*k*l-2*k*l/m-4*k*l*a/m=0 := by
  have hm : 0 < m := by linarith
  field_simp
  rw [h]
  ring

theorem distinct_poles (r s ρ d : ℚ) (hr : 2 ≤ r) (hs : r ≤ s)
    (hρ : 0 ≤ ρ) (hd : 0 ≤ d) (h₁ : ρ*r^2=r-2+d)
    (h₂ : 2+ρ*r*s=r) : d=0 ∧ (ρ=0 ∨ r=s) := by
  have h₃ : ρ*r*(s-r) = -d := by nlinarith
  have h₄ := mul_nonneg (mul_nonneg hρ (show 0 ≤ r by linarith)) (sub_nonneg.mpr hs)
  have hd₁ : d=0 := by linarith
  refine ⟨hd₁, ?_⟩
  have hr₁ : r ≠ 0 := by linarith
  have h₅ : ρ*r*(s-r) = 0 := by linarith
  rcases mul_eq_zero.mp h₅ with h₆|h₆
  · exact Or.inl ((mul_eq_zero.mp h₆).resolve_right hr₁)
  · right; linarith

end Bounds

section LastRows

theorem repeated_components (a R H q e d : ℚ)
    (hH : H=a-(a+1)/R) (hR : 2 ≤ R) (hr : R ≤ a+1)
    (he : 2 ≤ e) (hd : 1 ≤ d) (hq : a-1 ≤ q)
    (hi : (e-2)*d+e*q ≤ e*H) :
    e=2 ∧ H=a-1 ∧ R=a+1 ∧ q=a-1 := by
  have hp : 0 < R := by linarith
  have hu : 1 ≤ (a+1)/R := by rw [le_div_iff₀ hp]; linarith
  have hhe : H ≤ a-1 := by linarith
  have hn : 0 ≤ (e-2)*d := mul_nonneg (by linarith) (by linarith)
  have ht : q ≤ H := by nlinarith
  have eq : e=2 := by nlinarith
  have r : (a+1)/R=1 := by linarith
  rw [div_eq_iff (ne_of_gt hp)] at r
  exact ⟨eq,by linarith, by linarith, by linarith⟩

theorem pair_obstruction (a e H D : ℤ) (ha : 3 ≤ a)
    (he : e ≤ 3) (hH : H=a-1) (hd : a^2 ≤ D) (hu : D ≤ e*H) :
    False := by nlinarith

theorem simple_budget (a H e d s t : ℤ) (hh : H ≤ a-1) (he : 2 ≤ e)
    (hd : 1 ≤ d) (hs : 1 ≤ s) (ht : 0 ≤ t)
    (hi : e*H=e*(a-2)+s+(e-2)*d+t) :
    H=a-1 ∧ s ≤ 2 ∧ (e-2)*(d-1)+t=2-s := by
  have hm : 0 ≤ (e-2)*d := by nlinarith
  have hu : H=a-1 := by
    by_contra h
    have hf : H ≤ a-2 := by omega
    nlinarith
  refine ⟨hu, ?_, ?_⟩ <;> nlinarith

theorem row_two (a : ℤ) (ha : 2 ≤ a) (ht : a*(a+1)=2*a+4) :
    False := by
  by_cases h : a=2
  · subst a; norm_num at ht
  · have h₁ : 3 ≤ a := by omega
    nlinarith

theorem row_one (a : ℤ) (ha : 2 ≤ a)
    (ht : a*(a+1)=3*a+1 ∨ a*(a+1)=2*a+1 ∨
       (3 ≤ a ∧ a*(a+1)=2*a+2)) : False := by
  rcases ht with h|h|⟨h₁,h⟩
  · by_cases hf : a=2
    · subst a; norm_num at h
    · have h₁ : 3 ≤ a := by omega
      nlinarith
  · nlinarith
  · nlinarith

theorem two_orbits (e j : ℤ) (he : 2 ≤ e) (h : j=2*e) (h₁ : 2*e-1 ≤ e+1) :
    e=2 ∧ j=4 := by omega

theorem weight_unique (r n : ℤ) (h : (r+1)*n=(n+1)*r) : n=r := by
  nlinarith

theorem accidental_rank (a R : ℤ) (ha : 2 ≤ a)
    (hr : R=a+1) (hh : a*R=2*a) : False := by nlinarith

end LastRows

section ChartAlgebra
variable {K : Type*} [Field K]

theorem translated_W (u f b D t P l : K) (h : P*u=D*t) :
    (f+P)*(u+l)^2+(b-D*t)* (u+l) - (f*u^2+b*u)
      = 2*f*l*u+2*D*t*l+(f+P)*l^2+(b-D*t)*l := by
  linear_combination (u+2*l)*h

theorem shifted_W (u f b D t P l a : K) (h : P*u=D*t) :
    (f+P)*(u+l)^2+(b-a)*(u+l) - (f*u^2+b*u)
      = u*(D*t-a+2*f*l)+2*D*t*l+(f+P)*l^2+(b-a)*l := by
  linear_combination (u+2*l)*h

theorem shifted_Q (W Q b r c : K) :
    W*(Q-r)^2-b*(Q-r)+b*c-(W*Q^2-b*Q)
      = -2*(W*Q-b)*r+W*r^2+b*(c-r) := by ring

theorem swap_chart (W Q b α : K) (hq : Q ≠ 0) :
    let f := W*Q^2-b*Q
    let W₁ := Q*(f-α)
    let Q₁ := 1/Q
    let f₁ := W₁*Q₁^2+α*Q₁
    f₁ = W*Q-b ∧ Q₁*(f₁+b)=W ∧ W₁*Q₁=f-α := by
  dsimp
  refine ⟨?_,?_,?_⟩ <;> field_simp <;> ring

theorem swap_determinant (W Q b α : K) (_hq : Q ≠ 0) :
    let f := W*Q^2-b*Q
    (Q^3)*(-(1/Q^2))-(f-α+Q*(2*W*Q-b))*0 = -Q := by
  dsimp
  field_simp
  ring

theorem boundary_relations (W Q b D : K) :
    let f := W*Q^2-b*Q
    let S := Q*D
    W*Q*(W*Q-b) = W*f ∧ (W*Q-b)*S = f*D := by
  dsimp
  constructor <;> ring

theorem first_divisor (C j m e n p : ℤ) (he : C=n*e) (hj : j=p*e)
    (h : m*p-2*n=1) : m*j=2*C+e := by
  rw [he,hj]
  linear_combination e*h

theorem second_divisor (C e a j : ℤ) (he : C=a*e+(2*a+1)*j) :
    (2*a+1)*(e+2*j)=2*C+e := by rw [he]; ring

theorem recursion_exponent (C e a m : ℚ) (hm : m=2*a+1) (h : 1 ≤ a) :
    (a*(1-a*e)+a^2*(2*C+e))/m=a*(C-(C-1)/m) := by
  have hp : 0 < m := by linarith
  field_simp
  rw [hm]
  ring

theorem last_step (e C v n : ℕ) (he : 1 ≤ e) (hc : C=n*e)
    (hn : 1<n) (hv : 1<v) (hd : v ∣ e) : ∃ u : ℕ, e=v*u ∧ u<e ∧ e<C := by
  obtain ⟨u,hu⟩ := hd
  have h : 0 < u := by
    by_contra hf
    have : u=0 := by omega
    rw [this,mul_zero] at hu
    omega
  exact ⟨u,hu,by nlinarith,by nlinarith⟩

theorem residual_sign (ε z q t : K) (h : ε^2 = -1)
    (hq : q*(q+1)=(ε*z*(ε*z-1))*t^4) :
    q*(1+q)+t*(z*(-ε*t)^3+z^2*t^3)=0 := by
  linear_combination hq + ((z^2-z*ε)*t^4)*h

end ChartAlgebra

section Separation

theorem separation_step (x y z : ℤ) (h : x ≠ y) :
    1 ≤ (x-z)^2+(y-z)^2 := by
  by_cases ht : x=z
  · have tn : 0 < (y-z)^2 := sq_pos_of_ne_zero (by omega)
    nlinarith
  · have tn : 0 < (x-z)^2 := sq_pos_of_ne_zero (by omega)
    nlinarith

theorem separation_sum {ι : Type*} (s : Finset ι) (n : ι → ℤ) (i j : ι)
    (hi : i ∈ s) (hj : j ∈ s) (h : n i ≠ n j) :
    2*((s.card : ℤ)-1) ≤ ∑ a ∈ s, ∑ b ∈ s, (n a-n b)^2 := by
  classical
  have hij : i ≠ j := fun e => h (congrArg n e)
  let f (a : ι) := ∑ b ∈ s, (n a-n b)^2
  have ha : (s.card : ℤ) ≤ f i+f j := by
    unfold f
    rw [← sum_add_distrib]
    have hx : (∑ _a ∈ s, (1:ℤ)) ≤ ∑ b ∈ s, ((n i-n b)^2+(n j-n b)^2) :=
      sum_le_sum (fun b _ => separation_step _ _ _ h)
    simpa using hx
  have hj₁ : j ∈ s.erase i := mem_erase.mpr ⟨Ne.symm hij,hj⟩
  let rest := (s.erase i).erase j
  have hb (a : ι) : 1 ≤ f a := by
    let g (b : ι) := (n a-n b)^2
    have ht : 0 ≤ ∑ b ∈ rest, g b :=
      sum_nonneg (fun b _ => sq_nonneg _)
    have hu : 1 ≤ g i+g j := by
      unfold g
      nlinarith [separation_step (n i) (n j) (n a) h]
    change 1 ≤ ∑ b ∈ s, g b
    have hd : ∑ b ∈ rest, g b + g j = ∑ b ∈ s.erase i, g b :=
      sum_erase_add _ _ hj₁
    linarith [sum_erase_add s g hi]
  have hc : (rest.card : ℤ) ≤ ∑ a ∈ rest, f a := by
    have hx : (∑ _a ∈ rest, (1:ℤ)) ≤ ∑ a ∈ rest, f a :=
      sum_le_sum (fun a _ => hb a)
    simpa using hx
  have hd : ∑ a ∈ rest, f a + f j = ∑ a ∈ s.erase i, f a :=
    sum_erase_add _ _ hj₁
  have ht : rest.card = s.card-1-1 := by
    unfold rest
    rw [card_erase_of_mem hj₁,card_erase_of_mem hi]
  have hu : (s.card : ℤ)-2 ≤ rest.card := by omega
  change _ ≤ ∑ a ∈ s, f a
  linarith [sum_erase_add s f hi]

theorem odd_uniform {ι : Type*} (s : Finset ι) (n : ι → ℤ) (k : ℤ)
    (hk : 3 ≤ k)
    (hc : 48*((∑ j ∈ s, (k*(n j)^2+3*n j))+
          (∑ a ∈ s, ∑ b ∈ s, (n a-n b)^2)) < 48+5*(s.card : ℤ)) :
    ∀ i ∈ s, ∀ j ∈ s, n i=n j := by
  classical
  intro i hi j hj
  by_contra h
  have hn : 0 ≤ ∑ j ∈ s, (k*(n j)^2+3*n j) :=
    sum_nonneg (fun j _ => odd_nonneg _ _ hk)
  have hij : i ≠ j := fun e => h (congrArg n e)
  have ht : j ∈ s.erase i := mem_erase.mpr ⟨Ne.symm hij,hj⟩
  have hw : 0 < (s.erase i).card := card_pos.mpr ⟨j,ht⟩
  rw [card_erase_of_mem hi] at hw
  have hu := separation_sum s n i j hi hj h
  omega

end Separation

section Independence

theorem single_relation {ι : Type*} (s : Finset ι) (M : ι → ι → ℚ)
    (hneg : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → M i j < 0)
    (R v : ι → ℚ) (hR : ∀ j ∈ s, 0 < R j)
    (hker : ∀ i ∈ s, ∑ j ∈ s, M i j*R j=0)
    (hkerv : ∀ i ∈ s, ∑ j ∈ s, M i j*v j=0)
    (hne : s.Nonempty) : ∃ c : ℚ, ∀ j ∈ s, v j=c*R j := by
  classical
  obtain ⟨i,hi,hmin⟩ := exists_min_image s (fun j => v j/R j) hne
  let c := v i/R i
  refine ⟨c,?_⟩
  have hr (j : ι) (hj : j ∈ s) : c*R j ≤ v j :=
    (le_div_iff₀ (hR j hj)).mp (hmin j hj)
  have heq : v i=c*R i := by
    unfold c
    rw [div_mul_cancel₀ _ (ne_of_gt (hR i hi))]
  let f (j : ι) := M i j*(v j-c*R j)
  have hz : ∑ j ∈ s, f j = 0 := by
    have hfun : ∀ j, f j=M i j*v j-c*(M i j*R j) := by intro j; unfold f; ring
    simp_rw [hfun]
    rw [sum_sub_distrib, ← mul_sum, hkerv i hi, hker i hi, mul_zero, sub_zero]
  have hnp (j : ι) (hj : j ∈ s) : f j ≤ 0 := by
    by_cases hh : i=j
    · subst j
      unfold f
      rw [← heq,sub_self,mul_zero]
    · exact mul_nonpos_of_nonpos_of_nonneg (hneg i hi j hj hh).le
        (sub_nonneg.mpr (hr j hj))
  intro j hj
  by_contra hdiff
  have hh : i ≠ j := by rintro rfl; exact hdiff heq
  have hjneg : f j < 0 := mul_neg_of_neg_of_pos (hneg i hi j hj hh)
    (sub_pos.mpr (lt_of_le_of_ne (hr j hj) (Ne.symm hdiff)))
  have hn : ∑ l ∈ s.erase j, f l ≤ 0 :=
    sum_nonpos (fun l hl => hnp l (mem_of_mem_erase hl))
  linarith [sum_erase_add s f hj]

theorem no_relation {ι : Type*} (s : Finset ι) (M : ι → ι → ℚ)
    (hneg : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → M i j < 0)
    (R v w : ι → ℚ) (hR : ∀ j ∈ s, 0 < R j)
    (hker : ∀ i ∈ s, ∑ j ∈ s, M i j*R j=0)
    (hkerv : ∀ i ∈ s, ∑ j ∈ s, M i j*v j=0)
    (hw : 0 < ∑ j ∈ s, w j*R j) (hv : ∑ j ∈ s, w j*v j=0) :
    ∀ j ∈ s, v j=0 := by
  intro j hj
  obtain ⟨c,hc⟩ := single_relation s M hneg R v hR hker hkerv ⟨j,hj⟩
  have he : c*(∑ l ∈ s, w l*R l)=0 := by
    rw [mul_sum,← hv]
    apply sum_congr rfl
    intro l hl
    rw [hc l hl]
    ring
  have hzero := (mul_eq_zero.mp he).resolve_right (ne_of_gt hw)
  rw [hc j hj,hzero,zero_mul]

end Independence

#print axioms consecutive_plus
#print axioms single_residue
#print axioms finite_axis_sum
#print axioms finite_excluded
#print axioms odd_nonneg
#print axioms translated_energy
#print axioms odd_spread
#print axioms odd_weight
#print axioms node_plain
#print axioms node_special
#print axioms higher_plain
#print axioms higher_special
#print axioms rounding
#print axioms equal_discriminant
#print axioms integer_gap
#print axioms no_middle
#print axioms small_middle
#print axioms exceptional_middle
#print axioms dual_rank_one
#print axioms distinct_poles
#print axioms repeated_components
#print axioms pair_obstruction
#print axioms simple_budget
#print axioms row_two
#print axioms row_one
#print axioms two_orbits
#print axioms weight_unique
#print axioms accidental_rank
#print axioms translated_W
#print axioms shifted_W
#print axioms shifted_Q
#print axioms swap_chart
#print axioms swap_determinant
#print axioms boundary_relations
#print axioms first_divisor
#print axioms second_divisor
#print axioms recursion_exponent
#print axioms last_step
#print axioms residual_sign
#print axioms separation_step
#print axioms separation_sum
#print axioms odd_uniform
#print axioms single_relation
#print axioms no_relation

end Discriminant
