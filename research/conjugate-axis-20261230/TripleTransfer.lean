import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.FieldSimp

namespace TripleTransfer

theorem costOne (m R l : ℤ) (hm : 0<m) (hr : 0<R)
    (hl : 0≤l) (h : m*R+l=1) : m=1 ∧ R=1 ∧ l=0 := by
  have hb : m≤m*R := by nlinarith
  have hc : R≤m*R := by nlinarith
  omega

theorem euler (z f y : ℤ) (hz : z=2) (hf : f=2)
    (h : z=2*y-f) : y=2 := by omega

theorem highestTerm (h d j : ℤ) (hh : 1≤h) (hj : j<d) :
    h*(2*d+j)+j < (3*h+1)*d := by nlinarith

theorem radius (h r : ℤ) (hh : 1≤h) (hr : r=h*(3*h+1)) :
    3*h<r := by nlinarith

theorem leadProduct (h v w q : ℤ) (hh : 1≤h)
    (hvw : (3*h+1)*v=q*((3*h+1)*w)) : v=q*w := by
  apply mul_left_cancel₀ (show 3*h+1 ≠ 0 by omega)
  linear_combination hvw

theorem simpleRoots (d q w : ℤ) (hq : 2≤q) (hd : d=q*w)
    (hw : 1≤w) (hmax : 3*d≤4) : False := by
  nlinarith

theorem noUnequalSign (q g k : ℤ) (hq : q=2*k) (he : q*3=2*g+1) :
    False := by omega

variable {K : Type*} [Field K]

theorem transferInvolution (x y b : K) (hx : x≠0) :
    (1/x)^3*(x^3*y+b*(x-x^2))+b*(1/x-(1/x)^2)=y := by
  field_simp
  ring

theorem shiftResidue (b b0 : K) (hb : b≠0) (h : b*(b0-1)=0) :
    b0=1 := by
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hb)

#print axioms costOne
#print axioms euler
#print axioms highestTerm
#print axioms radius
#print axioms leadProduct
#print axioms simpleRoots
#print axioms noUnequalSign
#print axioms transferInvolution
#print axioms shiftResidue

end TripleTransfer
