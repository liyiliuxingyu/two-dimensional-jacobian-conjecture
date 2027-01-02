import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace TwoCorrections

variable {K : Type*} [Field K]

theorem differentiate (k r A D a d M U m u : K)
    (h : k*A*u+(k-r)*M*d-(k-1-r)*a*U-(k-1)*D*m = 0) :
    k*(a*U+A*u)-(k-1)*(d*M+D*m) =
      (2*k-1-r)*(a*U-d*M) := by
  linear_combination h

theorem restoreF (k A D a d M U : K) :
    (k*A*U-(k-1)*D*M)*a - k*A*(a*U-d*M) =
        (k*A*d-(k-1)*a*D)*M := by ring

theorem restoreG (k A D a d M U : K) :
    (k*A*U-(k-1)*D*M)*d - (k-1)*D*(a*U-d*M) =
        (k*A*d-(k-1)*a*D)*U := by ring

theorem translate (k A D a d A₂ D₂ M U m u b C : K)
    (h : k*A*u+(k-1)*M*d-(k-2)*a*U-(k-1)*D*m = -C*b)
    (hd : k*A*D₂+a*d-(k-1)*A₂*D = -C) :
    k*A*(u-b*D₂)+(k-1)*(M-b*a)*d-(k-2)*a*(U-b*d)-(k-1)*D*(m-b*A₂)=0 := by
  linear_combination h - b*hd

theorem resonant (r L m j : ℤ) (hm : m = 3*r) (hr : 0 < r)
    (h : m*L-r*j=0) : j=3*L := by
  rw [hm] at h
  apply mul_left_cancel₀ (show r ≠ 0 by omega)
  linarith

theorem belowTop (k i j : ℤ) (h : i+j-1 ≤ 3*(k-1)+1) (hj : j=3*(k-1)) :
    i ≤ 2 := by omega

theorem subtractSquare (d D T t a : K) :
    2*(T-a*D^2)*d-(t-2*a*D*d)*D=2*T*d-t*D := by ring

theorem firstG (p D d a b : K) :
    (2*a*p+2*b*D*d)*D-2*(a*p^2+b*D^2)*d=2*a*p*(D-p*d) := by ring

theorem firstF (p A D a d k r l h : K) (hr : r=k-1) :
    k*A*(l*p+h*D*d)-r*(l*p^2+h*D^2)*a =
      l*p*(k*A-r*p*a)+h*D*(k*A*d-(k-1)*D*a) := by rw [hr]; ring

theorem flowJac (p P r s : K) (hr : s*r^2=1) (hp : P=r*p) :
    s*P*r=p := by
  rw [hp]
  linear_combination p*hr

theorem firstShift (k x b d : K) (h : (3*k-4)*d=1)
    (g : x=3*b+d) : (3*k-4)*(x-3*b)=1 := by
  rw [g,add_sub_cancel_left,h]

theorem scaledStep (k r L : ℤ) (hr : r=k-1) (h : L=2*k-3) :
    3*L+3 = 6*r ∧ 3*L+4=6*k-5 := by omega

theorem inverseDerivative (p h d t a L : K) (hL : L*a=1) :
    L*(a*t*h-p*d)=t*h-L*p*d := by
  linear_combination (t*h)*hL

theorem secondMotion [CharZero K] (k a d b c p : K) (h : a=(k-1)*d) :
    d*(b-a*p)+c-a*b+k*(k-1)*d^2*p/2 =
      c-(k-2)*d*b+(k-1)*(k-2)*d^2*p/2 := by
  rw [h]
  have hn : (2:K) ≠ 0 := by norm_num
  field_simp
  ring

theorem jetIndex (i j r : ℤ) : j+1-r = 3-i ↔ j=2+r-i := by omega

#print axioms differentiate
#print axioms restoreF
#print axioms restoreG
#print axioms translate
#print axioms resonant
#print axioms belowTop
#print axioms subtractSquare
#print axioms firstG
#print axioms firstF
#print axioms flowJac
#print axioms firstShift
#print axioms scaledStep
#print axioms inverseDerivative
#print axioms secondMotion
#print axioms jetIndex

end TwoCorrections
