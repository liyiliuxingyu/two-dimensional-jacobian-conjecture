import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace PolarPairs

variable {μ e f n N b z d a h g c l w y r : ℤ}
theorem polarInfinity (u v : ℤ)
    (hr : u=v+(n-1)+e) (hx : μ+u=0) (hf : l+v=0) :
    μ=l-(n-1)-e := by omega

theorem fibreLength (hi : l=2*d+n+2*g-2+h)
    (ht : μ=l-(n-1)-e) :
    μ=2*d+2*g+h-1-e := by omega

theorem localFormula (hi : l=2*d+a-b) (hm : μ=l-(a-1)) :
    μ=2*d-b+1 := by omega

theorem branchCount (hb : 1≤b) (hd : b*(b-1)≤2*d)
    (he : μ=2*d-b+1) : d≤μ := by
  by_cases h : b=1
  · rw [h] at hd
    norm_num at hd
    omega
  have hp := mul_nonneg (show 0≤b-2 by omega) (show 0≤b-1 by omega)
  linarith

theorem equalPoint (hb : 1≤b) (hd : b*(b-1)≤2*d)
    (he : d=2*d-b+1) : (b=1 ∧ d=0) ∨ (b=2 ∧ d=1) := by
  have hh : b≤2 := by
    by_contra hm
    have := mul_pos (show 0<b-2 by omega) (show 0<b-1 by omega)
    linarith
  omega

theorem exactPair (h0 : d≤a) (h1 : z≤c) (hrest : a+c≤μ)
    (hμ : μ=2*d-e) (hν : μ=2*z-f) (he : 0≤e) (hf : 0≤f) :
    d=z ∧ a=d ∧ c=z ∧ μ=a+c ∧ e=0 ∧ f=0 := by omega

theorem noThird (hd : 0<d) (hμ : μ=2*d) (hc : μ=2*g+h-1) :
    ¬(g=0 ∧ h=1) := by omega

theorem noShared {α : Type*} (s : Finset α) (A D : α → ℤ)
    (x : α) (hx : x ∈ s) (ha : ∀ i ∈ s, D i≤A i)
    (he : ∑ i ∈ s, A i = ∑ i ∈ s, D i) : D x=A x := by
  by_contra ne
  have h := sum_lt_sum ha ⟨x,hx,lt_of_le_of_ne (ha x hx) ne⟩
  omega

theorem distinctPreimages (t u : ℤ)
    (hl : l-t+(l-u)≤l-1) : l+1≤t+u := by omega

theorem difference (hs : 2*a≤N) (hr : 2*b≤N) (ht : N=1+a+b) :
    -1≤a-b ∧ a-b≤1 := by omega

theorem halfOrLess (h : N=1+a+b) (he : 2*a≤N) (hge : b≤a) :
    (a=b ∧ N-2*a=1) ∨ (a=b+1 ∧ N-2*a=0) := by omega

#print axioms polarInfinity
#print axioms fibreLength
#print axioms localFormula
#print axioms branchCount
#print axioms equalPoint
#print axioms exactPair
#print axioms noThird
#print axioms noShared
#print axioms distinctPreimages
#print axioms difference
#print axioms halfOrLess

end PolarPairs
