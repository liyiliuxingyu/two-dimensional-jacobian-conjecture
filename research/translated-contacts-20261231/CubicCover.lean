import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CubicCover
variable {R : Type*} [CommRing R]
def F (x y : R) := x^3-3*x-y^2
def X (u p : R) := p^2-2*u
def Y (u v p : R) := p*(3*u-p^2)-v
def E (u v p : R) := 3*(u^2-1)-2*p*v
def Q (x y p : R) := p^4-6*x*p^2-8*y*p-3*x^2+12
def D (a b : R) := 4*a^3+27*b^2

theorem liftQ (u v p : R) : Q (X u p) (Y u v p) p = -4 * E u v p := by
  unfold Q X Y E
  ring

theorem liftDerivative (u v p : R) :
    4*p^3-12*X u p*p-8*Y u v p=8*v := by
  unfold X Y
  ring

theorem pullback (u v p : R) :
    F (X u p) (Y u v p)-F u v=(p^2-3*u)*E u v p := by
  unfold F X Y E
  ring

theorem restrictF (u v p : R) (h : E u v p=0) :
    F (X u p) (Y u v p)=F u v := by
  have hh := pullback u v p
  rw [h,mul_zero] at hh
  exact sub_eq_zero.mp hh

theorem diagonalJac (u v p : R) :
    6*u*(0*(3*u-3*p^2)-2*p*(-1))-
      (-2*p)*((-2)*(3*u-3*p^2)-2*p*(3*p))+
      (-2*v)*((-2)*(-1)-0*(3*p)) = -4*v := by ring

theorem eliminate (a b a' b' : R) :
    3*a'*D a b-a*(12*a^2*a'+54*b*b')=27*b*(3*a'*b-2*a*b') := by
  unfold D
  ring

theorem simpleRoot (r a' b' : R) :
    12*(-3*r^2)^2*a'+54*(2*r^3)*b'=108*r^3*(r*a'+b') := by ring

theorem residual (v c : R) :
    D (-3*(v^2-c)) (2*v^3-3*c*v)=27*c^2*(4*c-3*v^2) := by
  unfold D
  ring

theorem twoTorsion (w v c : R) :
    (w+v)^3-3*(v^2-c)*(w+v)+(2*v^3-3*c*v)=w*(w^2+3*v*w+3*c) := by ring

theorem cancellation (d : ℕ) (hp : 1≤d) (hb : 3*d≤2*d+1) : d=1 := by omega

theorem blockBudget (m l s : ℤ) (hp : 0<l) (h : l*s≤l*m-1) : s≤m-1 := by
  by_contra hs
  have := mul_le_mul_of_nonneg_left (show m≤s by omega) hp.le
  omega

#print axioms liftQ
#print axioms liftDerivative
#print axioms pullback
#print axioms restrictF
#print axioms diagonalJac
#print axioms eliminate
#print axioms simpleRoot
#print axioms residual
#print axioms twoTorsion
#print axioms cancellation
#print axioms blockBudget

end CubicCover
