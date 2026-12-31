import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

open Polynomial
noncomputable section
namespace RankWindow
variable {K : Type*} [Field K]

def theta (f : K[X]) := X * derivative f

theorem coeffTheta (f : K[X]) (n : ℕ) : (theta f).coeff n = f.coeff n * (n:K) := by
  cases n with
  | zero => rw [theta,coeff_X_mul_zero,Nat.cast_zero,mul_zero]
  | succ m => rw [theta,coeff_X_mul,coeff_derivative,Nat.cast_succ]

theorem bound (f : K[X]) (n : ℕ) (h : ∀ m : ℕ, n<m → f.coeff m=0) :
    f.natDegree ≤ n := by
  by_contra! hh
  have e := h f.natDegree hh
  rw [coeff_natDegree, leadingCoeff_eq_zero] at e
  rw [e,natDegree_zero] at hh
  omega

theorem boundTheta (f : K[X]) : (theta f).natDegree ≤ f.natDegree := by
  apply bound
  intro m hm
  rw [coeffTheta,coeff_eq_zero_of_natDegree_lt hm,zero_mul]

theorem coeffProduct (f g : K[X]) (m n : ℕ)
    (hf : f.natDegree ≤ m) (hg : g.natDegree ≤ n) :
    (f*g).coeff (m+n)=f.coeff m * g.coeff n := by
  have h : (f*g).natDegree ≤ f.natDegree + g.natDegree := natDegree_mul_le
  rcases hf.eq_or_lt with hf|hf
  · rcases hg.eq_or_lt with hg|hg
    · rw [← hf,← hg,coeff_mul_degree_add_degree,coeff_natDegree,coeff_natDegree]
    · rw [coeff_eq_zero_of_natDegree_lt (show (f*g).natDegree < m+n by omega),
        coeff_eq_zero_of_natDegree_lt hg,mul_zero]
  · rw [coeff_eq_zero_of_natDegree_lt (show (f*g).natDegree < m+n by omega),
      coeff_eq_zero_of_natDegree_lt hf,zero_mul]

def phi (a z : K[X]) := 2*(a*theta z)-(a*z+3*(theta a*z))

theorem phiDegreeLe (a z : K[X]) : (phi a z).natDegree ≤ a.natDegree+z.natDegree := by
  apply bound
  intro m hm
  have h : (a*theta z).natDegree ≤ a.natDegree+z.natDegree :=
    le_trans natDegree_mul_le (Nat.add_le_add_left (boundTheta z) _)
  have i : (theta a*z).natDegree ≤ a.natDegree+z.natDegree :=
    le_trans natDegree_mul_le (Nat.add_le_add_right (boundTheta a) _)
  rw [phi,coeff_sub,coeff_add,coeff_ofNat_mul,coeff_ofNat_mul,
    coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt h hm),
    coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt i hm),
    coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt natDegree_mul_le hm)]
  ring

theorem phiCoeff (a z : K[X]) :
    (phi a z).coeff (a.natDegree+z.natDegree)=
    a.leadingCoeff*z.leadingCoeff*(2*(z.natDegree:K)-(1+3*(a.natDegree:K))) := by
  rw [phi,coeff_sub,coeff_add,coeff_ofNat_mul,coeff_ofNat_mul,
    coeffProduct a (theta z) _ _ le_rfl (boundTheta z),
    coeffProduct (theta a) z _ _ (boundTheta a) le_rfl,coeff_mul_degree_add_degree,
    coeffTheta,coeffTheta,coeff_natDegree,coeff_natDegree]
  ring

theorem phiDegree [CharZero K] (a z : K[X]) (ha : a≠0) (hz : z≠0)
    (he : 2*z.natDegree≠1+3*a.natDegree) :
    (phi a z).natDegree=a.natDegree+z.natDegree := by
  refine le_antisymm (phiDegreeLe a z) (le_natDegree_of_ne_zero ?_)
  rw [phiCoeff]
  apply mul_ne_zero (mul_ne_zero (leadingCoeff_ne_zero.mpr ha) (leadingCoeff_ne_zero.mpr hz))
  have he' := (Nat.cast_injective (R:=K)).ne he
  push_cast at he'
  exact sub_ne_zero.mpr he'

theorem removeH (a H z : K[X]) (hH : H≠0) (hw : phi a H= -1) :
    ∃ u : K[X], u.coeff H.natDegree=0 ∧ derivative (phi a u)=derivative (phi a z) := by
  let b := z.coeff H.natDegree / H.leadingCoeff
  refine ⟨z-C b*H,?_,?_⟩
  · rw [coeff_sub,coeff_C_mul,coeff_natDegree]
    exact sub_eq_zero.mpr (div_mul_cancel₀ _ (leadingCoeff_ne_zero.mpr hH)).symm
  · have hh : phi a (z-C b*H) = phi a z-C b*phi a H := by
      unfold phi theta
      rw [map_sub,derivative_C_mul]
      ring
    rw [hh,hw,mul_neg_one,sub_neg_eq_add,map_add,derivative_C,add_zero]

