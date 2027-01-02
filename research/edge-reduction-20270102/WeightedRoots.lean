import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum

import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
open Finset Matrix

namespace WeightedRoots

variable {K : Type*} [Field K] {n : ℕ}

theorem groupedZero (z w : Fin n → K) (hz : Function.Injective z)
    (hn : ∀ i, z i ≠ 0)
    (hm : ∀ i : Fin n, ∑ j, w j * z j ^ (i.val+1) = 0) :
    w = 0 := by
  let v := fun j => w j * z j
  have h : v = 0 := by
    apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero hz
    intro i
    convert hm i using 1
    apply sum_congr rfl
    intro j _
    dsimp [v]
    rw [pow_succ]
    ring
  funext i
  have hi : w i * z i = 0 := congrFun h i
  exact (mul_eq_zero.mp hi).resolve_right (hn i)

theorem wrongCollision (z w : Fin (n+1) → K) (hz : Function.Injective z)
    (hn : ∀ i, z i ≠ 0) (hw : ∀ i, w i ≠ 0) :
    ¬ ∀ i : Fin (n+1), ∑ j, w j * z j ^ (i.val+1) = 0 := by
  intro h
  exact hw 0 (congrFun (groupedZero z w hz hn h) 0)

theorem momentDet (z c d : Fin n → K) :
    (Matrix.of (fun i j => d i * (c j * z j ^ i.val))).det =
      (∏ i, d i) * ((∏ j, c j) * (vandermonde z).det) := by
  let V := (vandermonde z)ᵀ
  let W := Matrix.of (fun i j => c j * V i j)
  have hW : W.det = (∏ j, c j) * (vandermonde z).det := by
    rw [show W.det = _ from det_mul_row c V]
    simp [V]
  have hg := det_mul_column d W
  rw [hW] at hg
  simpa [W,V,vandermonde_apply] using hg

theorem tangentInvertible (z c d : Fin n → K) (hz : Function.Injective z)
    (hc : ∀ j, c j ≠ 0) (hd : ∀ i, d i ≠ 0) :
    (Matrix.of (fun i j => d i * (c j * z j ^ i.val))).det ≠ 0 := by
  rw [momentDet]
  exact mul_ne_zero (prod_ne_zero_iff.mpr fun i _ => hd i)
    (mul_ne_zero (prod_ne_zero_iff.mpr fun i _ => hc i)
      (det_vandermonde_ne_zero_iff.mpr hz))

theorem separate (M : Matrix (Fin n) (Fin n) K) (hm : M.det ≠ 0)
    (v w : Fin n → K) (h : M.mulVec v = M.mulVec w) : v=w := by
  have hM := (Matrix.isUnit_iff_isUnit_det M).mpr (isUnit_iff_ne_zero.mpr hm)
  exact Matrix.mulVec_injective_iff_isUnit.mpr hM h

theorem weightParameters (k a m b u v : ℤ)
    (hm : m=3*k-1) (hb : b=m-3)
    (hu : u=k+a*m) (hv : v=k-1+a*b) :
    v*m-u*b=1 ∧ m+b=6*k-5 ∧ u+v=2*k-1+a*(m+b) := by
  subst u v b m
  constructor
  · ring
  constructor <;> ring

theorem inverseCount (u v m b i j : ℤ)
    (unit : v*m-u*b=1) (h : v*i=u*j) :
    i=u*(m*j-b*i) ∧ j=v*(m*j-b*i) := by
  constructor
  · linear_combination m*h-i*unit
  · linear_combination b*h-j*unit

theorem noSubsum (u v m b i j : ℤ)
    (unit : v*m-u*b=1) (hu : m<u) (hi : 0 ≤ i) (hmi : i ≤ m)
    (h : v*i=u*j) : i=0 ∧ j=0 := by
  obtain ⟨e,f⟩ := inverseCount u v m b i j unit h
  have h0 : m*j-b*i=0 := by
    by_contra hn
    rcases lt_or_gt_of_ne hn with hneg | hpos
    · have hmul := mul_neg_of_pos_of_neg (by omega : 0<u) hneg
      omega
    · have hmul : u*1 ≤ u*(m*j-b*i) :=
        mul_le_mul_of_nonneg_left (by omega) (by omega)
      omega
  rw [h0,mul_zero] at e f
  exact ⟨e,f⟩

theorem determinantPower (z : K) (m b : ℕ) (hm : z^m=1) (hb : z^b=1)
    (j : ℕ) (h : j*m=1+(j+1)*b) : z=1 := by
  have he : z^(j*m)=1 := by rw [Nat.mul_comm,pow_mul,hm,one_pow]
  rw [h,pow_add,Nat.mul_comm (j+1),pow_mul,hb,one_pow,pow_one,mul_one] at he
  exact he

theorem freeScale (z : K) (k : ℕ) (hk : 3≤k)
    (hm : z^(3*k-1)=1) (hb : z^(3*k-4)=1) : z=1 := by
  exact determinantPower z _ _ hm hb (k-1) (by
    have h1 : 3*k-1=3*k-4+3 := by omega
    rw [h1,Nat.mul_add,Nat.add_mul,one_mul]
    omega)

theorem mod29Check : ∀ i : Fin 9, ∀ j : Fin 6, (i.val+j.val>0) →
    (7*i.val+29*3-11*j.val)%29 ≠ 0 := by decide +kernel

theorem hilbertTotal : 9*10*11*12 = 495*(1*2*3*4) := by decide

#print axioms groupedZero
#print axioms wrongCollision
#print axioms momentDet
#print axioms tangentInvertible
#print axioms separate
#print axioms weightParameters
#print axioms inverseCount
#print axioms noSubsum
#print axioms determinantPower
#print axioms freeScale
#print axioms mod29Check
#print axioms hilbertTotal

end WeightedRoots
