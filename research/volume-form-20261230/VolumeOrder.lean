import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace VolumeOrder

theorem wedge (u f b : ℤ) :
    (2*f*u+b)*0 - u^2*(-1) = u^2 := by ring

theorem mixedBase (a e s t : ℤ) (h : 0 = a*e-s)
    (total : t+s=(2*a+1)*e+1) : t=(a+1)*e+1 := by
  linarith

theorem mixedNode (a e k t A : ℤ) (h : t=(a+1)*e+1)
    (ord : -k=k*(a*e-t)+A) : A=k*e := by
  rw [h] at ord
  linear_combination -ord

theorem oddNode (a e k l r A : ℤ)
    (mult : k=2*l+r) (ord : -2*l=2*k*a*e-k*((2*a+1)*e+1)+A) :
    A=k*e+r := by
  linear_combination mult-ord

theorem oddTotal (a e : ℤ) :
    2*a*e+(e+1)=(2*a+1)*e+1 := by ring

theorem mixedTotal (a e : ℤ) :
    a*e+((a+1)*e+1)=(2*a+1)*e+1 := by ring

theorem positiveShare (k e r : ℤ) (hk : 0<k) (he : 0<e) (hr : 0≤r) :
    0<k*e+r := by
  have h := mul_pos hk he
  omega

#print axioms wedge
#print axioms mixedBase
#print axioms mixedNode
#print axioms oddNode
#print axioms oddTotal
#print axioms mixedTotal
#print axioms positiveShare

end VolumeOrder
