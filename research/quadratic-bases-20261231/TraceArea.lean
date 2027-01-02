import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace TraceArea

variable {K : Type*} [Field K]

theorem hermiteSign (u v g : K) (h : u + v = 2 * g) :
    v - g = -(u - g) := by
  linear_combination h

theorem implicitArea (fw ft zw zt wt : K)
    (hd : fw*zt-ft*zw=1) (hfix : zt+zw*wt=0) :
    (ft+fw*wt)*zw = -1 := by
  linear_combination -hd + fw*hfix

theorem rootPair (s t u v : K) (hs : s*u= -1) (ht : t*v= -1)
    (h : s+t=0) (hn : s ≠ 0) : u+v=0 := by
  apply mul_left_cancel₀ hn
  linear_combination hs - ht + v*h

theorem centeredResidue (a u r : K) (ha : a ≠ 0)
    (hr : u + a*r = 0) (hu : u = 0) : r=0 := by
  apply mul_left_cancel₀ ha
  linear_combination hr - hu

theorem areaAtVertex (c r zt ut ur rt : K)
    (h : c*(ur*(zt-2*r*rt)+2*r*(ut+ur*rt))=1) :
    c*(ur*zt+2*r*ut)=1 := by
  linear_combination h

theorem scaledDerivative (r W A b z L : K) (hh : W^2=A-b)
    (he : z=A-r^2) (hL : W^3 * L=W^2-r^2) :
    W^3 * L=z-b := by
  linear_combination hL + hh - he

theorem splitSupport (A B s t W Z : K)
    (hs : W^2=A-s) (ht : Z^2=A-t)
    (hB : B=W+Z) : B*(W-Z)=t-s := by
  linear_combination (W-Z)*hB + hs - ht

theorem gapBound (p a n D x y b : ℕ)
    (hp : 0<p) (ha : 0<a) (hxy : y ≤ x) (hn : n=p*y) (hD : D=p*x)
    (hb : a*D ≤ p*b+n*(a-1)) :
    y+a*(x-y) ≤ b := by
  obtain ⟨q,hx⟩ := Nat.exists_eq_add_of_le hxy
  rw [hx,Nat.add_sub_cancel_left]
  obtain ⟨c,hc⟩ := Nat.exists_eq_add_of_le ha
  rw [hc,Nat.add_sub_cancel_left,hn,hD,hx] at hb
  rw [hc]
  apply Nat.le_of_mul_le_mul_left _ hp
  nlinarith only [hb]

#print axioms hermiteSign
#print axioms implicitArea
#print axioms rootPair
#print axioms centeredResidue
#print axioms areaAtVertex
#print axioms scaledDerivative
#print axioms splitSupport
#print axioms gapBound

end TraceArea
