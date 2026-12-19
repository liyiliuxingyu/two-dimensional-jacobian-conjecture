import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Field.Rat

namespace Tails

-- G219. Charge for one genuine ramification curve.
theorem charge (e E c : ℤ) (he : e ≥ 2)
    (h : c ≤ E ∨ (1 ≤ E ∧ 2*c ≤ e-3)) :
    1 ≤ e-1+E-c ∧ (e-1+E-c = 1 → e = 2) ∧
    min (2*(e-1)) (e+3) ≤ 2*(e-1+E-c) := by omega

-- G220. No bound on the internal self intersections.
theorem determinant (a m n r s : ℤ) :
    n*(a*s-r)-(a*n-m)*s = m*s-n*r := by ring

def next (p : ℤ × ℤ) (a : ℤ) : ℤ × ℤ := (p.2, a*p.2-p.1)

theorem leg (l : List ℤ) (p q : ℤ × ℤ) (f : ℤ)
    (h : p.1*q.2-p.2*q.1=f) (h1 : f ∣ q.1) (h2 : f ∣ q.2) :
    let m := l.foldl next p
    let r := l.foldl next q
    m.1*r.2-m.2*r.1=f ∧ f ∣ r.2 := by
  induction l generalizing p q with
  | nil => exact ⟨h,h2⟩
  | cons a l ih =>
    have hh : (next p a).1*(next q a).2-(next p a).2*(next q a).1=f :=
      (determinant a p.1 p.2 q.1 q.2).trans h
    apply ih (next p a) (next q a) hh h2
    rcases h1 with ⟨b,hb⟩
    rcases h2 with ⟨c,hc⟩
    refine ⟨a*c-b, ?_⟩
    change a*q.2-q.1 = _
    rw [hb,hc]
    ring

theorem endpoint (l : List ℤ) (u f : ℤ) :
    let m := l.foldl next (1,u)
    let r := l.foldl next (0,f)
    m.1*r.2-m.2*r.1=f ∧ f ∣ r.2 := by
  apply leg
  · simp
  · exact dvd_zero _
  · exact dvd_refl _

theorem neighbors (m u a b : ℤ) (hm : m = 3 ∨ m = 4)
    (hu : (m=3 ∧ (u=1 ∨ u=2)) ∨ (m=4 ∧ u=2))
    (ha : 1 ≤ a ∧ a < m ∧ (m=4 → a ≠ 2))
    (hb : 1 ≤ b ∧ b < m ∧ (m=4 → b ≠ 2))
    (hs : m ∣ a+b+u) : a=b ∧ (m=3 → a=u) := by
  rcases hm with rfl | rfl <;> omega

def viable (a b p q : ℤ) : Prop :=
  (a%2=1 ∧ b%2=1) ∨
  (a%4=b%4 ∧ a%4≠0) ∨
  (a%3=2 ∧ b%3=2) ∨
  (a%3=1 ∧ b%3=1 ∧ a ∣ 3*(p+q)-1 ∧ b ∣ 3*(p+q)-1)

theorem four :
    ¬ viable 3 2 3 2 ∧ ¬ viable 1 4 3 2 ∧
    ¬ viable 2 3 3 2 ∧ ¬ viable 2 4 3 2 := by
  unfold viable
  decide

-- G221. The inequalities are for rational valuations of algebraic numbers.
theorem nonzero (a ρ L : ℚ) (ha : 1 < a)
    (hl : L ≤ 5) (hr : L ≤ 2*ρ) (hd : 2*a = 1+ρ ∨ L ≤ 1+2*a) :
    L < 1+a+ρ ∧ L < 2+2*a ∧ L < 3+ρ := by
  rcases hd with hd | hd <;> constructor <;> try constructor
  all_goals linarith

theorem tune (a ρ L : ℚ) (h : L = 3*a) (k : L = a+ρ+2) (l : L < 2*ρ) :
    a > 4 ∧ ρ = 2*a-2 := by constructor <;> linarith

theorem noShortGap (a ρ : ℚ) (ha : a>4) (hr : ρ=2*a-2) (hg : a>ρ+1) :
    False := by linarith

variable {R : Type*} [CommRing R]

theorem nonzeroResidual (u d r : R) :
    let a := r-u*d+6*u^2
    a*(d-6*u-a)-3*r*d =
      -u*(d^2+6*r)-36*u^3-r^2+12*u^2*d-2*d*r-(a^2-r^2) := by
  dsimp
  ring

theorem zeroResidual (d r : R) :
    (3*r+d^2)*(-3*d-r-d^2)-27*r*d =
      -3*(d^3+12*d*r+r^2)-4*d^2*r-d^4 := by ring

theorem firstOrder (d z v t u : R) :
    3*(-3*z*u+6*t*u*v+d*v) =
      (-3*z+6*t*v)*(3*u-d)+3*d*(-z+(2*t+1)*v) := by ring

#print axioms charge
#print axioms determinant
#print axioms leg
#print axioms endpoint
#print axioms neighbors
#print axioms four
#print axioms nonzero
#print axioms tune
#print axioms noShortGap
#print axioms nonzeroResidual
#print axioms zeroResidual
#print axioms firstOrder

end Tails
