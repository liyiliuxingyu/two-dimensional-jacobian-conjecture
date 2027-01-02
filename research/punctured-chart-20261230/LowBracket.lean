import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.CharZero.Defs

namespace LowBracket

variable {K : Type*} [Field K]

section
variable [CharZero K]

theorem separate (a : K) (h : a*(3*a-6)=5) : 8*a-6≠0 := by
  intro hh
  have hm : (125 : K)=0 := by
    linear_combination (6*a-15/2)*hh - 16*h
  norm_num at hm

theorem fourthTerm (a h : K) (h5 : a*(3*a-6)=5) (h4 : h*(8*a-6)=0) :
    h=0 :=
  (mul_eq_zero.mp h4).resolve_right (separate a h5)

theorem firstTerm (h c g : K) (hh : h=0) (h1 : 3*c^2-4*g*h=0) :
    c=0 := by
  subst h
  have hp : 3*c^2=0 := by simpa using h1
  have hn : (3 : K)≠0 := by norm_num
  have hc := (mul_eq_zero.mp hp).resolve_left hn
  by_contra bad
  exact (pow_ne_zero 2 bad) hc

theorem impossible (a h c g alpha : K) (h5 : a*(3*a-6)=5)
    (h4 : h*(8*a-6)=0) (h1 : 3*c^2-4*g*h=0) (h0 : -4*g*c=16*alpha)
    (hn : alpha≠0) : False := by
  have hh := fourthTerm a h h5 h4
  have hc := firstTerm h c g hh h1
  subst c
  have hzero : (16 : K)*alpha=0 := by simpa using h0.symm
  exact hn ((mul_eq_zero.mp hzero).resolve_left (by norm_num))

end

theorem sumIdentity (S T B A : K) (hb : B=S+T) (ha : A=S-T) :
    8*(S^4+T^4) = B^4+6*B^2*A^2+A^4 := by
  subst B A
  ring

theorem differenceIdentity (S T B A : K) (hb : B=S+T) (ha : A=S-T) :
    8*(S^4-T^4) = 4*A*(B^3+B*A^2) := by
  subst B A
  ring

theorem oddBracket (a Q F d d1 u : K) :
    (F+a^2)*(d+3*u*Q*a^2)-(2*Q*a)*(a*d1+u*a^3) =
    F*d+(d-2*Q*d1+3*u*Q*F)*a^2+u*Q*a^4 := by ring

theorem evenBracket (a Q F v e1 v1 : K) :
    (F+a^2)*(2*v*a)-(2*Q*a)*(e1+v1*a^2) =
    2*a*(F*v-Q*e1+(v-Q*v1)*a^2) := by ring

#print axioms separate
#print axioms fourthTerm
#print axioms firstTerm
#print axioms impossible
#print axioms sumIdentity
#print axioms differenceIdentity
#print axioms oddBracket
#print axioms evenBracket

end LowBracket
