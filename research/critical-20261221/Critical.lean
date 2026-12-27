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
namespace Critical

section Early

theorem upper_and_lower (j k B u a : ℤ) (hB : B=k+1)
    (h₁ : u*a ≤ B+j) (h₂ : k+j ≤ u*a) :
    j=u*a-B ∨ j=u*a-B+1 := by omega

theorem early_negative (j k u c a : ℤ) (hu : 2 ≤ u)
    (hB : u*c=k+1) (h₁ : 1 ≤ j) (h₂ : j ≤ k)
    (ha : k+j=u*a) : c ≤ a ∧ a < 2*c := by
  constructor
  · exact le_of_mul_le_mul_left (by linarith : u*c ≤ u*a) (by linarith : 0 < u)
  · exact lt_of_mul_lt_mul_left (by linarith : u*a < u*(2*c)) (by linarith : 0 ≤ u)

theorem window (k u c a N j : ℤ) (hu : 2 ≤ u)
    (hB : u*c=k+1) (hN : N=u*(a-c)) (hl : c ≤ a) (hr : a < 2*c)
    (hj : 2 ≤ j) (h₂ : k+j ≤ u*a) :
    2 ≤ N ∧ N ≤ k-1 ∧ 1-N > -k ∧ 1-N < 0 := by
  have hca : c+1 ≤ a := by
    by_contra! h
    have : a=c := by omega
    subst a
    omega
  have hlow := mul_le_mul_of_nonneg_left hca (by linarith : 0 ≤ u)
  have hhigh := mul_le_mul_of_nonneg_left (show a ≤ 2*c-1 by omega)
    (by linarith : 0 ≤ u)
  have ha : 2 ≤ N := by linarith
  have hb : N ≤ k-1 := by linarith
  omega

theorem global_degree (j h u a B : ℤ) (hh : 0 < h)
    (bound : a*(u*h) ≤ (B+j)*h) : u*a-B ≤ j := by
  have H := le_of_mul_le_mul_right
    (show u*a*h ≤ (B+j)*h by linarith) hh
  linarith

theorem dropless (M h u k c : ℤ) (hm : M=u*h) (hb : k+1=c*u)
    (hh : 1 < (u-1)*h) :
    (c-1)*M < k*h-1 := by
  rw [hm]
  linarith only [congrArg (fun i => i*h) hb, hh]

theorem quadratic_gap (a d k : ℤ) (hk : a+1 < k)
    (hd : k ≤ (a+1)*d) (he : (a+2)*d=k+1)
    (ha : 1 ≤ a) : False := by
  have h : d ≤ 1 := by linarith
  linarith only [mul_le_mul_of_nonneg_left h (show 0 ≤ a+1 by omega), hk, hd]

end Early

section Signs

theorem eliminate_first (a g k S : ℚ) (h₁ : k*a+g=1)
    (h₂ : 2*a+(S-1)*g=0) :
    (k*(S-1)-2)*a=S-1 ∧ (k*(S-1)-2)*g= -2 := by
  constructor
  · linear_combination (S-1)*h₁ - h₂
  · linear_combination k*h₂ - 2*h₁

theorem eliminate_second (b h k S L H : ℚ) (h₁ : k*b+h= -L)
    (h₂ : 3*b+(S-2)*h= -H) :
    (k*(S-2)-3)*b=H-(S-2)*L ∧ (k*(S-2)-3)*h=3*L-k*H := by
  constructor
  · linear_combination (S-2)*h₁ - h₂
  · linear_combination k*h₂ - 3*h₁

theorem scaled_terms (k S d a g : ℚ) (ha : d*a=S-1) (hg : d*g= -2) :
    2*d^2*(k*(k-1)/2*a^2+k*a*g)=k*(S-1)*((k-1)*(S-1)-4) ∧
    d^2*((2*S-1)*a*g+(S-1)*(S-2)/2*g^2)= -2*(S+1)*(S-1) := by
  constructor
  · calc
      _ = k*(d*a)*((k-1)*(d*a)+2*(d*g)) := by ring
      _ = _ := by rw [ha,hg]; ring
  · calc
      _ = (2*S-1)*(d*a)*(d*g)+(S-1)*(S-2)/2*(d*g)^2 := by ring
      _ = _ := by rw [ha,hg]; ring

