import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace HigherMoment

theorem momentSplit {R : Type*} [CommRing R] (s U y : R) :
    s^4*(2*s*U+1)^2 =
    (4*s^4*U^2+4*s^3*U+4*s^2*y*U^2)*(s^2-y)+s^2*(s+2*y*U)^2 := by ring

theorem removeSquare {R : Type*} [CommRing R] (s U y L : R) :
    L*(2*s*U+1)^2-4*L*U^2*(s^2-y)=L*(1+4*U*(s+y*U)) := by ring

theorem diagonal {R : Type*} [CommRing R] (q i c : R) :
    4*(i*(q-1)+q*(i-c)-2*q*(q-1)*c)=4*(2*q-1)*(i-q*c) := by ring

theorem constantBound (m q r : ℕ) (hm : q<m) (hq : 2≤q)
    (hh : m*r<2*q) (hc : 2*q≤q+1+r) : q=2 ∧ m=3 := by
  have hu : r≤1 := by
    by_contra! h
    have ht := Nat.mul_le_mul_left m (show 2≤r by omega)
    omega
  have hi := Nat.mul_le_mul_left m (show 1≤r by omega)
  omega

theorem derivativeStep {R : Type*} [CommRing R] (a b S T Sd P ad : R)
    (hs : a+b=S) (hp : a*b=P)
    (hd : 2*ad=2*T*a+Sd-T*S) :
    2*(ad+a^2)=2*(S+T)*a+Sd-T*S-2*P := by
  linear_combination hd + 2*a*hs - 2*hp

theorem twoSolutions {R : Type*} [CommRing R] (a b ad bd H J : R)
    (ha : ad + a^2=H*a+J) (hb : bd+b^2=H*b+J) :
    ad-bd=(a-b)*(H-a-b) := by
  linear_combination ha-hb

theorem integerResidue (m d h k : ℤ) (hq : h<d) (hm : d<m) :
    (m-h)*k ≠ -(m-h)-(m-d) := by
  intro he
  by_cases hk : k≤ -2
  · nlinarith
  · have hh : -1≤k := by omega
    nlinarith

theorem floorWindow (m q h : ℕ) (hh : 0<h) (hn : (m-2)/h<q+2) :
    m≤(q+2)*h+1 := by
  have := (Nat.div_lt_iff_lt_mul hh).mp hn
  omega

theorem shortWindow (m q h : ℕ) (hh : 0<h) (hm : m<2*q) (hl : q*h<m)
    (hu : m≤(q+2)*h+1) : h=1 ∧ m≤q+3 := by
  have h1 : h=1 := by
    by_contra! hn
    have := Nat.mul_le_mul_left q (show 2≤h by omega)
    omega
  rw [h1,mul_one] at hu
  exact ⟨h1,hu⟩

#print axioms momentSplit
#print axioms removeSquare
#print axioms diagonal
#print axioms constantBound
#print axioms derivativeStep
#print axioms twoSolutions
#print axioms integerResidue
#print axioms floorWindow
#print axioms shortWindow

end HigherMoment
