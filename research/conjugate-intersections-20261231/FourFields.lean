import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FourFields

theorem gram (u w r d : ℚ) (hr : u = r) (hw : w = r - d) :
    u + u - 2*w = 2*d := by
  linarith

theorem descent (h r q m : ℚ) (ass : m = (h-r) - 2*(h-q) + (h-q))
    (hm : 0 ≤ m) : r ≤ q ∧ (r = q ↔ m = 0) := by
  constructor
  · linarith
  constructor <;> intro h1 <;> linarith

theorem fourBlocks (b a i j f g z : ℚ)
    (eq₁ : z = b - a - f + g)
    (eq₂ : b = i - j) :
    z = i - a - j - f + g := by linarith

theorem crossNorm (r j f g i z : ℚ)
    (eq : z = (r-j) - (r-f) - (r-g) + (r-i))
    (hz : 0 ≤ z) : f+g ≥ i+j ∧ (f+g=i+j ↔ z=0) := by
  constructor
  · linarith
  constructor <;> intro hx <;> linarith

theorem missingCell {a b c : ℤ} (hc : 0 ≤ c) (h : 1 + c = a + b) : a ≠ 0 ∨ b ≠ 0 := by
  omega

theorem strictCell {a b t : ℤ} (h : a+b > t)
    (ha : ∃ x : ℤ, a=2*x) (hb : ∃ x : ℤ, b=2*x)
    (ht : ∃ x : ℤ, t=2*x) : t+2 ≤ a+b := by
  obtain ⟨x,rfl⟩ := ha
  obtain ⟨y,rfl⟩ := hb
  obtain ⟨z,rfl⟩ := ht
  omega

theorem numGap {D I J F G s t : ℤ}
    (h : D = t*F+s*G-I-s*t*J) :
    D = (t-1)*(F-J)+(s-1)*(G-J)-(I-F-G+J)-(s-1)*(t-1)*J := by
  rw [h]
  ring

#print axioms gram
#print axioms descent
#print axioms fourBlocks
#print axioms crossNorm
#print axioms missingCell
#print axioms strictCell
#print axioms numGap

end FourFields