theorem positive_factor (k S n a b g h L H : ℚ)
    (hk : 7 ≤ k) (hS : 5 ≤ S) (hn : 0 < n)
    (h₁ : k*a+g=1) (h₂ : 2*a+(S-1)*g=0)
    (h₃ : k*b+h= -L) (h₄ : 3*b+(S-2)*h= -H)
    (hL : L=k*(k-1)/2*a^2+k*a*g)
    (hH : H=(2*S-1)*a*g+(S-1)*(S-2)/2*g^2) :
    0 < h-n*(b+a*g)+n*(n+1)/2*a^2 := by
  have hk0 : 0 < k := by linarith
  have hs1 : 0 < S-1 := by linarith
  have hs2 : 0 < S-2 := by linarith
  have hs3 : 0 < S+1 := by linarith
  have hd : 0 < k*(S-1)-2 := by nlinarith
  have he : 0 < k*(S-2)-3 := by nlinarith
  have hl : 0 < (k-1)*(S-1)-4 := by nlinarith
  obtain ⟨ha,hg⟩ := eliminate_first a g k S h₁ h₂
  obtain ⟨hb,hh⟩ := eliminate_second b h k S L H h₃ h₄
  obtain ⟨hl1,hh1⟩ := scaled_terms k S _ a g ha hg
  rw [← hL] at hl1
  rw [← hH] at hh1
  have hap : 0 < a := pos_of_mul_pos_right (ha.symm ▸ hs1 : 0 < _ * a) hd.le
  have hgn : g < 0 := neg_of_mul_neg_right (by rw [hg]; norm_num : _ * g < 0) hd.le
  have hlp : 0 < L := pos_of_mul_pos_right
    (show 0 < 2*(k*(S-1)-2)^2*L by rw [hl1]; positivity) (by positivity)
  have hhn : H < 0 := neg_of_mul_neg_right
    (show (k*(S-1)-2)^2*H < 0 by rw [hh1]; nlinarith) (by positivity)
  have hbn : b < 0 := neg_of_mul_neg_right
    (show (k*(S-2)-3)*b < 0 by rw [hb]; linarith only [hhn, mul_pos hs2 hlp]) he.le
  have hhp : 0 < h := pos_of_mul_pos_right
    (show 0 < (k*(S-2)-3)*h by rw [hh]; linarith only [hlp, mul_neg_of_pos_of_neg hk0 hhn]) he.le
  have hneg := mul_neg_of_pos_of_neg hn (add_neg hbn (mul_neg_of_pos_of_neg hap hgn))
  exact add_pos (sub_pos.mpr (lt_trans hneg hhp)) (by positivity)

theorem transfer_contradiction {F : Type*} [Field F] (A r₀ r₁ c Ω : F)
    (hu : Ω ≠ 0) (hp : A ≠ 0) (h : r₀ ≠ 0 ∨ r₁ ≠ 0)
    (first : A*r₁=r₀*c) (second : r₀*Ω=0) : False := by
  have hr := (mul_eq_zero.mp second).resolve_right hu
  rw [hr,zero_mul] at first
  exact h.elim (fun hh => hh hr) (fun hh => hh ((mul_eq_zero.mp first).resolve_left hp))

end Signs

section Interpolation

theorem early_product (s : Finset ℕ) (a : ℕ → ℚ)
    (ha : ∀ i ∈ s, 0 ≤ a i) :
    (1-∑ i ∈ s, a i) * (∏ i ∈ s, (1+a i)) ≤ 1 := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert b t hb ih =>
    have hs : ∀ i ∈ t, 0 ≤ a i := fun i hi => ha i (mem_insert_of_mem hi)
    have ab := ha b (mem_insert_self b t)
    have sn := sum_nonneg hs
    have pn : 0 ≤ ∏ i ∈ t, (1+a i) :=
      prod_nonneg (fun i hi => by linarith only [hs i hi])
    rw [sum_insert hb, prod_insert hb]
    have ht := ih hs
    have err := mul_nonneg (mul_nonneg ab (add_nonneg ab sn)) pn
    linarith only [ht, err]

