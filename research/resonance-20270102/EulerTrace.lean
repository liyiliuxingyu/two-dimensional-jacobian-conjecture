import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace EulerTrace

variable {R K : Type*} [CommRing R] [AddCommGroup K]

theorem closed (A B U V C D w z x y : R)
    (hc : z*A=x*B) (hd : C=D) :
    (V*w*A + y*z*A + y*w*C)-(U*w*B + y*x*B + y*w*D) =
      w*(A*V-B*U) := by
  linear_combination y*hc+y*w*hd

theorem divergence (X Y : R → R)
    (px : ∀ a b, X (a*b)=X a*b+a*X b)
    (py : ∀ a b, Y (a*b)=Y a*b+a*Y b)
    (F G W : R) (hc : Y W*X F=X W*Y F) (hd : Y (X F)=X (Y F)) :
    Y (G*W*X F)-X (G*W*Y F)= W*(X F*Y G-Y F*X G) := by
  rw [py,py,px,px]
  linear_combination G*hc + G*W*hd

theorem traceZero (X Y : R → R)
    (px : ∀ a b, X (a*b)=X a*b+a*X b)
    (py : ∀ a b, Y (a*b)=Y a*b+a*Y b)
    (F G W : R) (hc : Y W*X F=X W*Y F) (hd : Y (X F)=X (Y F))
    (t : R →+ K) (tx : ∀ a, t (X a)=0) (ty : ∀ a, t (Y a)=0) :
    t (W*(X F*Y G-Y F*X G))=0 := by
  rw [←divergence X Y px py F G W hc hd,map_sub,ty,tx,sub_zero]

theorem gradient (F W x y a b r s : R) (hf : IsUnit F) (hs : IsUnit s)
    (hx : s*F*a=r*W*x) (hy : s*F*b=r*W*y) :
    b*x=a*y := by
  apply (hs.mul hf).mul_right_inj.mp
  linear_combination x*hy-y*hx

theorem chartGradient (F M h a w u L i z g t e : R)
    (f : F=M*h) (gF : g=M*(u*h+z))
    (hw : w=a*(-L*t+e)) (hi : i=a*t)
    (he : u*h*e= -L*t*z) : u*F*w= -L*i*g := by
  rw [f,gF,hw,hi]
  linear_combination M*a*he

theorem frobeniusShift (m n u L w : R) (e : u*n+L=0)
    (h : w= -(u*n+L)*m) : w=0 := by rw [h,e,neg_zero,zero_mul]

theorem binomialStep (s r k a b : R)
    (e : s*(k+1)*b=(r-s*k)*a) : s*((k+1)*b+k*a)=r*a := by
  linear_combination e

theorem multiplyTrace (t : R →+ K) (a b c : R)
    (h : t (a+b+c)=0) (ha : t a=0) (hc : t c=0) : t b=0 := by
  simpa [map_add,ha,hc] using h

theorem leadingGap (L a : ℤ) (hl : 1 ≤ L) (ha : a≤0) : -3*L+a+2<0 := by omega

theorem strictUpper (i u v r : ℤ) (hi : i<u+v)
    (he : r=3*(u+v-i)) : 3≤r := by omega

theorem highIndex (u v n d q i N : ℤ) (a : 3*(u+v)=2+n*N)
    (b : 3*i=n*q+d) : 3*(u+v-i)=2+n*(N-q)-d := by
  linear_combination a-b

#print axioms closed
#print axioms divergence
#print axioms traceZero
#print axioms gradient
#print axioms chartGradient
#print axioms frobeniusShift
#print axioms binomialStep
#print axioms multiplyTrace
#print axioms leadingGap
#print axioms strictUpper
#print axioms highIndex

end EulerTrace
