import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum

open Finset

namespace ResidueOrders

variable {K : Type*} [Field K]

theorem valueComp {H P l b a : K} (hn : H ≠ 0)
    (h₁ : l^2 = b*H*P) (h₂ : l^3 = a*H) :
    b^3*H*P^3 = a^2 := by
  apply mul_left_cancel₀ (pow_ne_zero 2 hn)
  calc
    _ = (b*H*P)^3 := by ring
    _ = (a*H)^2 := by rw [← h₁, ← h₂]; ring
    _ = _ := by ring

theorem constTerm {d c : K} (hn : c ≠ 0) (hc : c*d^8 = 0) : d = 0 := by
  by_contra h
  exact mul_ne_zero hn (pow_ne_zero 8 h) hc

theorem nextGap {d c w : K} (hn : c ≠ 0) (hd : d ≠ 0) (hc : c*d^6*w = 0) :
    w = 0 := (mul_eq_zero.mp hc).resolve_left (mul_ne_zero hn (pow_ne_zero 6 hd))

theorem gapOrder (i : ℤ) (hz : 3-i = 0) : i=3 := by omega

theorem otherTerm {m l j d e s : ℤ} (hl : 0 ≤ l) (hj : 0 ≤ j)
    (hd : e ≤ d) (hs : s ≤ d) :
    l*e+(m-l-j)*d ≤ m*d-j*s := by
  nlinarith [mul_nonneg hl (sub_nonneg.mpr hd), mul_nonneg hj (sub_nonneg.mpr hs)]

theorem residueEstimate {ι : Type*} (I : Finset ι)
    (m l j d e : ι → ℤ) (s a b N : ℤ)
    (hl : ∀ i ∈ I, 0 ≤ l i) (hj : ∀ i ∈ I, 0 ≤ j i)
    (hd : ∀ i ∈ I, e i ≤ d i) (hs : ∀ i ∈ I, s ≤ d i)
    (height : N = a*s + ∑ i ∈ I, m i*d i)
    (order : (∑ i ∈ I, j i) = b-a-1) :
    -N + b*s + ∑ i ∈ I, (l i*e i + (m i-l i-j i)*d i) ≤ s := by
  have aux : (∑ i ∈ I, (l i*e i + (m i-l i-j i)*d i)) ≤
      ∑ i ∈ I, (m i*d i - j i*s) :=
    sum_le_sum (fun i hi => otherTerm (hl i hi) (hj i hi) (hd i hi) (hs i hi))
  rw [sum_sub_distrib, ← sum_mul, order] at aux
  rw [height]
  linarith

theorem strictTerm {j d s : ℤ} (hj : 0 < j) (hd : s < d) :
    j*s < j*d := mul_lt_mul_of_pos_left hd hj

theorem integralPole {u h m : ℤ} (hm : 0 < m) (e : u*m ≤ h) (hk : h < m) :
    u ≤ 0 := by
  by_contra! h
  have := mul_le_mul_of_nonneg_right (show 1 ≤ u by omega) hm.le
  nlinarith

theorem indexMultiple (k l : ℤ) : 1-(l*k+1) = -l*k := by ring

theorem poleBudget {e a : ℤ} (ha : a ≤ 1) :
    max 0 (2*e-2+a) ≤ max 0 (2*e-1) := by omega

theorem lowCriterion {k R D T m : ℤ} (r : R = k*D+T)
    (h : R ≤ 2*D+2+m) : (k-2)*D + T ≤ 2+m := by
  linarith

theorem smallLoss {k D T : ℤ} (hk : 4 ≤ k) (ht : 1 ≤ T)
    (h : (k-2)*D+T ≤ 2) : D ≤ 0 := by
  by_contra! hn
  nlinarith [show 1 ≤ D by omega]

#print axioms valueComp
#print axioms constTerm
#print axioms nextGap
#print axioms gapOrder
#print axioms otherTerm
#print axioms residueEstimate
#print axioms strictTerm
#print axioms integralPole
#print axioms indexMultiple
#print axioms poleBudget
#print axioms lowCriterion
#print axioms smallLoss

end ResidueOrders
