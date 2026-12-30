import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace RootOrders

theorem division (k B R e m : ℤ) (he : e=(k-1)*B-2)
    (hm : 1≤m) (hR : B≤R) (hb : 1≤B) (hf : m*R≤e) :
    m+2≤k := by
  have hh := mul_le_mul_of_nonneg_left hR (show 0≤m by omega)
  by_contra hn
  have hk : k≤m+1 := by omega
  nlinarith

theorem middle (m B R e : ℤ) (hm : 1≤m) (hr : B≤R) (hb : 1≤B)
    (he : e=2*B-2) (ho : 2*B-2≤e-m*R) : False := by
  nlinarith

theorem poleTable (k m R : ℤ) (hk : k=4 ∨ k=5) (hm : 1≤m)
    (hr : 1≤R) (hp : m*R=k-3) :
    (k=4 ∧ m=1 ∧ R=1) ∨ (k=5 ∧ m=1 ∧ R=2) ∨
    (k=5 ∧ m=2 ∧ R=1) := by
  have hu : m≤2 := by
    have hu : k≤5 := by omega
    nlinarith
  rcases (show m=1 ∨ m=2 by omega) with hh|hh <;> subst m <;> omega

theorem layerCost (i j k r : ℤ) (h : i<j) : k*r-j<k*r-i := by omega

theorem highest (e k m h a : ℤ) (ha : a=e+(k-1)*m*h) :
    a+m*h=e+k*m*h := by linear_combination ha

theorem opposite (j u m h k d e : ℤ) (hk : 4≤k) (he : e=k-3)
    (h1 : d+j-2=e+k*m*h) (h2 : d+u-1≤m*h+1) (hj : j≤k*u) :
    (k-1)*d≤k+1 := by
  have hl := mul_le_mul_of_nonneg_left h2 (show 0≤k by omega)
  nlinarith

theorem contradiction (d k : ℤ) (hk : 4≤k) (hd : 2≤d)
    (ha : (k-1)*d≤k+1) : False := by nlinarith

theorem cubicCoordinate (q b : ℤ) (hq : 2≤q) (hb : 1≤b)
    (h : q*b≤3) : b=1 ∧ (q=2 ∨ q=3) := by
  have hu : b=1 := by
    by_contra hn
    have hc : 2≤b := by omega
    nlinarith
  subst b
  omega

#print axioms division
#print axioms middle
#print axioms poleTable
#print axioms layerCost
#print axioms highest
#print axioms opposite
#print axioms contradiction
#print axioms cubicCoordinate

end RootOrders