theorem product_limit (s : Finset ℕ) (a : ℕ → ℚ) (e : ℚ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (he : e < 1) (hs : ∑ i ∈ s, a i < e) :
    0 < (1-e)*(∏ i ∈ s, (1+a i)) ∧ (1-e)*(∏ i ∈ s, (1+a i)) < 1 := by
  have hp : 0 < ∏ i ∈ s, (1+a i) :=
    prod_pos (fun i hi => by linarith only [ha i hi])
  exact ⟨mul_pos (sub_pos.mpr he) hp,
    lt_of_lt_of_le (mul_lt_mul_of_pos_right (by linarith only [hs]) hp)
      (early_product s a ha)⟩

theorem sum_limit (s : Finset ℕ) (a : ℕ → ℚ) (e u : ℚ)
    (he : 0 < e) (hu : 0 < u) (hc : (s.card : ℚ) < u)
    (ha : ∀ i ∈ s, a i ≤ e/u) :
    ∑ i ∈ s, a i < e := by
  calc
    _ ≤ ∑ _i ∈ s, e/u := sum_le_sum ha
    _ = (s.card : ℚ)*(e/u) := by simp
    _ < u*(e/u) := mul_lt_mul_of_pos_right hc (by positivity)
    _ = e := by field_simp

theorem product_ratio (u e f : ℚ) (hu : 2 ≤ u) (he : 0 < e) (hl : e ≤ 1/3)
    (hf : f ≤ 1/2) :
    0 < (u+2)*(1+e/u)/(u+1-f) ∧ (u+2)*(1+e/u)/(u+1-f) < 2 := by
  have hu0 : 0 < u := by linarith
  have hd : 0 < u+1-f := by linarith
  have h : e/u ≤ 1/6 := by rw [div_le_iff₀ hu0]; linarith
  constructor
  · positivity
  rw [div_lt_iff₀ hd]
  linarith only [hf, hu, mul_le_mul_of_nonneg_left h
    (show 0 ≤ u+2 by linarith)]

theorem product_separation (r v p t : ℚ)
    (hv : 0 < v) (hp : 0 < p) (hp2 : p < 2)
    (ht : t < 1) (h : v*r=p*t) : r ≠ 2/v := by
  intro hr
  have hr' := (eq_div_iff hv.ne').mp hr
  linarith only [h, hr', hp2, mul_lt_mul_of_pos_left ht hp]

theorem clear_derivative (F H L B D S E x : ℚ)
    (h₁ : H^2=D*L+S*F)
    (h₂ : L*H*E=B*D+x*F) :
    L^2*H*E-B*H^2=(x*L-S*B)*F := by
  linear_combination L*h₂-B*h₁

theorem remaining_pair (u h : ℤ) (hu : 3 ≤ u) (hh : 1 ≤ h)
    (h₂ : (u-2)*h ≤ 2) (he : u*h ≠ 3) :
    (u=3 ∧ h=2) ∨ (u=4 ∧ h=1) := by
  have h₃ : u ≤ 4 := by nlinarith
  have h : u=3 ∨ u=4 := by omega
  rcases h with rfl|rfl <;> omega

theorem narrow_case (u h : ℤ) (hu : 2 ≤ u) (hh : 1 ≤ h)
    (h₁ : (u-1)*h ≤ u+1) (h₂ : (u-2)*h ≤ 2) (he : u*h ≠ 3) :
    u*h=2 ∨ u*h=4 ∨ u*h=6 := by
  by_cases ut : u=2
  · subst u
    omega
  rcases remaining_pair u h (by omega) hh h₂ he with ⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> norm_num

end Interpolation

section Orbits
variable {K : Type*} [Field K]

theorem exponent_alignment (h u c : ℤ) (hu : (u-2)*h=2) :
    h*(u*c-1)-1=(h+1)*(2*c-1) := by
  linear_combination c*hu

theorem terminal_trace (x y b j : K) (hx : x ≠ 0) (hy : y ≠ 0)
    (hs : b= -(x+y)) (hp : j=x*y) :
    b^2/j=x/y+(x/y)⁻¹+2 := by
  rw [hs,hp]
  field_simp
  ring

theorem orbit_cubic (b δ P j z l : K) (h : j ≠ 0)
    (e₂ : b+δ+2*P=0)
    (e₁ : j+b*δ+P*(b-2*z)=0) (e₀ : δ*j=P*b*z)
    (eh : j= -l*P*z) :
    (1+l)*b^2=(4+2*l)*j := by
  have he : b = -l*δ := by
    apply mul_right_cancel₀ h
    linear_combination b*eh+l*e₀
  linear_combination l*b*e₂-2*l*e₁+b*he-4*eh

theorem orbit_quartic (b δ P j z l : K) (hb : b ≠ 0) (hj : j ≠ 0)
    (e₂ : b^2-δ-2*P=0)
    (e₁ : 2*b*j-δ*b-P*(b-2*z)=0)
    (e₀ : j^2-δ*j+P*b*z=0)
    (eh : P*z=l*b*j) :
    (1+l)*b^2=(3+4*l)*j := by
  have e₁' : 2*j-δ-P+2*l*j=0 := by
    apply mul_left_cancel₀ hb
    linear_combination e₁ - 2*eh
  have e₀' : j-δ+l*b^2=0 := by
    apply mul_left_cancel₀ hj
    linear_combination e₀ - b*eh
  linear_combination e₂+e₀'-2*e₁'

theorem no_integer_interval (x : ℚ) (i : ℤ) (hi : x=i)
    (low : 3 < x) (high : x < 4) : False := by
  have a : (3 : ℤ) < i := by exact_mod_cast (show (3 : ℚ) < i by linarith)
  have b : i < (4 : ℤ) := by exact_mod_cast (show (i : ℚ) < 4 by linarith)
  omega

theorem orbit_left_interval (l : ℚ) (hl : 0 < l) (hu : l < 1) :
    3 < (4+2*l)/(1+l) ∧ (4+2*l)/(1+l) < 4 := by
  have hd : 0 < 1+l := by linarith
  rw [lt_div_iff₀ hd, div_lt_iff₀ hd]
  constructor <;> linarith

theorem orbit_right_interval (l : ℚ) (hl : 0 < l) :
    3 < (3+4*l)/(1+l) ∧ (3+4*l)/(1+l) < 4 := by
  have hd : 0 < 1+l := by linarith
  rw [lt_div_iff₀ hd, div_lt_iff₀ hd]
  constructor <;> linarith

theorem norm_contradiction (k : ℕ) (hk : 2 ≤ k)
    (q t : ℚ) (hq : 0 < q) (hq1 : q < 1) (ht : q^6 < t^4)
    (eq : t^k=q^(2*k-1)) : False := by
  have h : (q^6)^k < (t^4)^k := by gcongr
  rw [pow_right_comm t 4 k, eq, ← pow_mul, ← pow_mul] at h
  have hle : q^((2*k-1)*4) ≤ q^(6*k) :=
    pow_le_pow_of_le_one hq.le hq1.le (by omega)
  exact (not_le_of_gt h) hle

theorem threshold (B : ℚ) (hb : 132 ≤ B) :
    128*(2*B^2-5*B+8) < B*(2*B^2-8*B+5) := by
  linarith only [hb, mul_nonneg (sq_nonneg B) (show 0 ≤ B-132 by linarith)]

theorem cramer_positive (B : ℚ) (hb : 6 ≤ B) :
    0 < 2*(2*B^2-5*B+8) ∧ 2*(2*B^2-5*B+8)<B*(2*B^2-8*B+5) := by
  constructor
  · nlinarith
  · linarith only [hb, mul_nonneg (sq_nonneg B) (show 0 ≤ B-6 by linarith)]

theorem first_pole_test (D F E C : K) (hd : D ≠ 0) (hc : C ≠ 0)
    (he : D^2=F*E) : C*D*E ≠ 0 := by
  have had : F*E ≠ 0 := he ▸ pow_ne_zero 2 hd
  exact mul_ne_zero (mul_ne_zero hc hd) (right_ne_zero_of_mul had)

end Orbits

section Rigid

open Polynomial
variable {K : Type*} [Field K]

theorem zero_of_exact_degree (F W : K[X]) (h : F ∣ W)
    (hsmall : W.natDegree < F.natDegree) : W=0 := by
  by_contra hW
  exact (not_le_of_gt hsmall) (natDegree_le_of_dvd h hW)

theorem even_count (F W : K[X]) (h : F ∣ W) (hn : W ≠ 0)
    (s : ℕ) (hf : F.natDegree=2*s) (hw : W.natDegree ≤ s+3) : s ≤ 3 := by
  have hh := natDegree_le_of_dvd h hn
  omega

theorem two_columns (a b c d X Y U V : K)
    (h : U=a*X+b*Y) (h' : V=c*X+d*Y) :
    d*U-b*V=(a*d-b*c)*X ∧ a*V-c*U=(a*d-b*c)*Y := by
  rw [h,h']
  constructor <;> ring

theorem multiplier_elimination (d f e m n R S T : K[X]) (a b : K)
    (hc : IsCoprime d f)
    (h : R*f=(e+m)*d+C a*T) (g : S*f=(e+n)*d+C b*T) :
    d ∣ C b*R-C a*S := by
  apply hc.dvd_of_dvd_mul_right
  refine ⟨C b*(e+m)-C a*(e+n), ?_⟩
  linear_combination (C b)*h-(C a)*g

theorem multiplier_unique (d f e m n R S T : K[X]) (a b : K)
    (hc : IsCoprime d f) (hd : d.natDegree=3)
    (hR : R.natDegree ≤ 1) (hS : S.natDegree ≤ 1)
    (hh : R.coeff 1 = S.coeff 1) (hn : R.coeff 1 ≠ 0)
    (h : R*f=(e+m)*d+C a*T) (g : S*f=(e+n)*d+C b*T) :
    a=b := by
  have hdiv := multiplier_elimination d f e m n R S T a b hc h g
  have hlow : (C b*R-C a*S).natDegree ≤ 1 :=
    (natDegree_sub_le _ _).trans (max_le
      ((natDegree_C_mul_le b R).trans hR) ((natDegree_C_mul_le a S).trans hS))
  have he := zero_of_exact_degree _ _ hdiv (by omega)
  have hx := congrArg (fun Z : K[X] => Z.coeff 1) he
  simp only [coeff_sub, coeff_C_mul, coeff_zero, ← hh] at hx
  exact (mul_right_cancel₀ hn (sub_eq_zero.mp hx)).symm

theorem root_comparison (x d e f g A m n : K)
    (hx : x ≠ 0) (hr : d^2=x*f)
    (h : 2*d*g=(e+1)*f+x*n)
    (h' : (e+m)*d+A*x*g=0) :
    (2*(e+m)+A*(e+1))*f+A*x*n=0 := by
  apply mul_left_cancel₀ hx
  linear_combination -2*(e+m)*hr - A*x*h + 2*d*h'

end Rigid

section Curves

theorem two_velocity {K : Type*} [Field K] (p q r s u v J t z : K)
    (ht : t=p*u+q*v) (hz : z=p*r+q*s) (hJ : J=u*s-v*r) :
    z*u=r*t+q*J ∧ z*v=s*t-p*J := by
  rw [ht,hz,hJ]
  constructor <;> ring

theorem signed_slopes (a b i j r s : ℤ) (hab : b < a) (hb : 0 < b)
    (h : a*i+b*j=a*r+b*s) (hj : 0 < j) (hs : 0 ≤ s) :
    0 < min j (r+s-i) := by
  have h₁ : 0 < b*j := mul_pos hb hj
  have h₂ : 0 ≤ (a-b)*s := mul_nonneg (by omega) hs
  have h₃ : 0 < a*(r+s-i) := by nlinarith
  apply lt_min hj
  by_contra! hne
  exact (not_le_of_gt h₃) (mul_nonpos_of_nonneg_of_nonpos (by omega) hne)

theorem derivative_weight (N s r n L J D : ℤ)
    (hj : J ≤ r+s-L) (hd : D ≤ N-s-(n-1)*L) :
    D+J ≤ r+N-n*L := by
  linarith

theorem convolution_weight (N r n k L A B : ℤ)
    (ha : A ≤ r-k*L) (hb : B ≤ N-(n-k)*L) :
    A+B ≤ r+N-n*L := by
  linarith

theorem divisor_cutoff {ι : Type*} (T : Finset ι) (L r p : ι → ℤ)
    (n : ℤ) (hn : (∑ v ∈ T, r v) < n*(∑ v ∈ T, L v))
    (hp : ∀ v ∈ T, p v ≤ r v-n*L v) :
    (∑ v ∈ T, p v) < 0 := by
  have hb := Finset.sum_le_sum hp
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum] at hb
  exact lt_of_le_of_lt hb (sub_neg.mpr hn)

theorem orders_equal (a b i j r s : ℤ) (hab : b < a) (hb : 0 < b)
    (h : a*i+b*j=a*r+b*s) (hd : a*r=a*i+b*(r-i)) :
    r=i ∧ s=j := by
  have hz : (a-b)*(r-i)=0 := by linear_combination hd
  have he := sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left (by omega))
  subst r
  have hh : b*s=b*j := by linarith
  exact ⟨rfl,mul_left_cancel₀ hb.ne' hh⟩

theorem affine_degree (a b u v : ℤ) (ha : 0 < a) (hb : 0 < b)
    (hu : 1 ≤ u) (hv : 1 ≤ v) (he : a*u+b*v=a+b) :
    u=1 ∧ v=1 := by
  have h₁ := mul_nonneg ha.le (sub_nonneg.mpr hu)
  have h₂ := mul_nonneg hb.le (sub_nonneg.mpr hv)
  have hz : a*(u-1)=0 := by linarith
  have hw : b*(v-1)=0 := by linarith
  exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left ha.ne'),
    sub_eq_zero.mp ((mul_eq_zero.mp hw).resolve_left hb.ne')⟩

end Curves

section Horizontal

theorem common_pole_strict (a b i h : ℤ)
    (hab : b<a) (hb : 0<b) (hi : 0 < i) (hh : h < i) :
    b*h < a*i :=
  lt_trans (mul_lt_mul_of_pos_left hh hb) (mul_lt_mul_of_pos_right hab hi)

theorem corner_gap (a b l m : ℤ)
    (h : l-m<a-b) (hm : m ≤ b) :
    0 ≤ b-m ∧ b-m < a-l := by omega

theorem constant_gap (a b k : ℤ) (hab : b<a) (hk : 2 ≤ k) :
    a+b*(k-1) < a*k := by
  have hp := mul_pos (sub_pos.mpr hab) (show 0 < k-1 by omega)
  linarith

theorem upper_exponent (a b j : ℤ) (hb : 0<b)
    (hd : a ∣ b*j) (hj : 1-a<j) : a ≤ b*(j+a) := by
  exact Int.le_of_dvd (mul_pos hb (show 0 < j+a by omega))
    (by rw [mul_add]; exact dvd_add hd (dvd_mul_left _ _))

theorem first_column (M i j : ℤ)
    (h : M-1 < i+j) (hh : i+j≤M) : i+j=M := by omega

theorem two_sheets {K : Type*} [Field K] (x r z l k s y : K)
    (hx : 2*z*x= -l*k) (hr : 2*z*r= -k) (hd : z^2=k*(s-l*y))
    (hk : k≠0) (hz : z≠0) :
    x=l*r ∧ 4*x^2*(s-l*y)=l^2*k := by
  constructor
  · apply mul_left_cancel₀ hz
    apply mul_left_cancel₀ (show (2 : K) ≠ 0 from by
      intro h
      rw [h,zero_mul,zero_mul] at hr
      exact hk (neg_eq_zero.mp hr.symm))
    linear_combination hx-l*hr
  · apply mul_left_cancel₀ hk
    linear_combination (2*z*x-l*k)*hx - 4*x^2*hd

theorem exact_form {K : Type*} [Field K] (x r y s p q K₀ dT dV : K)
    (hc : K₀ ≠ 0) (ht : K₀*dT = K₀*x*y-p*q)
    (hv : K₀*dV = K₀*r*s-p*q) : dT-dV=x*y-r*s := by
  apply mul_left_cancel₀ hc
  linear_combination ht-hv

end Horizontal

#print axioms upper_and_lower
#print axioms early_negative
#print axioms window
#print axioms global_degree
#print axioms dropless
#print axioms quadratic_gap
#print axioms eliminate_first
#print axioms eliminate_second
#print axioms scaled_terms
#print axioms positive_factor
#print axioms transfer_contradiction
#print axioms early_product
#print axioms product_limit
#print axioms sum_limit
#print axioms product_ratio
#print axioms product_separation
#print axioms clear_derivative
#print axioms remaining_pair
#print axioms narrow_case
#print axioms exponent_alignment
#print axioms terminal_trace
#print axioms orbit_cubic
#print axioms orbit_quartic
#print axioms no_integer_interval
#print axioms orbit_left_interval
#print axioms orbit_right_interval
#print axioms norm_contradiction
#print axioms threshold
#print axioms cramer_positive
#print axioms first_pole_test
#print axioms zero_of_exact_degree
#print axioms even_count
#print axioms two_columns
#print axioms multiplier_elimination
#print axioms multiplier_unique
#print axioms root_comparison
#print axioms two_velocity
#print axioms signed_slopes
#print axioms derivative_weight
#print axioms convolution_weight
#print axioms divisor_cutoff
#print axioms orders_equal
#print axioms affine_degree
#print axioms common_pole_strict
#print axioms corner_gap
#print axioms constant_gap
#print axioms upper_exponent
#print axioms first_column
#print axioms two_sheets
#print axioms exact_form

end Critical
