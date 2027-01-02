import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CriticalMinors

theorem conductorSquare {K : Type*} [Field K] (t x p q h : K) (ht : t ≠ 0) (hp : p ≠ 0)
    (he : q*t= -p*x) :
    h*q^2/p=p/t*(h*x^2/t) := by
  have hq : q= -p*x/t := (eq_div_iff ht).mpr he
  rw [hq]
  field_simp

theorem converseFails (x t : ℚ) :
    (-2*t)^2=4/5*x*(5*x^4)-4*(x^5-t^2) := by ring

theorem squareColumn {K : Type*} [Field K] (z u x r p : K) (hr : r ≠ 0) (hf : r-x ≠ 0) :
    z*(p*u+1)^2/(r-x) - p^2/r*(z*u^2) - (p/r)^2*(x*z*u^2)
     - 2*(p/r)*(z*u) = z*(1+p/r*x*u)^2/(r-x) := by
  field_simp
  ring

theorem newColumn {K : Type*} [CommRing K] (m x z p q pd qd h : K) :
    let u := qd+3*pd*z
    let t := -q-2*p*z
    x*(h*u^2)+m*t*(h*u)=h*u*(x*qd-m*q+(3*x*pd-2*m*p)*z) := by
  dsimp
  ring

theorem nonzeroLead (m d : ℤ) (hm : 3 ≤ m) (hd : 1 ≤ d) :
    1-m*d ≠ 0 := by nlinarith

theorem degrees (m l : ℤ) (h : 3*l < 2*m) (hm : 3≤m) :
    l ≤ m-2 ∧ 3*l-2*m ≠ 0 := by omega

theorem pureRow (m q : ℤ) (h : 2≤q) (hq : q≤m-2) :
    1 ≤ q-1 ∧ q-1 ≤ m-3 := by omega

theorem secondRow (m l : ℤ) (h : 3*l<2*m) (hm : 3≤m) :
    (m-1+2*l)/m ≤ 2 := by
  suffices (m-1+2*l)/m < 3 by omega
  exact (Int.ediv_lt_iff_lt_mul (show 0<m by omega)).mpr (by omega)

theorem twoDegrees (d : ℤ) (h : 0≤1+1+2-d-1) (hd : 0<d)
    (hc : ¬ 3 ∣ d) : d=1 ∨ d=2 := by omega

theorem exampleD1 {K : Type*} [CommRing K] (u : K) :
    let X := u^3
    let Y := (X+1)*u+u^2
    Y^3-3*X*(X+1)*Y-(X*(X+1)^3+X^2-X) = u^3 := by
  dsimp
  ring

#print axioms conductorSquare
#print axioms converseFails
#print axioms squareColumn
#print axioms newColumn
#print axioms nonzeroLead
#print axioms degrees
#print axioms pureRow
#print axioms secondRow
#print axioms twoDegrees
#print axioms exampleD1

end CriticalMinors
