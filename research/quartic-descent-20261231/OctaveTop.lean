import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace OctaveTop
variable {K : Type*} [Field K]

theorem top (A e : K) (ha : A≠0) (h : (18*A*e)^2=A^3) :
    A=324*e^2 := by
  apply mul_left_cancel₀ (pow_ne_zero 2 ha)
  linear_combination -h

theorem second [CharZero K] (A B e f : K) (he : e≠0) (ha : A=324*e^2)
    (h : 2*(18*A*e)*(19*A*f+15*B*e)=3*A^2*B) :
    B=513*e*f := by
  rw [ha] at h
  apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (139968:K)≠0) (pow_ne_zero 4 he))
  linear_combination -h

theorem third [CharZero K] (A B D e f g : K) (he : e≠0)
    (ha : A=324*e^2) (hb : B=513*e*f)
    (h : (19*A*f+15*B*e)^2+2*(18*A*e)*(20*A*g+16*B*f+12*D*e)
      =3*A^2*D+3*A*B^2) :
    16*D=6912*e*g+2907*f^2 := by
  rw [ha,hb] at h
  apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (10935:K)≠0) (pow_ne_zero 4 he))
  linear_combination -h

theorem split (x : K) :
    (150568768*x^2-12314320*x+264925)*
      (179830784*x^3-21614592*x^2+886776*x-12319) =
       27076899595354112*x^5-5468976308289536*x^4+447331442820608*x^3-
         18501145870912*x^2+386629239880*x-3263611075 := by ring

theorem twoValues (a b u v t : K) (ht : 2*t≠0) (hp : a+b*t≠0) (hm : u-v*t≠0) :
    let c := t*a+b*t^2-t*u+v*t^2
    let d := a+t*b+u-t*v
    c^2-t^2*d^2≠0 := by
  dsimp only
  have h1 : t*a+b*t^2-t*u+v*t^2+(a+t*b+u-t*v)*t≠0 := by
    convert mul_ne_zero ht hp using 1
    ring
  have h2 : t*a+b*t^2-t*u+v*t^2-(a+t*b+u-t*v)*t≠0 := by
    convert mul_ne_zero (neg_ne_zero.mpr ht) hm using 1
    ring
  convert mul_ne_zero h1 h2 using 1
  ring

theorem normZero (a b u v t q z : K) (hz : z^2=q) (h1 : a+b*z=0) (h2 : u+v*z=0) :
    (t*a+b*q-t*u+v*q)^2-q*(a+t*b+u-t*v)^2=0 := by
  have he : t*a+b*q-t*u+v*q+(a+t*b+u-t*v)*z=0 := by
    linear_combination (t+z)*h1+(z-t)*h2-(b+v)*hz
  rw [← hz] at he ⊢
  linear_combination (t*a+b*z^2-t*u+v*z^2-(a+t*b+u-t*v)*z)*he

theorem lifts {R : Type*} [CommRing R] (f : R →+* K)
    (a b u v t q : R) (hq : f q=(f t)^2)
    (ht : 2*f t ≠ 0) (hp : f a+f b*f t ≠ 0) (hm : f u-f v*f t ≠ 0) :
    (t*a+b*q-t*u+v*q)^2-q*(a+t*b+u-t*v)^2≠0 := by
  intro h
  have he := congrArg f h
  simp only [map_sub,map_add,map_mul,map_pow,map_zero,hq] at he
  exact twoValues _ _ _ _ _ ht hp hm he

#print axioms top
#print axioms second
#print axioms third
#print axioms split
#print axioms twoValues
#print axioms normZero
#print axioms lifts

end OctaveTop
