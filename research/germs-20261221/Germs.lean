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
namespace Germs

section Descent

theorem smaller_mark (a δ k θ θ' : ℚ) (ha : 0 < a) (hd : 0 < δ)
    (hk : 1 ≤ k) (ht : 1 < θ)
    (he : (a+k*δ)*θ' = a*θ+δ) : θ' < θ := by
  have h1 : 0 < k*θ-1 := by nlinarith
  have h2 : 0 < a+k*δ := by nlinarith
  by_contra! hn
  linarith only [he, mul_pos hd h1, mul_le_mul_of_nonneg_left hn h2.le]

theorem sum_bound {ι : Type*} (I : Finset ι) (u x : ι → ℚ) (a : ℚ)
    (h : ∀ i ∈ I, u i ≤ a*x i) : ∑ i ∈ I, u i ≤ a*(∑ i ∈ I, x i) := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum h

theorem degree_ceiling (a δ k θ b D T : ℚ) (hd : 0 < δ)
    (lo : a*θ+a*T ≤ b-D*δ) (hi : b ≤ a*θ+δ+(a+k*δ)*T) :
    D ≤ 1+k*T := by
  by_contra! hn
  linarith only [lo, hi, mul_lt_mul_of_pos_right hn hd]

theorem pure_leading_degree (a δ k θ b D T : ℚ) (ha : 0 < a) (hk : 0 < k)
    (lo : a*θ+a*T ≤ b-D*δ) (hp : (a+k*δ)*D=k*b) :
    k*θ+k*T ≤ D := by
  by_contra! hn
  linarith only [mul_le_mul_of_nonneg_left lo hk.le, hp, mul_lt_mul_of_pos_left hn ha]

-- Covers both premature stopping and absence of the new critical coefficient.
theorem product_obstruction (a δ k θ b D T : ℚ) (ha : 0 < a) (hd : 0 < δ)
    (hk : 1 ≤ k) (ht : 1 < θ)
    (lo : a*θ+a*T ≤ b-D*δ) (hi : b ≤ a*θ+δ+(a+k*δ)*T) :
    (a+k*δ)*D ≠ k*b := by
  intro hp
  have h1 := degree_ceiling a δ k θ b D T hd lo hi
  have h2 := pure_leading_degree a δ k θ b D T ha (by linarith) lo hp
  nlinarith

theorem next_integer (a k E δ r d : ℚ) :
    r*d*(k*(E+δ)-(a+k*δ)) = r*d*(k*E-a) := by
  ring

theorem mark_inheritance (a k n E r d l : ℚ) (h : a*l=n*E) :
    n*(l-1)*(r*d*(k*E-a)) = d*(r*(n*E-a))*(k*l-n) := by
  linear_combination r*d*(k-n)*h

end Descent

section FiniteEscape

-- At a finite pole, a pole of L at a k-fold root would have
-- order (eD-b)k/(bn). The identity is written without division.
def poleEq (n b D e k r : ℕ) : Prop :=
  e*D*k = b*k+b*n*r

theorem orbit_excludes_pole (n b D e k r : ℕ) (hb : 0 < b) (hk : 0 < k)
    (he : e ≤ b) (horb : D*k ≤ n) (hr : 1 ≤ r) :
    ¬ poleEq n b D e k r := by
  unfold poleEq
  have u : e*D*k ≤ b*n*r :=
    calc
      e*D*k = e*(D*k) := by ring
      _ ≤ b*n := Nat.mul_le_mul he horb
      _ ≤ b*n*r := Nat.le_mul_of_pos_right _ hr
  have p := Nat.mul_pos hb hk
  omega

theorem central_pole_bound (n b D e k r : ℕ) (hb : 0 < b) (hd : 1 < D)
    (he : e ≤ b) (hk : k < n) (h : poleEq n b D e k r) :
    r+1 < D := by
  unfold poleEq at h
  have u : e*D*k ≤ b*D*k := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ he)
  have v := Nat.mul_lt_mul_of_pos_left hk (Nat.mul_pos hb (show 0 < D-1 by omega))
  have vd : b*D*k = b*(D-1)*k+b*k := by
    have hh : D-1+1=D := by omega
    calc
      b*D*k = b*(D-1+1)*k := by rw [hh]
      _ = _ := by ring
  by_contra! hbad
  have vv : b*(D-1)*n ≤ b*n*r := by
    rw [mul_right_comm b (D-1) n]
    exact Nat.mul_le_mul_left _ (by omega)
  omega

-- Either a nonzero orbit contains a pole, or the zero orbit must pay
-- for all D zeros beyond the pole of degree one at infinity.
def rootBudget (n b D e : ℕ) : Prop :=
    (∃ k r : ℕ, 0 < k ∧ D*k ≤ n ∧ 1 ≤ r ∧ poleEq n b D e k r) ∨
    (∃ k r : ℕ, k < n ∧ D ≤ r+1 ∧ poleEq n b D e k r)

theorem escape_requires_ramification (n b D e : ℕ)
    (hb : 0 < b) (hs : b < e*D) (h : rootBudget n b D e) : b < e := by
  by_contra! he
  have hd : 1 < D := by
    by_contra! bad
    have u := Nat.mul_le_mul he bad
    omega
  rcases h with ⟨k,r,hk,horb,hr,hp⟩ | ⟨k,r,hk,hr,hp⟩
  · exact orbit_excludes_pole n b D e k r hb hk he horb hr hp
  · have u := central_pole_bound n b D e k r hb hd he hk hp
    omega

theorem no_simple_escape (n b D : ℕ) (hb : 0 < b) (hs : b < 1*D) :
    ¬ rootBudget n b D 1 := by
  intro h
  have u := escape_requires_ramification n b D 1 hb hs h
  omega

def pdiff (d : ℕ) (a : ℤ → ℚ) (i : ℤ) : ℚ :=
   ((i+d : ℤ) : ℚ)/(d : ℚ) * a (i+d)

theorem no_puiseux_residue (d : ℕ) (a : ℤ → ℚ) :
    pdiff d a (- (d : ℤ)) = 0 := by
  simp [pdiff]

theorem distinct_leading_roots (d : ℕ) (a : ℤ → ℚ) (A x y : ℚ)
    (hA : A ≠ 0) (hxy : x ≠ y) :
    pdiff d a (- (d : ℤ)) ≠ A*(x-y) := by
  rw [no_puiseux_residue]
  exact (mul_ne_zero hA (sub_ne_zero.mpr hxy)).symm

theorem action_difference (u v w j p q : ℚ)
    (h : u*v-w*j=p) : j*w-u*v+q = q-p := by
  linear_combination -h

end FiniteEscape

section Transport

theorem residue_transport (A B k h δ α : ℚ) :
    A*α-B+(k*α+h+1)*δ =
      (A+k*δ)*α-(B-(k-1)*δ)+(h+2-k)*δ := by
  ring

theorem rotation_weight (R B k h δ : ℤ) :
    (h+1)*(R+δ)+(B-(k-1)*δ)+(k-2-h)*δ = (h+1)*R+B := by
  ring

theorem outer_weight (x R n : ℤ) :
    x+R-n*R+(n-1)*R=x := by
  ring

theorem marked_degree (R A B u n h : ℤ)
    (hu : u=A-n*R) :
    (h+1)*R+B-A+u+n*R = (h+1)*R+B := by
  rw [hu]
  ring

-- The moving-root equation in G1035b has the same scalar for every i.
theorem moving_root (a b θ k l C : ℚ)
    (h : (1-θ*k)*l=a) (hc : C = (θ*k-1)*l*b) :
    C = -a*b := by
  rw [hc, ← h]
  ring

theorem only_translation {ι : Type*} (I : Finset ι)
    (w u : ι → ℚ) (d C : ℚ) (hd : d ≠ 0)
    (hw : (∑ i ∈ I, w i) ≠ 0)
    (hu : ∑ i ∈ I, w i*u i = 0) (h : ∀ i ∈ I, C = d*u i) :
    ∀ i ∈ I, u i = 0 := by
  have h0 : (∑ i ∈ I, w i)*C = 0 := by
    calc
      _ = ∑ i ∈ I, w i*C := Finset.sum_mul _ _ _
      _ = ∑ i ∈ I, d*(w i*u i) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [h i hi]
        ring
      _ = 0 := by rw [← Finset.mul_sum, hu, mul_zero]
  have hc := (mul_eq_zero.mp h0).resolve_left hw
  intro i hi
  exact (mul_eq_zero.mp ((h i hi).symm.trans hc)).resolve_left hd

theorem marker_uniqueness (i p q q' a : ℚ) (hi : i ≠ 0) (hp : p ≠ 0)
    (h : i*p*q = a) (h' : i*p*q' = a) : q=q' := by
  exact mul_left_cancel₀ (mul_ne_zero hi hp) (h.trans h'.symm)

theorem local_shear (e i a c : ℚ)
    (h : (e+i)*c+a=0) : e*c+i*c = -a := by
  linear_combination h

theorem leading_tail (m w e α : ℚ)
    (hm : m ≠ 0) (he : e ≠ 0)
    (h : -e*m*w = -m*e*α) : w=α := by
  apply mul_left_cancel₀ (mul_ne_zero he hm)
  linear_combination -h

end Transport

section HighRoot

theorem pole_bill (m a j : ℤ) (hj : 1 ≤ j) (ha : 2*a ≤ m) :
    j*m-a ≤ (2*j-1)*(m-a) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hj) (sub_nonneg.mpr ha)]

theorem regroup (k j g : ℤ)
    (h : (2*j-(k-4))*(k+1) ≤ (2*j-1)*(2*k+1-g)) :
    (2*j-1)*(g-k) ≤ (k-5)*(k+1) := by
  linarith only [h]

theorem high_deficit (k e g μ : ℤ) (he : 3 ≤ e)
    (hg : 2*k-8 ≤ g) (hm : μ=(e-1)*g-(2*k-9)*(e+1))
    (hu : μ ≤ 2*g) : e ≤ 8*k-33 := by
  nlinarith [mul_le_mul_of_nonneg_left hg (by linarith : (0:ℤ) ≤ e-3)]

theorem high_budget_impossible (k g j : ℤ) (hk : 11 ≤ k)
    (hg : 2*k-8 ≤ g) (hj : 8*k-13 ≤ 3*(2*j-1))
    (h : (2*j-1)*(g-k) ≤ (k-5)*(k+1)) : False := by
  have u := mul_le_mul hj (show k-8 ≤ g-k by omega)
    (show 0 ≤ k-8 by omega) (show 0 ≤ 3*(2*j-1) by omega)
  nlinarith [sq_nonneg (k-11)]

theorem low_budget_impossible (k g j : ℤ) (hk : 15 ≤ k)
    (hg : 2*k-7 ≤ g) (hj : 8*k-15 ≤ 3*(2*j-1))
    (h : (2*j-1)*(g-k) ≤ (k-5)*(k+1)) : False := by
  have u := mul_le_mul hj (show k-7 ≤ g-k by omega)
    (show 0 ≤ k-7 by omega) (show 0 ≤ 3*(2*j-1) by omega)
  nlinarith [sq_nonneg (k-15)]

theorem small_congruence (a b c g : ℤ)
    (h : 4*a=4*b*g-(2*c+1)*(4*b+2)) : False := by
  have u : 4*(a-b*g+2*c*b+b+c) = -2 := by linear_combination h
  omega

theorem nine_congruence (g μ : ℤ) (hg : 11 ≤ g)
    (h : μ=16*g-162) (hm : 2*μ ≤ g) : False := by omega

theorem low_count (g μ k : ℤ) (hk : 15 ≤ k)
    (h : μ=(2*k-2)*g-(2*k-9)*(2*k))
    (hm : 0 ≤ μ) : 2*k-7 ≤ g := by
  by_contra! he
  nlinarith [mul_le_mul_of_nonneg_left (show g ≤ 2*k-8 by omega)
    (by omega : (0:ℤ) ≤ 2*k-2)]

theorem bounded_small_k (h k : ℤ) (hk : k = 7 ∨ k = 9)
    (hh : 4 ≤ h) (h1 : k*h-1 ≤ 8*k-33) : k*h-1 = 35 := by
  rcases hk with rfl | rfl <;> omega

theorem prime_case_three (c : ℤ) :
    2*(3*c-1)-1 = 3*(2*c-1) := by ring

end HighRoot

section LocalPolynomial
open Polynomial

theorem one_level_rule {K : Type*} [Field K] (F Q : K[X])
    (θ : K) (h : F*derivative (F*Q) - C θ*derivative F*(F*Q) = F)
    (hf : F ≠ 0) :
    F*derivative Q - C (θ-1)*derivative F*Q = 1 := by
  apply mul_left_cancel₀ hf
  rw [derivative_mul] at h
  rw [map_sub, map_one]
  linear_combination h

theorem unit_wronskian {K : Type*} [Field K] (F Q : K[X])
    (t : K) (h : F*derivative Q-C t*derivative F*Q=1) :
    IsCoprime F (derivative F) ∧ IsCoprime Q (derivative Q) ∧ IsCoprime F Q := by
  refine ⟨⟨derivative Q,-(C t*Q),?_⟩,⟨-(C t*derivative F),F,?_⟩,
    ⟨derivative Q,-(C t*derivative F),?_⟩⟩ <;> linear_combination h

theorem moment_kernel {K : Type*} [Field K] (F Q A B f : K[X])
    (h : A*Q-B*F=1) (hd : F ∣ f*Q) : F ∣ f := by
  obtain ⟨t,ht⟩ := hd
  use A*t-f*B
  linear_combination -f*h+A*ht

theorem centered_uniqueness {K : Type*} [Field K] (p f g : K[X])
    (hd : p ∣ f-g) (hb : (f-g).natDegree < p.natDegree) : f=g := by
  by_contra hn
  have h := Polynomial.natDegree_le_of_dvd hd (sub_ne_zero.mpr hn)
  omega

theorem local_glue {K : Type*} [Field K] (F G P Q : K[X])
    (h : IsCoprime F G) : ∃ r : K[X], F ∣ r-P ∧ G ∣ r-Q := by
  obtain ⟨a,b,hr⟩ := h
  refine ⟨P*b*G+Q*a*F, ⟨a*(Q-P),?_⟩, ⟨b*(P-Q),?_⟩⟩
  · linear_combination P*hr
  · linear_combination Q*hr

theorem fixed_mark_uniqueness {K : Type*} [Field K] (P Q W : K[X])
    (h : P*W=Q) (hp : P ≠ 0) (X : K[X]) (hx : P*X=Q) : W=X := by
  exact mul_left_cancel₀ hp (h.trans hx.symm)

theorem critical_sum (N e S : ℚ) :
    N*e-S=e+((N-1)*e-S) := by ring

theorem quartic_count (D : ℤ) :
    16*D*(D-1)-4*3*D*(D-1)=4*D*(D-1) := by ring

theorem levels_two (d h e : ℚ) (he : 2*e-1=d*(2*h+1)) :
    4*e-2-2*(h+1/2)=(2*d-1)*(2*h+1) := by
  linear_combination 2*he

theorem exceptional_jet (c e : ℚ) (he : 1 ≤ e) (hc : c ≠ 0) :
    c*(-1+1/(2*e)) ≠ 0 := by
  apply mul_ne_zero hc
  have he' : 0 < e := by linarith
  intro h
  field_simp at h
  linarith

end LocalPolynomial

#print axioms smaller_mark
#print axioms sum_bound
#print axioms degree_ceiling
#print axioms pure_leading_degree
#print axioms product_obstruction
#print axioms next_integer
#print axioms mark_inheritance
#print axioms orbit_excludes_pole
#print axioms central_pole_bound
#print axioms escape_requires_ramification
#print axioms no_simple_escape
#print axioms no_puiseux_residue
#print axioms distinct_leading_roots
#print axioms action_difference
#print axioms residue_transport
#print axioms rotation_weight
#print axioms outer_weight
#print axioms marked_degree
#print axioms moving_root
#print axioms only_translation
#print axioms marker_uniqueness
#print axioms local_shear
#print axioms leading_tail
#print axioms pole_bill
#print axioms regroup
#print axioms high_deficit
#print axioms high_budget_impossible
#print axioms low_budget_impossible
#print axioms small_congruence
#print axioms nine_congruence
#print axioms low_count
#print axioms bounded_small_k
#print axioms prime_case_three
#print axioms one_level_rule
#print axioms unit_wronskian
#print axioms moment_kernel
#print axioms centered_uniqueness
#print axioms local_glue
#print axioms fixed_mark_uniqueness
#print axioms critical_sum
#print axioms quartic_count
#print axioms levels_two
#print axioms exceptional_jet

end Germs