theorem imageDegree [CharZero K] (a H : K[X]) (j i : ℕ) (hj : 1≤j)
    (ha : a.natDegree=2*j-1) (hh : H.natDegree=3*j-1) (hw : phi a H= -1) :
    (∃ z : K[X], derivative (phi a z)≠0 ∧ (derivative (phi a z)).natDegree=i)
      ↔ 2*j-2≤i ∧ i≠5*j-3 := by
  have ha0 : a≠0 := by intro e; rw [e,natDegree_zero] at ha; omega
  have hh0 : H≠0 := by intro e; rw [e,natDegree_zero] at hh; omega
  constructor
  · rintro ⟨z,hz,hi⟩
    obtain ⟨u,hu,hd⟩ := removeH a H z hh0 hw
    have h0 : u≠0 := by
      intro e
      apply hz
      rw [← hd,e]
      simp [phi,theta]
    have he : u.natDegree≠H.natDegree := by
      intro e
      rw [← e,coeff_natDegree] at hu
      exact (leadingCoeff_ne_zero.mpr h0) hu
    rw [← hd,natDegree_derivative,phiDegree a u ha0 h0 (by omega)] at hi
    omega
  · rintro ⟨h1,h2⟩
    let d := i-(2*j-2)
    let u : K[X] := X^d
    have hu : u.natDegree=d := natDegree_X_pow _
    have h0 : u≠0 := pow_ne_zero _ X_ne_zero
    have he := phiDegree a u ha0 h0 (by omega)
    refine ⟨u,?_,?_⟩
    · rw [Ne,derivative_eq_zero]; omega
    · rw [natDegree_derivative]; omega

theorem onlyH [CharZero K] (a H z : K[X]) (j : ℕ) (hj : 1≤j)
    (ha : a.natDegree=2*j-1) (hh : H.natDegree=3*j-1) (hw : phi a H= -1) :
    derivative (phi a z)=0 ↔ ∃ b : K, z=C b*H := by
  have ha0 : a≠0 := by intro e; rw [e,natDegree_zero] at ha; omega
  have hh0 : H≠0 := by intro e; rw [e,natDegree_zero] at hh; omega
  have hm (b : K) : phi a (C b*H)= -C b := by
    have eq : phi a (C b*H)=C b*phi a H := by
      unfold phi theta
      rw [derivative_C_mul]
      ring
    rw [eq,hw,mul_neg_one]
  constructor
  · intro h
    let b := z.coeff H.natDegree / H.leadingCoeff
    let u := z-C b*H
    refine ⟨b,sub_eq_zero.mp (show u=0 from ?_)⟩
    by_contra h0
    have hc : u.coeff H.natDegree=0 := by
      rw [show u=z-C b*H from rfl,coeff_sub,coeff_C_mul,coeff_natDegree]
      exact sub_eq_zero.mpr (div_mul_cancel₀ _ (leadingCoeff_ne_zero.mpr hh0)).symm
    have he : u.natDegree≠H.natDegree := by
      intro e
      rw [← e,coeff_natDegree] at hc
      exact (leadingCoeff_ne_zero.mpr h0) hc
    have hd : phi a u=phi a z-phi a (C b*H) := by
      unfold u phi theta
      rw [map_sub]
      ring
    have hi := phiDegree a u ha0 h0 (by omega)
    have hl : derivative (phi a u)=0 := by
      rw [hd,hm,map_sub,h,map_neg,derivative_C,neg_zero,sub_zero]
    rw [derivative_eq_zero] at hl
    omega
  · rintro ⟨b,rfl⟩
    rw [hm,map_neg,derivative_C,neg_zero]

theorem primitive [CharZero K] (f : K[X]) : ∃ g : K[X], derivative g = f := by
  induction f using Polynomial.induction_on' with
  | add a b ha hb =>
    obtain ⟨u, hu⟩ := ha
    obtain ⟨v, hv⟩ := hb
    exact ⟨u+v, by rw [map_add, hu, hv]⟩
  | monomial n a =>
    refine ⟨C (a / ((n+1 : ℕ) : K)) * X^(n+1), ?_⟩
    have hn : ((n+1 : ℕ) : K) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _)
    rw [derivative_C_mul_X_pow, div_mul_cancel₀ _ hn, Nat.add_sub_cancel, C_mul_X_pow_eq_monomial]


def row (a H k q : K[X]) :=
  derivative (X*a)*k-2*(X*a)*derivative k+X*H*q

theorem tie (a H k G : K[X]) (hw : phi a H= -1) :
    phi a (2*a*k-H*G) = G-2*a*row a H k (derivative G) := by
  unfold row phi theta
  unfold phi theta at hw
  simp only [map_sub,derivative_mul,derivative_X,derivative_ofNat]
  linear_combination -G*hw

