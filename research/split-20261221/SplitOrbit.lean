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
namespace SplitOrbit

section Orders

theorem pole_lift (p m q r : ℚ) (h : p=(q*m-1)*r) :
    q*(m*r)=p+r := by linear_combination -h

theorem positive_packet (u v : ℕ) (hu : 0<u) (hv : 0<v)
    (hs : u+v=2) : u=1 ∧ v=1 := by omega

theorem simple_threshold (m q i : ℕ) (hi : 1 < i) :
    1+i*(q*m-1) < i*(q*m) ∨ q*m=0 := by
  by_cases h : q*m=0
  · exact Or.inr h
  · left
    have ht : i*(q*m-1)+i=i*(q*m) := by
      rw [← Nat.mul_succ]
      exact congrArg (fun z => i*z) (show (q*m-1).succ=q*m by omega)
    omega

theorem double_threshold (m q i : ℕ) (hi : 2 < i) :
    2+i*(q*m-1) < i*(q*m) ∨ q*m=0 := by
  by_cases h : q*m=0
  · exact Or.inr h
  · left
    have ht : i*(q*m-1)+i=i*(q*m) := by
      rw [← Nat.mul_succ]
      exact congrArg (fun z => i*z) (show (q*m-1).succ=q*m by omega)
    omega

theorem double_profile (k a b u v : ℚ) (hk : k ≠ 0)
    (h₁ : 2*a*b=k*u) (h₂ : b^2=k*v) (w : ℚ) :
    a^2/k+u*w+v*w^2=(a+b*w)^2/k := by
  field_simp
  linear_combination -w*h₁-w^2*h₂

theorem weight_pair (d e s f ν R S ρ : ℚ) (h : s=d-R-S) (h' : f=e+ν+ρ) :
    ν*s+R*f=(ν*d+R*e)-(S*ν-R*ρ) := by rw [h,h']; ring

theorem first_zero (d S σ L ν : ℚ) (hd : 0<d) (hS : d<S)
    (hs : 0<σ) (hl : 0<L) (hn : 0<ν) (a : ℕ) :
    d*L*ν-(a:ℚ)*(σ+S*L*ν) ≠ 0 := by
  cases a with
  | zero => simp [ne_of_gt hd,ne_of_gt hl,ne_of_gt hn]
  | succ j =>
    have h₁ := mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_right hS hl) hn
    have h₂ : 0<σ+S*L*ν := by linarith [mul_pos (mul_pos hd hl) hn]
    have h₃ := mul_nonneg (Nat.cast_nonneg (α:=ℚ) j) h₂.le
    push_cast
    linarith

theorem high_assignment (A B M N S p q n : ℚ) (hM : 0<M) (hN : 0<N)
    (hs : M+N=B) (h : 0<(S*B-1)*n/(p*q))
    (ha : (S*B-1)*n/(p*q) ≤ (A-B)*M) :
    B<A ∧ M<B := by
  constructor
  · by_contra! he
    have := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr he) hM.le
    linarith
  · linarith

theorem weighted_deficit {ι : Type*} (s : Finset ι)
    (a b K : ℚ) (m σ L : ι → ℚ)
    (hm : ∀ i ∈ s, 0 ≤ m i)
    (h : ∀ i ∈ s, K*L i ≤ (a-b)*σ i) :
    K*(∑ i ∈ s, m i*L i) ≤ (a-b)*(∑ i ∈ s, m i*σ i) := by
  rw [mul_sum,mul_sum]
  refine sum_le_sum ?_
  intro i hi
  simpa only [mul_left_comm K (m i),mul_left_comm (a-b) (m i)] using
    (mul_le_mul_of_nonneg_left (h i hi) (hm i hi))

