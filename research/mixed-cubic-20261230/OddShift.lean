import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace OddShift

theorem product (v h l : ℤ) (he : 3*h+1=v*(3*l-2)) : v%3=1 := by
  have ho : 3*h+1=3*(v*l)-2*v := by rw [he]; ring
  omega

theorem shift (h l d : ℤ) (he : 3*h+1=(3*d+1)*(3*l-2)) :
    h-l=d*(3*l-2)-1 := by
  apply mul_left_cancel₀ (show (3:ℤ) ≠ 0 by omega)
  linear_combination he

theorem congruence (y h l d : ℤ) (he : y=d*(3*l-2)-1)
    (ha : h=y+l) (hh : h%3=1) (hy : y%3=1) :
    l%3=0 ∧ d%3=2 := by
  have ho : y=3*(d*l)-2*d-1 := by rw [he]; ring
  omega

theorem minimum (y h l d : ℤ) (he : y=d*(3*l-2)-1)
    (ha : h=y+l) (hl : 3≤l) (hd : 2≤d) : 13≤y ∧ 16≤h := by
  have hw : 13≤y := by nlinarith
  omega

theorem degrees (h l y : ℤ) (hy : y=h-l) :
    3*y+3=3*h+1-(3*l-2) ∧ 4*y+3=4*h-(4*l-3) ∧
    3*(3*y+2)-2*(4*y+3)=y := by omega

theorem twoEdges (i j : ℤ) (hi : 0≤i) (hj : 0≤j)
    (he : (7*i+4*j)%2=0) (hu : 7*i+4*j≤10) :
    i=0 ∧ j≤2 := by omega

theorem oneOrBound (h : ℤ) (hh : 0<h) (hc : h%3=1) :
    h=1 ∨ h=4 ∨ 7≤h := by omega

variable {K : Type*} [Field K]

theorem edgeCoeff (b A B V s t : K)
    (hA : b*A= -V*t*s) (hB : 2*b^2*B=V*(V-1)*t^2*s) :
    b^2*(2*V*s*B-(V-1)*A^2)=0 := by
  linear_combination V*s*hB-(V-1)*(b*A-V*t*s)*hA

theorem lastTerm (H D s A Z : K) (hd : D=H*s*Z) :
    H*s*((H-1)*A*Z)=(H-1)*A*D := by rw [hd]; ring

#print axioms product
#print axioms shift
#print axioms congruence
#print axioms minimum
#print axioms degrees
#print axioms twoEdges
#print axioms oneOrBound
#print axioms edgeCoeff
#print axioms lastTerm

end OddShift
