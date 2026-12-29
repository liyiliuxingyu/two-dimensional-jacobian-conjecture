import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace RiccatiCross

variable {E : Type*} [Field E]
def velocity (A B C z : E) : E := A + B*z + C*z^2
def ratio (x y z t : E) : E := ((x-z)*(y-t))/((x-t)*(y-z))

theorem pair (D : E → E) (sub : ∀ u v, D (u-v) = D u - D v)
    (A B C x z : E) (hx : D x = velocity A B C x) (hz : D z = velocity A B C z) :
    D (x-z) = (B+C*(x+z))*(x-z) := by
  rw [sub,hx,hz]
  unfold velocity
  ring

theorem four (D : E → E) (sub : ∀ u v, D (u-v) = D u - D v)
    (mul : ∀ u v, D (u*v) = D u * v + u * D v)
    (A B C x y z t : E)
    (hx : D x = velocity A B C x) (hy : D y = velocity A B C y)
    (hz : D z = velocity A B C z) (ht : D t = velocity A B C t) :
    D ((x-z)*(y-t)) = (2*B+C*(x+y+z+t))*((x-z)*(y-t)) := by
  rw [mul,pair D sub A B C x z hx hz,pair D sub A B C y t hy ht]
  ring

theorem cancel (D : E → E) (mul : ∀ u v, D (u*v) = D u * v + u * D v)
    (a b c : E) (b0 : b ≠ 0) (ha : D a=c*a) (hb : D b=c*b) :
    D (a/b) = 0 := by
  have h := mul (a/b) b
  rw [div_mul_cancel₀ a b0,ha,hb] at h
  have ht : a/b*b=a := div_mul_cancel₀ a b0
  apply (mul_right_cancel₀ b0)
  rw [zero_mul]
  linear_combination -h-c*ht

theorem invariant (D : E → E) (sub : ∀ u v, D (u-v) = D u - D v)
    (mul : ∀ u v, D (u*v) = D u * v + u * D v)
    (A B C x y z t : E)
    (hx : D x = velocity A B C x) (hy : D y = velocity A B C y)
    (hz : D z = velocity A B C z) (ht : D t = velocity A B C t)
    (xt : x ≠ t) (yz : y ≠ z) : D (ratio x y z t) = 0 := by
  have num := four D sub mul A B C x y z t hx hy hz ht
  have den := four D sub mul A B C x y t z hx hy ht hz
  rw [show x+y+t+z=x+y+z+t by ring] at den
  exact cancel D mul _ _ _ (mul_ne_zero (sub_ne_zero.mpr xt) (sub_ne_zero.mpr yz)) num den

#print axioms pair
#print axioms four
#print axioms cancel
#print axioms invariant

end RiccatiCross