theorem two_deficit (B M₁ M₂ b₁ b₂ j u : ℚ)
    (h₁ : 0<M₁) (h₂ : 0<M₂) (hb : 0<b₁+1) (hc : 0<b₂+1)
    (hm : M₁+M₂≤B) (ha : (b₁+1)/M₁+(b₂+1)/M₂ ≤ u)
    (hd : u*B ≤ b₁+b₂+j) (hj : j≤2*(b₁+1)) (hcmp : b₁≤b₂) : False := by
  have hp : 0<B := by linarith
  have hx := (mul_le_mul_of_nonneg_right ha hp.le).trans hd
  have ha' := mul_le_mul_of_nonneg_left hm hb.le
  have hb' := mul_le_mul_of_nonneg_left hm hc.le
  field_simp at hx
  have ht : 0 ≤ (b₁+1)*(M₁-M₂)^2 := mul_nonneg hb.le (sq_nonneg _)
  have hu := mul_nonneg (sub_nonneg.mpr hcmp) (sq_nonneg M₁)
  have hz := mul_le_mul_of_nonneg_right hj (mul_pos h₁ h₂).le
  have hq := mul_le_mul_of_nonneg_right ha' h₂.le
  have hr := mul_le_mul_of_nonneg_right hb' h₁.le
  have hw := mul_pos h₁ h₂
  linarith

end Orders

section Rotation

theorem contact_term (a b I c : ℚ) (hi : I ≤ b) (hmin : a ≤ b)
    (htri : c ≤ max a b) : max I c ≤ b := by
  rw [max_eq_right hmin] at htri
  exact max_le hi htri

theorem contact_bound {ι : Type*} (s : Finset ι)
    (D C : ι → ℚ) (I : ℚ) (j : ι) (hm : ∀ i ∈ s, D j ≤ D i)
    (hi : ∀ i ∈ s, I ≤ D i) (ht : ∀ i ∈ s, C i ≤ max (D j) (D i)) :
    ∑ i ∈ s, max I (C i) ≤ ∑ i ∈ s, D i := by
  exact sum_le_sum fun i h => contact_term _ _ _ _ (hi i h) (hm i h) (ht i h)

theorem contact_strict {ι : Type*} (s : Finset ι)
    (D C : ι → ℚ) (I : ℚ) (j : ι) (hj : j ∈ s) (hc : C j ≤ I)
    (hm : ∀ i ∈ s, D j ≤ D i) (hi : ∀ i ∈ s, I < D i)
    (ht : ∀ i ∈ s, C i ≤ max (D j) (D i)) :
    ∑ i ∈ s, max I (C i) < ∑ i ∈ s, D i := by
  apply sum_lt_sum
  · exact fun i h => contact_term _ _ _ _ (hi i h).le (hm i h) (ht i h)
  · exact ⟨j,hj,by rw [max_eq_left hc]; exact hi j hj⟩

theorem orbit_average {ι κ : Type*} (s : Finset ι) (r : Finset κ)
    (D : ι → κ → ℚ) (a m : ℚ) (hn : 0 < r.card)
    (hd : ∀ j ∈ r, ∑ i ∈ s, D i j=m)
    (ha : ∀ i ∈ s, r.card*a ≤ ∑ j ∈ r, D i j) :
    (s.card:ℚ)*a ≤ m := by
  have h := sum_le_sum ha
  rw [sum_comm (s:=s) (t:=r),sum_congr rfl hd,sum_const,sum_const,
      nsmul_eq_mul,nsmul_eq_mul] at h
  apply le_of_mul_le_mul_left _ (show (0:ℚ)<r.card by exact_mod_cast hn)
  rw [mul_left_comm]
  exact h

