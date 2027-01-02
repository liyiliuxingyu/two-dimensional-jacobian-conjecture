import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CoupledTop

theorem triple {V W : Type*} [Zero V] [Zero W] (d0 d1 d6 : V → W)
    (h : ∀ x y, d1 x=d0 y → x=0 ∧ y=0) (h0 : d0 0=0) (h6 : d6 0=0)
    (x y z : V) (hxy : d1 x=d0 y) (hxz : d6 x=d0 z) :
    x=0 ∧ y=0 ∧ z=0 := by
  obtain ⟨hx,hy⟩ := h x y hxy
  have hd := h x z (hxy.trans (by
    rw [hy]
    rw [← hxz,hx,h6,h0]))
  exact ⟨hx,hy,hd.2⟩

variable {K : Type*} [Field K]
theorem firstUnknown (t e p h q y : K)
    (hl : -2*t*e*p+3*h*q=0) (hp : p*q=y^4) :
    2*t*e*p^2=3*h*y^4 := by
  linear_combination 3*h*hp-p*hl

theorem secondDet (t e p h q i : K)
    (hl : -2*t*e*p+3*h*q=0) :
    (2*i-2*t)*e*p-3*h*q=(2*i-4*t)*e*p := by
  linear_combination -hl

theorem sixthOrder (a b : ℕ) (h : a+b≤5) :
    (a<2 ∨ b<2) ∨ (a<4 ∧ b<4) := by omega

theorem sixBounds (a b c d : ℕ) (h : a+b+c+d≤5) :
    (a<2 ∧ b<2) ∨ (a<2 ∧ c<2) ∨ (a<2 ∧ d<2) ∨
    (b<2 ∧ c<2) ∨ (b<2 ∧ d<2) ∨ (c<2 ∧ d<2) := by omega

theorem cubicWindow (i j d : ℕ) (h : i+j<3*d) :
    (i<d ∨ j<d) ∨ (i<2*d ∧ j<2*d) := by omega

theorem singleDrop (i j d : ℕ) (h : i+j<2*d) :
    i<d ∨ j<d := by omega

theorem quarticWindow (i j k l d : ℕ) (h : i+j+k+l<3*d) :
    (i<d ∧ j<d) ∨ (i<d ∧ k<d) ∨ (i<d ∧ l<d) ∨
    (j<d ∧ k<d) ∨ (j<d ∧ l<d) ∨ (k<d ∧ l<d) := by omega

theorem topNonzero (t : K) (h : t≠0) : t*(t*t^7)≠0 :=
  mul_ne_zero h (mul_ne_zero h (pow_ne_zero 7 h))

#print axioms triple
#print axioms firstUnknown
#print axioms secondDet
#print axioms sixthOrder
#print axioms sixBounds
#print axioms cubicWindow
#print axioms singleDrop
#print axioms quarticWindow
#print axioms topNonzero

end CoupledTop
