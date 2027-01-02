import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


import Mathlib.Tactic.NormNum

namespace LayerConflict

variable {K : Type*} [Field K]

theorem reverseEdge (A D Ad Dd q f g fd gd C : K)
    (ha : A = -q^9*f) (hd : D = q^6*g)
    (ha' : Ad = -9*q^8*f+q^7*fd) (hd' : Dd = 6*q^5*g-q^4*gd)
    (hj : q^12*(3*f*gd-2*fd*g) = -C) :
    3*A*Dd-2*Ad*D = -C*q := by
  rw [ha,hd,ha',hd']
  linear_combination q*hj

theorem removeG (m D U V A M N R z : K) :
    A*z^3+M*z^2+N*z+R-m*(D*z^2+U*z+V) =
      A*z^3+(M-m*D)*z^2+(N-m*U)*z+(R-m*V) := by ring

theorem removeJac (f g F G a : K) :
    (f-a*g)*G-(F-a*G)*g = f*G-F*g := by ring

theorem splitJac (A M N Ad Md Nd Rd D U Dd Ud Vd z : K) :
    (3*A*z^2+2*M*z+N)*(Dd*z^2+Ud*z+Vd) -
     (Ad*z^3+Md*z^2+Nd*z+Rd)*(2*D*z+U) =
     (3*A*Dd-2*Ad*D)*z^4+
     (3*A*Ud+2*M*Dd-Ad*U-2*D*Md)*z^3+
     (3*A*Vd+2*M*Ud+N*Dd-2*D*Nd-U*Md)*z^2+
     (2*M*Vd+N*Ud-U*Nd-2*D*Rd)*z+(N*Vd-U*Rd) := by ring

theorem moveCubic (q z z₀ f h i j : K) :
    f*(-q^3*(z-z₀))^3+h*(-q^3*(z-z₀))^2+i*(-q^3*(z-z₀))+j =
       (-q^9*f)*z^3+(3*q^9*f*z₀+q^6*h)*z^2+
       (-3*q^9*f*z₀^2-2*q^6*h*z₀-q^3*i)*z+
       q^9*f*z₀^3+q^6*h*z₀^2+q^3*i*z₀+j := by ring

theorem moveQuadratic (q z z₀ g k l : K) :
    g*(-q^3*(z-z₀))^2+k*(-q^3*(z-z₀))+l =
      q^6*g*z^2+(-2*q^6*g*z₀-q^3*k)*z+q^6*g*z₀^2+q^3*k*z₀+l := by ring

theorem firstCoefficient (m B d b f g : K)
    (hm : m = (3*d-b)*f-3*B*g) : m + 3*(-d*f+B*g) = -b*f := by
  rw [hm]; ring

theorem secondCoefficient (m B d b f g : K)
    (hm : m = (2*d-b)*f-2*B*g) : -m - 2*(-d*f+B*g) = b*f := by
  rw [hm]; ring

theorem conjugateNorm (a b w : K) (h : w^2 = -3) :
    (a+b*w)*(a-b*w) = a^2+3*b^2 := by
  linear_combination -b^2 * h

theorem pairConflict (w b : K) (hw : w^2 = -3)
    (hs : 141418900*b^2 = 599157-125892*w)
    (hl : 288610*b = 2965*w-23526) :
    -24634539954679200+9242968469968800*w = 0 := by
  linear_combination -(288610^2)*hs +
    141418900*(288610*b+2965*w-23526)*hl + 141418900*2965^2*hw

theorem impossible [CharZero K] (w b : K) (hw : w^2 = -3)
    (hs : 141418900*b^2 = 599157-125892*w)
    (hl : 288610*b = 2965*w-23526) : False := by
  have a := pairConflict w b hw hs hl
  have hn := conjugateNorm (-24634539954679200) 9242968469968800 w hw
  rw [a, zero_mul] at hn
  norm_num at hn

theorem oneNonzero [CharZero K] (w : K) (hw : w^2 = -3) :
    -168638321223+123761448639*w ≠ 0 := by
  intro h
  have a := conjugateNorm (-168638321223) 123761448639 w hw
  rw [h,zero_mul] at a
  norm_num at a

theorem fieldRelation (w y : K) (hw : w^2 = -3)
    (hy : 72313663744*y = 6314517+14545737*w) :
    (72313663744*y-6314517)^2 = -3*14545737^2 := by
  rw [hy]
  linear_combination 14545737^2*hw

#print axioms reverseEdge
#print axioms removeG
#print axioms removeJac
#print axioms splitJac
#print axioms moveCubic
#print axioms moveQuadratic
#print axioms firstCoefficient
#print axioms secondCoefficient
#print axioms conjugateNorm
#print axioms pairConflict
#print axioms impossible
#print axioms oneNonzero
#print axioms fieldRelation

end LayerConflict