theorem common_center (A A' q B c : ℚ) (h : A=A'+(q-1)*B) :
    c*(B-A')=c*(q*B-A) := by rw [h]; ring

theorem strict_contact (M B q m a : ℚ) (hm : 0<m) (hM : 0<M)
    (h : (M/m)*B+q*(B-M)*a < q*B*a) : B/m < q*a := by
  rw [div_lt_iff₀ hm]
  field_simp at h
  apply lt_of_mul_lt_mul_left _ hM.le
  linarith

theorem orbit_ceiling (e h B c : ℚ) (hB : 0<B) (hh : 0<h)
    (he : B/h*e ≤ c) : e ≤ c*h/B := by
  rw [le_div_iff₀ hB]
  field_simp at he
  linarith

theorem nonzero_residue {K L : Type*} [Field K] [Field L] (i : K →+* L)
    (t : L) (ht : ∀ c, t ≠ i c) (a b : K) (h : a ≠ 0 ∨ b ≠ 0) :
    i a + i b*t ≠ 0 := by
  intro he
  by_cases hb : b=0
  · subst b
    simp at he
    exact h.elim (fun ha => ha he) (fun hn => hn rfl)
  apply ht (-a/b)
  rw [map_div₀,map_neg,eq_div_iff ((map_ne_zero i).mpr hb)]
  linear_combination he

end Rotation

section Quadratic

variable {R : Type*} [CommRing R]

theorem quadratic_integral {a b X Y : R} (h : IsCoprime a b)
    (eq : a^2+X*a*b+Y*b^2=0) : IsUnit b := by
  obtain ⟨u,v,hu⟩ := h
  apply isUnit_of_dvd_one
  refine ⟨2*u*v*a+v^2*b-u^2*(X*a+Y*b),?_⟩
  calc
    1=(u*a+v*b)^2 := by rw [hu,one_pow]
    _=_ := by linear_combination u^2*eq

theorem pole_budget {a b Q F : R} (h : IsCoprime a b)
    (eq : Q*a=F*b) : b ∣ Q := by
  obtain ⟨u,v,hu⟩ := h
  refine ⟨u*F+v*Q,?_⟩
  linear_combination u*eq-Q*hu

theorem trace_product (a b c u v z : R)
    (hs : a = -b*(u+v)) (hp : c=b*u*v) :
    b*((u-z)+(v-z))= -a-2*b*z ∧
    b*((u-z)*(v-z))= c+a*z+b*z^2 ∧
    a^2-4*b*c=b^2*(u-v)^2 := by
  rw [hs,hp]
  constructor
  · ring
  constructor <;> ring

theorem discr_quad (a b c w : R) :
    (b+2*a*w)^2-(b^2-4*a*c)=4*a*(a*w^2+b*w+c) := by ring

theorem jacobian_factor (g l m u v x y s t : R) (n : ℕ) :
    g^(n+1) ∣ (m*u+g*x)*(((n:R)+1)*g^n*v*l+g^(n+1)*t) -
              (m*v+g*y)*(((n:R)+1)*g^n*u*l+g^(n+1)*s) := by
  refine ⟨m*(u*t-v*s)+((n:R)+1)*l*(x*v-y*u)+g*(x*t-y*s),?_⟩
  rw [pow_succ]
  ring

end Quadratic

section Elimination

theorem signed_pole (m M B b r p q A : ℚ)
    (hm : 0<m) (hr : 0<r) (hs : m≤M) (hg : M<B)
    (hl : B/m ≤ A) (hb : b=m*r) (hd : q*b=p+r)
    (hu : 1-q*B ≥ p*B-(b+1)*(q*B-A)) : False := by
  have ha := (div_le_iff₀ hm).mp hl
  have hA : 1<A := by
    apply lt_of_mul_lt_mul_right _ hm.le
    linarith
  subst b
  have h' := mul_le_mul_of_nonneg_right ha hr.le
  have hy := congrArg (fun c => c*B) hd
  linarith

theorem zero_mark (B b p q A : ℚ) (hB : 1<B) (hb : 0≤b) (ha : 0<A)
    (hd : q*b=p-1) (hu : 1-q*B ≥ p*B-(b+1)*(q*B-A)) : False := by
  have hx := mul_nonneg hb ha.le
  have hy := congrArg (fun c => c*B) hd
  linarith

theorem const_impossible (A M B b μ h D : ℚ)
    (hh : 0<h) (hm : 0<M) (hg : M<B) (hp : 0<μ) (hb : μ≤b+1)
    (ha : (b+1)/M ≤ A) (hl : h*A ≤ D) (hu : D ≤ μ*h/B) : False := by
  have hB : 0<B := hm.trans hg
  have hx := (div_le_iff₀ hm).mp ha
  have hA : 0<A := lt_of_lt_of_le (div_pos (hp.trans_le hb) hm) ha
  have hy := (le_div_iff₀ hB).mp (hl.trans hu)
  have hz := mul_lt_mul_of_pos_left hg hA
  apply not_lt_of_ge hy
  rw [mul_assoc,mul_comm μ h]
  exact mul_lt_mul_of_pos_left (by linarith) hh

theorem unequal_beta (A B m b q r κ : ℚ)
    (hm : 0<m) (hr : 0<r) (hB : 1≤B) (hq : 2<q) (hk : κ≤1)
    (hb : b=m*r) (ha : B/m≤A)
    (hu : 1-q*B ≥ (q*b-r-κ)*B-b*(q*B-A)) : False := by
  have hba := mul_le_mul_of_nonneg_right ((div_le_iff₀ hm).mp ha) hr.le
  have h₁ : 0<B := by linarith
  have h₂ := mul_lt_mul_of_pos_right hq h₁
  have h₃ := mul_le_mul_of_nonneg_right hk h₁.le
  rw [hb] at hu
  linarith

theorem mean_degree (p q b B A I W : ℚ)
    (h₁ : (p-1)*B-b*(q*B-A) ≤ W) (h₂ : W ≤ 1-q*B-I) :
    q*B-1+I ≤ (q*b-p+1)*B-b*A := by linarith

theorem strict_mean (Q b p q r m B A : ℚ)
    (hm : 0<m) (hr : 0<r) (hb : b=m*r) (hd : q*b=p+r)
    (ha : B/m<A) (h : Q≤(q*b-p+1)*B-b*A) :
    Q<B := by
  have hx := mul_lt_mul_of_pos_right ((div_lt_iff₀ hm).mp ha) hr
  rw [hd,hb] at h
  linarith

theorem full_fiber (p q b r m B M a I W : ℚ)
    (hm : 0<m) (hr : 0<r) (hM : 0<M) (hb : b=m*r) (hd : q*b=p+r)
    (ha : (M/m)*B+q*(B-M)*a < q*B*a)
    (hl : (p-1)*B-b*(q*B-q*a) ≤ W) (hu : W ≤ 1-q*B-I)
    (hJ : B≤q*B-1+I) : False := by
  have hx := strict_contact M B q m a hm hM ha
  have hy := mean_degree p q b B (q*a) I W hl hu
  exact not_lt_of_ge hJ (strict_mean _ _ _ _ _ _ _ _ hm hr hb hd hx hy)

theorem trace_primitive (d h S : ℚ) (h₁ : h ≠ 0) (h₂ : S ≠ 0)
    (he : h*S=1+d) : d≠-1 := by
  intro hu
  exact mul_ne_zero h₁ h₂ (by linarith)

theorem index_cases (d e : ℕ) (hd : 1≤d) (he : 1≤e) (h : d*e≤2) :
    (d=1 ∧ e=1) ∨ (d=1 ∧ e=2) ∨ (d=2 ∧ e=1) := by
  have hd' := Nat.mul_le_mul_left d he
  have he' := Nat.mul_le_mul_right e hd
  have ht : d=1 ∨ d=2 := by omega
  rcases ht with rfl|rfl <;> simp at h <;> omega

theorem high_both (B M₁ M₂ b₁ b₂ ν : ℚ) (hv : 0<ν) (hm : M₁+M₂<B)
    (h₁ : b₁+1≤ν*M₁) (h₂ : b₂+1≤ν*M₂) :
    b₁+b₂+2 < ν*B := by linarith [mul_lt_mul_of_pos_left hm hv]

theorem second_bound (j E B M : ℚ)
    (he : B/2≤E) (hj : j+2*E≤2*(B-M)) : j≤B-2*M := by linarith

end Elimination

section Sharp

theorem corner_forces_equal (q M N r : ℚ) (hm : M≤N)
    (hq : 0<q-r) (h : q*N-r*N ≤ q*M-r*M) : M=N := by
  apply le_antisymm hm
  apply le_of_mul_le_mul_left _ hq
  linarith

theorem simple_contact_no_equality (M₁ M₂ B m₁ m₂ A : ℚ)
    (hm : 0<m₁) (hp : 0<M₁) (hq : 0<M₂)
    (hg : m₁≤m₂) (hB : 0<B) (h : (M₁/m₁+M₂/m₂)*B < (M₁+M₂)*A) :
    B/m₂<A := by
  have hx := div_le_div_of_nonneg_left hp.le hm hg
  have ht := mul_le_mul_of_nonneg_right (add_le_add_left hx (M₂/m₂)) hB.le
  have hh : ((M₁+M₂)/m₂)*B < (M₁+M₂)*A := by
    rw [add_div]
    linarith
  rw [div_mul_eq_mul_div, mul_div_assoc] at hh
  exact lt_of_mul_lt_mul_left hh (by linarith)

theorem mixed_mark (B b p q Q A : ℚ) (hb : 0<b) (ha : 0<A)
    (hd : q*b=p-1) (hh : 0≤Q) (h : Q≤(q*b-p+1)*B-b*A) : False := by
  rw [hd] at h
  linarith [mul_pos hb ha]

theorem normalized_odd (h d k : ℕ) (hh : 0<h) (hd : 0<d)
    (ha : d∣h) (hb : h∣2*d) (he : d≠h) (hk : k=h/d) :
    h=2*d ∧ k=2 := by
  obtain ⟨j,hj⟩ := ha
  have hm : h≤2*d := Nat.le_of_dvd (by omega) hb
  have hj' : j≤2 := by
    apply Nat.le_of_mul_le_mul_left _ hd
    rw [← hj,Nat.mul_comm d 2]
    exact hm
  have ht : j=2 := by
    have hh' : j=0 ∨ j=1 ∨ j=2 := by omega
    rcases hh' with rfl|rfl|rfl <;> simp_all
  have hs : h=2*d := by rw [hj,ht,Nat.mul_comm]
  exact ⟨hs,by rw [hk,hs,Nat.mul_div_cancel _ hd]⟩

theorem odd_test (u v : ℚ) (n : ℕ) (h : u+v>0) :
    0 < u^(2*n+1)+v^(2*n+1) := by
  have he : Odd (2*n+1) := ⟨n,rfl⟩
  have hv : -v<u := by linarith
  have h' := he.strictMono_pow hv
  change (-v)^(2*n+1)<u^(2*n+1) at h'
  rw [he.neg_pow] at h'
  linarith

end Sharp

#print axioms pole_lift
#print axioms positive_packet
#print axioms simple_threshold
#print axioms double_threshold
#print axioms double_profile
#print axioms weight_pair
#print axioms first_zero
#print axioms high_assignment
#print axioms weighted_deficit
#print axioms two_deficit
#print axioms contact_term
#print axioms contact_bound
#print axioms contact_strict
#print axioms orbit_average
#print axioms common_center
#print axioms strict_contact
#print axioms orbit_ceiling
#print axioms nonzero_residue
#print axioms quadratic_integral
#print axioms pole_budget
#print axioms trace_product
#print axioms discr_quad
#print axioms jacobian_factor
#print axioms signed_pole
#print axioms zero_mark
#print axioms const_impossible
#print axioms unequal_beta
#print axioms mean_degree
#print axioms strict_mean
#print axioms full_fiber
#print axioms trace_primitive
#print axioms index_cases
#print axioms high_both
#print axioms second_bound
#print axioms corner_forces_equal
#print axioms simple_contact_no_equality
#print axioms mixed_mark
#print axioms normalized_odd
#print axioms odd_test

end SplitOrbit
