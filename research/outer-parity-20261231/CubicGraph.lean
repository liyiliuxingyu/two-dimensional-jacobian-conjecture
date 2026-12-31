import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Complex.Basic

namespace CubicGraph

theorem cubicDiscriminant {K : Type} [CommRing K] (a w l h : K) :
    4*(a*l^2+w*l*h+a^2*h^2)^3 -
      (w*l^3+6*a^2*l^2*h+3*a*w*l*h^2+(w^2-2*a^3)*h^3)^2 =
    (4*a^3-w^2)*(l^3-3*a*l*h^2-w*h^3)^2 := by ring

theorem rootDifference (a l h u v w : ℂ) (he : u+v+w=0) :
    l*u+h*(u^2-2*a)-(l*v+h*(v^2-2*a))=(u-v)*(l-h*w) := by
  linear_combination h*(u-v)*he

theorem criticalDet {K : Type} [CommRing K] (p q t : K) :
    (t+q)*(t+q)-(2*p^2)*(2*p) = -(4*p^3-(q+t)^2) := by ring

theorem slopeConstraint (a b : ℂ) (hp : 2*b*(2*a-1)=0)
    (h1 : a=1/2 → b^2=1/64) (h2 : a=1/2 → b^2=1/48) :
    b=0 := by
  by_contra hb
  have h : 2*a-1=0 :=
    (mul_eq_zero.mp hp).resolve_left (mul_ne_zero (by norm_num) hb)
  have hv : a=1/2 := by linear_combination h/2
  have bad : (1:ℂ)/64=1/48 := (h1 hv).symm.trans (h2 hv)
  norm_num at bad

theorem slopeEliminate (a g : ℂ) (ha : a^2-5*a-5=0)
    (hg : 3*a*g+30*a-20*g-255=0) : g = -3*a-15 := by
  have hh : (3*a-20)*(g+3*a+15)=0 := by
    linear_combination 9*ha+hg
  have hn : 3*a-20 ≠ 0 := by
    intro he
    have h0 : (55:ℂ)=0 := by linear_combination 9*ha-(3*a+5)*he
    norm_num at h0
  have hz := (mul_eq_zero.mp hh).resolve_left hn
  linear_combination hz

theorem scaleQuartic {K : Type} [CommRing K] (z : K) :
    ((z-4)^2-3)^2+72*((z-4)^2-3)+16*(z-4)^3 =
    z^4-30*z^2-16*z+81 := by ring

theorem conicDivision (S L D B s l d b : ℂ)
    (h : S^2-L=D*B^2) (hd : 2*S*s-l=d*B^2+2*D*B*b) :
    2*L*s-l*S=B*(S*d*B+2*S*D*b-2*D*B*s) := by
  linear_combination S*hd-2*s*h

theorem noDegree (d : ℤ) (hd : 2 ≤ d) :
    d^15*(4*d-1)^9*(332*d-55)^6 ≠ 0 := by
  exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (by omega))
    (pow_ne_zero _ (by omega))) (pow_ne_zero _ (by omega))

#print axioms cubicDiscriminant
#print axioms rootDifference
#print axioms criticalDet
#print axioms slopeConstraint
#print axioms slopeEliminate
#print axioms scaleQuartic
#print axioms conicDivision
#print axioms noDegree

end CubicGraph
