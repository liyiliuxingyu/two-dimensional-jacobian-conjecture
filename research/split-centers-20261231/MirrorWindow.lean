import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace MirrorWindow

theorem size (t a v E g : ℚ) (ha : 0 < a) (hv : 0 < v)
    (hg : 0 < g) (he : E=4*v+a) (ht : t*v=g*a*E) (hw : 8*a < E) :
    4*g*a < t ∧ 3*t < 2*g*E ∧ 2*t < 16*g*a := by
  have h1 := mul_pos hg ha
  have h2 : 3*a < 2*v := by linarith
  have h3 := mul_pos hg (show 0 < E by linarith)
  constructor
  · apply lt_of_mul_lt_mul_right _ (le_of_lt hv)
    have h := mul_lt_mul_of_pos_left (show 4*v < E by linarith) h1
    linarith
  constructor
  · apply lt_of_mul_lt_mul_right _ (le_of_lt hv)
    have h := mul_lt_mul_of_pos_left h2 h3
    linarith
  · apply lt_of_mul_lt_mul_right _ (le_of_lt hv)
    have h := mul_lt_mul_of_pos_left (show 2*E < 16*v by linarith) h1
    linarith

theorem changeBase (B M s D U : ℚ) (hb : 3*s < B) (hm : M < 2*s)
    (hd : D ≤ s) (hu : 3*U < 2*s) (hp : 0 < s) :
    M+U < B ∧ D+U-B < -D ∧ D+U+3-20*s < -D + 3 := by
  constructor
  · linarith
  constructor <;> linarith

theorem twoCases (D M U : ℚ) (hm : 0 < M) (he : 2*U < M) :
    (M < 2*D → U < D ∧ -D < D-M) ∧
    (2*D ≤ M → D+U < M) ∧ U-D < M-D := by
  constructor
  · intro h
    constructor <;> linarith
  constructor
  · intro h
    linarith
  · linarith

theorem implicitError (R B ao D U : ℚ) (ha : 2 < ao) (hu : 0 < U) :
    R-U+(D+U-B-ao-D) < R-B-2 ∧ R-U-B-ao < R-B-2 := by
  constructor <;> linarith

theorem mirror (D M : ℤ) (hd : D%2=1) (hm : 4 ∣ M) :
    D%4 ≠ (-D)%4 ∧ (D-M)%4 ≠ (M-D)%4 := by
  omega

theorem offGrid (E R B : ℤ) (he : 2 < E) :
    ¬(E ∣ R-B ∧ E ∣ R-B-2) := by
  rintro ⟨h1,h2⟩
  rcases h1 with ⟨x, hx⟩
  rcases h2 with ⟨y, hy⟩
  have h : E ∣ 2 := ⟨x-y,by linear_combination hx - hy⟩
  have hh := Int.le_of_dvd (by decide : (0:ℤ) < 2) h
  omega

#print axioms size
#print axioms changeBase
#print axioms twoCases
#print axioms implicitError
#print axioms mirror
#print axioms offGrid

end MirrorWindow