theorem rowCriterion [CharZero K] (a H q : K[X]) (ha : a≠0) (hw : phi a H= -1) :
    (∃ k : K[X], row a H k q=0) ↔ ∃ z : K[X], derivative (phi a z)=q := by
  constructor
  · rintro ⟨k,hk⟩
    obtain ⟨G,hG⟩ := primitive q
    refine ⟨2*a*k-H*G,?_⟩
    rw [tie a H k G hw,hG,hk,mul_zero,sub_zero,hG]
  · rintro ⟨z,rfl⟩
    let k := X*(H*derivative z-derivative H*z)
    have h : 2*a*k-H*phi a z=z := by
      unfold k phi theta
      unfold phi theta at hw
      linear_combination -z*hw
    have e := tie a H k (phi a z) hw
    rw [h] at e
    refine ⟨k,?_⟩
    apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (2:K[X]) ≠ 0) ha)
    linear_combination e

theorem degreesOfRelations [CharZero K] (a H : K[X]) (j i : ℕ) (hj : 1≤j)
    (ha : a.natDegree=2*j-1) (hh : H.natDegree=3*j-1) (hw : phi a H= -1) :
    (∃ q k : K[X], q≠0 ∧ q.natDegree=i ∧ row a H k q=0) ↔
      2*j-2≤i ∧ i≠5*j-3 := by
  have ha0 : a≠0 := by intro e; rw [e,natDegree_zero] at ha; omega
  rw [← imageDegree a H j i hj ha hh hw]
  constructor
  · rintro ⟨q,k,h0,hi,h⟩
    obtain ⟨z,hz⟩ := (rowCriterion a H q ha0 hw).mp ⟨k,h⟩
    exact ⟨z,hz.symm ▸ h0,by rw [hz,hi]⟩
  · rintro ⟨z,h0,hi⟩
    obtain ⟨k,h⟩ := (rowCriterion a H _ ha0 hw).mpr ⟨z,rfl⟩
    exact ⟨_,k,h0,hi,h⟩

theorem boundedRelations [CharZero K] (a H : K[X]) (j i m : ℕ) (hj : 1≤j)
    (ha : a.natDegree=2*j-1) (hh : H.natDegree=3*j-1) (hw : phi a H= -1)
    (hm : j+1+i≤m) :
    (∃ q k : K[X], q≠0 ∧ q.natDegree=i ∧ row a H k q=0 ∧ k.natDegree≤m) ↔
      2*j-2≤i ∧ i≠5*j-3 := by
  constructor
  · rintro ⟨q,k,h0,hi,h,_⟩
    exact (degreesOfRelations a H j i hj ha hh hw).mp ⟨q,k,h0,hi,h⟩
  · rintro ⟨h1,h2⟩
    have ha0 : a≠0 := by intro e; rw [e,natDegree_zero] at ha; omega
    let d := i-(2*j-2)
    let z : K[X] := X^d
    have hz : z.natDegree=d := natDegree_X_pow _
    have h0 : z≠0 := pow_ne_zero _ X_ne_zero
    have he := phiDegree a z ha0 h0 (by omega)
    let k := H*theta z-theta H*z
    refine ⟨derivative (phi a z),k,?_,?_,?_,?_⟩
    · rw [Ne,derivative_eq_zero]; omega
    · rw [natDegree_derivative]; omega
    · have h : 2*a*k-H*phi a z=z := by
        unfold k phi theta
        unfold phi theta at hw
        linear_combination -z*hw
      have e := tie a H k (phi a z) hw
      rw [h] at e
      apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (2:K[X]) ≠ 0) ha0)
      linear_combination e
    · have hi : H.natDegree+z.natDegree ≤ m := by omega
      exact le_trans (natDegree_sub_le _ _) (max_le
        (le_trans natDegree_mul_le (le_trans (Nat.add_le_add_left (boundTheta z) _) hi))
        (le_trans natDegree_mul_le (le_trans (Nat.add_le_add_right (boundTheta H) _) hi)))

theorem rootIdentity (u α c x y : K)
    (h1 : x+y=4*(α*u^2-1)) (h2 : x*y=16*α*c-2*α*u^2*(y-x)) :
    (y-x)*((y-x)-8*α*u^2)=16*((α*u^2-1)^2-4*α*c) := by
  linear_combination (x+y+4*(α*u^2-1))*h1-4*h2

theorem extraOption [CharZero K] (u α c x y : K)
    (h1 : x+y=4*(α*u^2-1)) (h2 : x*y=16*α*c-2*α*u^2*(y-x)) :
    (α*u^2-1)^2=4*α*c ↔ y=x ∨ y-x=8*α*u^2 := by
  have e := rootIdentity u α c x y h1 h2
  rw [← sub_eq_zero,← mul_eq_zero_iff_left (show (16:K)≠0 by norm_num),← e,
    mul_eq_zero,sub_eq_zero,sub_eq_zero]

#print axioms coeffTheta
#print axioms bound
#print axioms boundTheta
#print axioms coeffProduct
#print axioms phiDegreeLe
#print axioms phiCoeff
#print axioms phiDegree
#print axioms removeH
#print axioms imageDegree
#print axioms onlyH
#print axioms primitive
#print axioms tie
#print axioms rowCriterion
#print axioms degreesOfRelations
#print axioms boundedRelations
#print axioms rootIdentity
#print axioms extraOption

end RankWindow
