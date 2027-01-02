import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.CharZero.Defs

namespace ExceptionalTwo

variable {K : Type*} [Field K]

theorem relation (b d e : K) :
    d*(-b*d+2*b*e)+e*(2*b*d-e)= -(b*d^2-4*b*d*e+e^2) := by ring

theorem denominator (b d e : K) (hne : d≠0 ∨ e≠0)
    (hp : b*d^2-4*b*d*e+e^2=0) : d≠0 := by
  intro hd
  have he : e≠0 := hne.resolve_left (not_not.mpr hd)
  subst d
  exact pow_ne_zero 2 he (by simpa using hp)

theorem nontrivial (b D E t : K) (hp : b-4*b*t+t^2=0)
    (h : D+t*E=0) : D^2+4*b*D*E+b*E^2=0 := by
  linear_combination (D-t*E+4*b*E)*h+E^2*hp

theorem bezout (b : K) :
    (7973563748220*b^6-14443319833740*b^5+10381537219284*b^4-3910203075240*b^3
      +818963202015*b^2-90852386625*b+4185330485)*(405*b^3-270*b^2+63*b-5)
      +(-167413365*b^2+80034885*b-10810104)*
      (19289340*b^7-38578680*b^6+31720248*b^5-14220360*b^4+3779055*b^3
        -597240*b^2+52080*b-1936) = 1708919 := by ring

theorem noRoot [CharZero K] (b : K) (hp : 405*b^3-270*b^2+63*b-5=0)
    (hq : 19289340*b^7-38578680*b^6+31720248*b^5-14220360*b^4+3779055*b^3
        -597240*b^2+52080*b-1936=0) : False := by
  have h := bezout b
  rw [hp,hq] at h
  norm_num at h

#print axioms relation
#print axioms denominator
#print axioms nontrivial
#print axioms bezout
#print axioms noRoot

end ExceptionalTwo
