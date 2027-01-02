import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace BranchCost

theorem bothEnds (x y u v m w : ℤ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hu : m ≤ u) (hv : m ≤ v) (hm : 0 ≤ m) (hw : w ≤ x+y) :
    m*w ≤ u*x+v*y := by
  nlinarith [mul_le_mul_of_nonneg_right hu hx,
    mul_le_mul_of_nonneg_right hv hy, mul_le_mul_of_nonneg_left hw hm]

theorem threshold (a v d : ℤ) (hv : 0≤v) :
    min (a*(v-d)) ((v-a)*d) = (v-a)*d-v*max (d-a) 0 := by
  by_cases h : d≤a
  · rw [max_eq_right (by omega : d-a≤0)]
    rw [min_eq_right (by nlinarith : (v-a)*d≤a*(v-d))]
    ring
  · rw [max_eq_left (by omega : 0≤d-a)]
    rw [min_eq_left (by nlinarith : a*(v-d)≤(v-a)*d)]
    ring

theorem split (j d u a b c L : ℤ)
    (hc : c=d*u+a-b) (hl : L=j*(d*u+a)-u*c) :
    L=d*u*(j-u)+(j-u)*a+u*b := by
  linear_combination hl - u*hc

theorem away (j u : ℤ) (hj : 5≤j) (hu : 2≤u) (hh : u≤j-2) :
    j < u*(j-u) := by
  nlinarith [mul_nonneg (show 0≤u-2 by omega) (show 0≤j-u-2 by omega)]

theorem weightedBound (B r j L v I D N : ℤ) (hL : 0≤L) (h : r*j≤B)
    (hw : B*L≤D) (hb : D-r*(v-I)≤N) : r*(j*L-v+I)≤N := by
  nlinarith [mul_le_mul_of_nonneg_right h hL]

theorem uniqueRoot (r I N C : ℤ) (hi : 0<I) (hr : 0≤r)
    (hc : I≤C) (h : r*C≤N) (hb : N≤2*(I-1)) : r≤1 := by
  by_contra hbad
  have : 2≤r := by omega
  nlinarith

theorem noRoot (r I N C : ℤ) (hi : 2≤I) (hr : 0≤r)
    (hc : 2*(I-1)<C) (h : r*C≤N) (hb : N≤2*(I-1)) : r=0 := by
  by_contra hbad
  have : 1≤r := by omega
  nlinarith

theorem splitIndex (e f g k : ℤ) (he : 1≤e) (hf : 1≤f)
    (hg : 1≤g) (hk : 1≤k) (h : e*f+g*k≤2) :
    e=1 ∧ f=1 ∧ g=1 ∧ k=1 := by
  have h1 : 0 ≤ (e-1)*(f-1) := mul_nonneg (by omega) (by omega)
  have h2 : 0 ≤ (g-1)*(k-1) := mul_nonneg (by omega) (by omega)
  have h3 : e+f+g+k≤4 := by nlinarith
  omega

theorem poleOrder (h I a b : ℤ) (hh : 0<h) (hb : 0≤b)
    (eq : I*a=h*b+h+1) : h+1≤I*a := by nlinarith

#print axioms bothEnds
#print axioms threshold
#print axioms split
#print axioms away
#print axioms weightedBound
#print axioms uniqueRoot
#print axioms noRoot
#print axioms splitIndex
#print axioms poleOrder

end BranchCost
