import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Basic.Real.Basic

namespace PrefixLevels

theorem short (d l m r : ℝ) (h : 0<r) (hd : d≤l) (hl : l≤m)
    (hm : m*r<1) : d*r<1 := by
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right (hd.trans hl) h.le) hm

theorem different (d e t : ℝ) (ht : 0<t) (hd : d*t<1)
    (he : 1≤e*t) : d<e := by
  by_contra! h
  exact (not_le_of_gt hd) (he.trans (mul_le_mul_of_nonneg_right h ht.le))

theorem nextDenominator (a b c : ℕ) (ha : 1≤a)
    (hc : b*a<c) : b<c := by
  have hh := Nat.mul_le_mul_left b ha
  simpa using lt_of_le_of_lt hh hc

theorem ratioStep (C h k a b : ℝ) (hk : 0<k) (hba : b<a) :
    (C+(h-k)*a)+k*b < C+h*a := by
  linarith [mul_pos hk (sub_pos.mpr hba)]

theorem chain (C R r : ℕ → ℝ) (n : ℕ)
    (h : ∀ i, i<n → C (i+1)=C i+(R i-R (i+1))*r i)
    (hp : ∀ i, i<n → 0<R (i+1))
    (hd : ∀ i, i<n → r (i+1)<r i) :
    ∀ i j, i<j → j≤n → C j+R j*r j < C i+R i*r i := by
  intro i j
  induction j with
  | zero => omega
  | succ j ih =>
    intro hij hj
    have t : j<n := hj
    have h1 : C (j+1)+R (j+1)*r (j+1) < C j+R j*r j := by
      rw [h j t]
      exact ratioStep _ _ _ _ _ (hp j t) (hd j t)
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hij) with he|he
    · subst i
      exact h1
    · exact h1.trans (ih he (Nat.le_of_lt t))

theorem diagonal (p q d c t delta : ℝ)
    (h : 2*delta+p*d-1=d*((p-1)*d*q-p*(d-1)+d*c+t)) :
    2*delta-1=(p*q-p-q+c)*d^2+d*t := by
  linear_combination h

theorem actualGap (p q d c t delta h : ℝ)
    (h1 : 2*delta-1=(p*q-p-q+c)*d^2+d*t)
    (h2 : d*t≤1-h) :
    2*delta+h-2 ≤ (p*q-p-q+c)*d^2 := by
  linarith

#print axioms short
#print axioms different
#print axioms nextDenominator
#print axioms ratioStep
#print axioms chain
#print axioms diagonal
#print axioms actualGap

end PrefixLevels
