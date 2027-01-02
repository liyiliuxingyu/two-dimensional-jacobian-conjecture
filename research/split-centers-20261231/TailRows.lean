import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace TailRows

theorem highThree (j z s t : ℤ) (hj : 2 ∣ j) (hs : s=j+z)
    (ht : 2*t=4*z+2-j) (hd : 3 ∣ t) (he : 3 ∣ s)
    (hh : 2*z < j) (hb : 5*j ≤ 12*z+10) :
    j % 6=4 ∧ z % 3=2 ∧ 2*z+6 ≤ j ∧ 11 ≤ z ∧
    2*s < 9*z ∧ t ≤ z-2 ∧ 4*z < 5*j-2 := by
  omega

theorem highBound (j z s l D : ℤ) (hj : 2*z+6 ≤ j) (hs : s=j+z)
    (ht : 6*l=4*z+2-j)
    (he : 6*D=5*j-2) (hu : D ≤ 2*z) :
    14 ≤ z ∧ 4 ≤ l ∧ 9*l < s ∧ s < 15*l ∧
    3-12*s < 4*(1-3*z)-3 := by
  omega

theorem missingRow (l g : ℤ) (hl : l < g) (hg : g ≤ 2*l) :
    2*l < l+g ∧ l+g ≤ 3*l ∧ g-1 < 2*l := by
  omega

theorem largeGroup (z s l D a h : ℤ) (hs : s=12*l)
    (ht : 5*z+2=s+6*l) (he : 3*(D+l)=2*s)
    (hh : h=4*a+1) (hb : h ≤ 2*z-D) :
    D=7*l ∧ 5*h ≤ l-4 ∧ 4*(5*a+2) ≤ l-1 := by
  omega

theorem oddFour (j z l s : ℤ) (hl : 3 ≤ l) (hs : s=j+z)
    (ht : 8*l=4*z+2-j) (hj : z < j)
    (hz : z%2=1) (hb : 5*j ≤ 12*z+10) :
    7 ≤ z ∧ l < z ∧ 2*z < s ∧ s < 4*z ∧
    s < 5*j-2 ∧ 4*z < 5*j-2 ∧ 4*l < s := by
  omega

theorem smallHalf (s k z h : ℤ) (hs : 2*z < s)
    (hz : 1 ≤ z) (hh : h < 2*z) (hk : 1 ≤ k) :
    -6*s-4*z-1 < 4*(k-z-h)-3 ∧
    (2*h < 2*k+s-1 → -2*s-4*z-1 < 4*(k-z-h)-3) ∧
    (2*k+s-1 ≤ 2*h → 4*(k-z-h)-1 < -2*s) := by
  omega

theorem eliminateHalf (s k z q : ℤ) (hs : s%2=1) (hz : 1 ≤ z)
    (hk : k < z) (hq : q ≤ k) :
    (2*z-s < 2*q → -2*s < 4*(q-z)-1 ∧ 4*(q-z)-1 < 0) ∧
    (2*q ≤ 2*z-s → 4*(q-2*z)-2 < -2*s) ∧
    (-2*s)%4=2 := by
  omega

theorem twoSlots (s z l d : ℤ) (hr : 2*z < s) (hu : s < 4*z)
    (hl : l < z) (hd : 2*d=s-4*z-1) :
    d < 0 ∧ max (4*(l-3*z)-5) (2*s+3-20*s)+1 < 4*(d-z) ∧
    -2*s < 4*d ∧ -2*s-4*z < 4*(d-z) := by
  omega

theorem conflict (s d : ℤ) (hs : s%2=1) (q B : ℚ)
    (hb : B ≠ 0) (he : q+B=0) (hf : s*B-2*d*q=0) : False := by
  have hn : (s:ℚ)+2*d ≠ 0 := by
    exact_mod_cast (show s+2*d ≠ 0 by omega)
  apply mul_ne_zero hn hb
  linear_combination hf + 2 * (d:ℚ) * he

#print axioms highThree
#print axioms highBound
#print axioms missingRow
#print axioms largeGroup
#print axioms oddFour
#print axioms smallHalf
#print axioms eliminateHalf
#print axioms twoSlots
#print axioms conflict

end TailRows
