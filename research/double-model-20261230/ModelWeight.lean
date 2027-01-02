import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace ModelWeight

theorem preserve (M q b g d l m : ℤ)
    (arc : 2*q*l*m=l*(2-d)+2*g)
    (lead : 2*m=M*(2-d)+(q*M-1)*b) :
    l*(q*M-1)*(2-d+q*b)=2*g := by
  calc
    l*(q*M-1)*(2-d+q*b)
        = q*l*(M*(2-d)+(q*M-1)*b) - l*(2-d) := by ring
    _ = 2*g := by rw [← lead]; nlinarith

theorem low_pair (g q b d : ℤ) (gp : 0 < g)
    (e : g*(2-d+q*b)=2*g) : d=q*b := by
  have h : g*(d-q*b)=0 := by nlinarith
  rcases mul_eq_zero.mp h with bad | good
  · omega
  · omega

theorem high_pair (g q b d : ℤ) (gp : 0 < g)
    (e : 2*g*(2-d+q*b)=2*g) : d=q*b+1 := by
  have h : g*(d-q*b-1)=0 := by nlinarith
  rcases mul_eq_zero.mp h with bad | good
  · omega
  · omega

theorem single_critical (G q b d : ℤ) (c : b=1)
    (deg : d=q*b+1) (genus : d=2*G+2) : 2*G=q-1 := by
  subst b
  omega

theorem order_critical (d q g m M : ℤ) (qp : q > 0)
    (num : q*M=2*g+1) (dval : d=q+1)
    (arc : 2*q*m=2-d+2*g) : 2*m=M-1 := by
  have h : q*(2*m-M+1)=0 := by nlinarith
  rcases mul_eq_zero.mp h with bad | good
  · omega
  · omega

theorem order_turn (d q g m M b : ℤ) (qp : q > 0)
    (num : q*M=g+1) (dval : d=q*b+1)
    (arc : 2*q*m=2-d+g) : 2*m=M-b := by
  have h : q*(2*m-M+b)=0 := by nlinarith
  rcases mul_eq_zero.mp h with bad | good
  · omega
  · omega

theorem order_double (d q g m M b : ℤ) (qp : q > 0)
    (num : q*M=g+1) (dval : d=q*b)
    (arc : 2*q*m=2-d+2*g) : 2*m=2*M-b := by
  have h : q*(2*m-2*M+b)=0 := by nlinarith
  rcases mul_eq_zero.mp h with bad | good
  · omega
  · omega

#print axioms preserve
#print axioms low_pair
#print axioms high_pair
#print axioms single_critical
#print axioms order_critical
#print axioms order_turn
#print axioms order_double

end ModelWeight
