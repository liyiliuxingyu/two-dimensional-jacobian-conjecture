import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace AbelAudit

variable {R : Type} [CommRing R]

def f0 (b e p q a : R) := b*q-e*p-a
def f1 (w b c e p q db de u : R) := b*de+2*c*q-2*w*p-e*db-u
def f2 (w b c e q db dc de r : R) := b+2*c*de+3*w*q-2*w*db-e*dc-r
def f3 (w c e dc de h : R) := 2*c+3*w*de-2*w*dc-e-h

-- Values of p,q,db,dc,de are the five derivatives in the manuscript.
theorem determinant (w v b c e p q db dc de a u r h : R) :
    (b+2*c*v+3*w*v^2)*(q+de*v+v^2) -
    (p+db*v+dc*v^2+v^3)*(e+2*w*v) - (w*v^4+h*v^3+r*v^2+u*v+a) =
      f0 b e p q a + v*f1 w b c e p q db de u +
        v^2*f2 w b c e q db dc de r + v^3*f3 w c e dc de h := by
  unfold f0 f1 f2 f3
  ring

def fourD (w b c e : R) := 4*w*b-4*c*e+3*e^2

def fourDeriv (w b c e db dc de : R) :=
  4*b+4*w*db-4*dc*e-4*c*de+6*e*de

-- d and dd stand for 4D and 4D'. This is 16 times (149).
def residual (w e d dd a u r h : R) :=
  2*w*d*dd-3*d^2+(4*r*w-6*h*e+6*e^2)*d-3*e^4+
    6*h*e^3-12*r*w*e^2+24*u*w^2*e-48*a*w^3

theorem elimination (w b c e p q db dc de a u r h : R) :
    residual w e (fourD w b c e) (fourDeriv w b c e db dc de) a u r h =
    48*w^3*f0 b e p q a - 24*w^2*e*f1 w b c e p q db de u +
    (12*w*e^2-4*w*fourD w b c e)*f2 w b c e q db dc de r +
    (6*fourD w b c e*e-6*e^3)*f3 w c e dc de h := by
  unfold residual fourD fourDeriv f0 f1 f2 f3
  ring

theorem recover {K : Type} [Field K] [CharZero K]
    (w b c e p q db dc de a u r h : K)
    (hw : w ≠ 0)
    (g1 : f1 w b c e p q db de u = 0)
    (g2 : f2 w b c e q db dc de r = 0)
    (g3 : f3 w c e dc de h = 0) :
    residual w e (fourD w b c e) (fourDeriv w b c e db dc de) a u r h = 0 ↔
    f0 b e p q a = 0 := by
  rw [elimination w b c e p q db dc de a u r h, g1, g2, g3]
  simp only [mul_zero, sub_zero, add_zero]
  exact mul_eq_zero.trans (or_iff_right (mul_ne_zero (by norm_num) (pow_ne_zero 3 hw)))

theorem coefficientAtZero (h t x u : R) (hu : 3*u = -h*t) :
    2*h*(t+3*h*x)-3*h*(t+2*h*x)-3*u = 0 := by
  rw [hu]
  ring

-- Product of the last free pivot with itself, reduced at a leading root.
theorem lastPivot (n l : R)
    (eq : 16*(4*n-3)*l^2+24*l-3 = 0) :
    (16*(4*n-3)*l+12)^2 = 192*n := by
  linear_combination 16*(4*n-3)*eq

theorem pivotRelation (n i l : R)
    (eq : 16*(4*n-3)*l^2+24*l-3 = 0)
    (zero : 4*(2*n+i-3)*l+3 = 0) :
    3*((2*n+i)^2 - 12*n) = 0 := by
  let t := 2*n+i-3
  have h : 4*t*l+3 = 0 := by
    exact zero
  dsimp [t] at h
  linear_combination -(2*n+i-3)^2*eq + ((4*n-3)*(4*(2*n+i-3)*l-3)+6*(2*n+i-3))*h

theorem noResonance (n i : ℤ) (hn : 3 ≤ n) (hi : 1 ≤ i) :
    (2*n+i)^2 ≠ 12*n := by
  intro eq
  have a := mul_nonneg (show 0 ≤ n by omega) (show 0 ≤ n-3 by omega)
  have b := mul_pos (show 0 < 4*n+i by omega) (show 0 < i by omega)
  linarith

theorem noResonanceFree (n i : ℤ) (hn : 2 ≤ n) (hi : 2 ≤ i) :
    (2*n+i)^2 ≠ 12*n := by
  intro eq
  have a := mul_pos (show 0 < n by omega) (show 0 < n-1 by omega)
  have b := mul_nonneg (show 0 ≤ i-2 by omega) (show 0 ≤ 4*n+i+2 by omega)
  linarith

theorem degreeRelations (n : ℤ) :
    3*(2*n-1)-2*(3*n-2)=1 ∧ 2*(3*n-2)+1=3*(2*n-1) := by omega

-- Inverse chart on J != 0. The bracket must have order at least two.
theorem inverseChart (v w a u r h : R) (low : u*r+a*h=0) :
    (w*v^4+h*v^3+r*v^2+u*v+a)*(r+h*v+w*v^2)-a*r =
    v^2*(a*w+u*h+r^2+(u*w+2*h*r)*v+(2*w*r+h^2)*v^2+2*w*h*v^3+w^2*v^4) := by
  linear_combination v*low

#print axioms determinant
#print axioms elimination
#print axioms recover
#print axioms coefficientAtZero
#print axioms lastPivot
#print axioms pivotRelation
#print axioms noResonance

#print axioms noResonanceFree
#print axioms degreeRelations
#print axioms inverseChart

end AbelAudit
