import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Order.Interval.Finset.Nat
open Finset
namespace BoundaryOrders

section Endpoints

theorem degree_rows {s : Finset ℕ} {r a f b : ℕ → ℚ}
    {L w C n : ℚ} (ha : ∑ i ∈ s, r i * a i = L)
    (hn : n = w + L*C*w)
    (hf : ∀ i ∈ s, f i = a i*C*w-b i) :
    n - ∑ i ∈ s, r i * f i = w + ∑ i ∈ s, r i * b i := by
  rw [hn, ← ha, Finset.sum_mul, Finset.sum_mul]
  have eq : (∑ i ∈ s, r i * f i) =
      (∑ i ∈ s, r i * a i * C * w) - ∑ i ∈ s, r i * b i := by
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i hi => by rw [hf i hi]; ring
  rw [eq]
  ring

theorem surplus_height {w j F B : ℚ}
    (hw : 2 ≤ w) (hj : 1 ≤ j) (hf : 1 ≤ F) (hb : w - 1 ≤ B) :
    0 ≤ F * B - 1 / j := by
  have hu : 1 / j ≤ 1 := (div_le_iff₀ (by linarith : 0 < j)).mpr (by linarith)
  nlinarith [mul_nonneg (show 0 ≤ F - 1 by linarith) (show 0 ≤ B by linarith)]

theorem positive_residual {s : Finset ℕ} {r b : ℕ → ℚ} {w : ℚ}
    (hw : 0 < w) (hr : ∀ i ∈ s, 0 ≤ r i) (hb : ∀ i ∈ s, 0 ≤ b i) :
    0 < w + ∑ i ∈ s, r i * b i := by
  exact add_pos_of_pos_of_nonneg hw
    (Finset.sum_nonneg fun i hi => mul_nonneg (hr i hi) (hb i hi))

theorem compensation {w b E a k F R : ℤ}
    (hw : w=F*b) (hb : b=E-a*k) (hr : R=E*F) :
    w + a*F*k = R := by rw [hw, hb, hr]; ring

theorem vertical_line_poles {w E a k F B X : ℤ}
    (hw : w+a*F*k=E) (hb : B=k*(w-1)+X) :
    w + B - 1 + (1+k)*a*(F*k) = (1+k)*(E-1)+X := by
  rw [← hw, hb]
  ring

theorem full_orbit {g E b A m n : ℕ}
    (hg : 0 < g) (hm : m*g=b*E) (hn : n*g=A) :
    (m*g=b*E) ∧ (n*(b*E)=m*A) ∧ g ≠ 0 := by
  refine ⟨hm, ?_, hg.ne'⟩
  rw [← hm, ← hn]
  ring

theorem orbit_degree (E A : ℕ) (hE : E ≠ 0) :
    let g := Nat.gcd E A
    g * (E / g) = E ∧ g * (A / g) = A ∧ 0 < g := by
  exact ⟨Nat.mul_div_cancel' (Nat.gcd_dvd_left E A),
         Nat.mul_div_cancel' (Nat.gcd_dvd_right E A),
         Nat.gcd_pos_of_pos_left A (Nat.pos_of_ne_zero hE)⟩

theorem integer_height {d D C : ℤ} (hd : 2*d=C+1) (hD : 2*D=C+1) :
    d=D ∧ C%2=1 := by omega

end Endpoints

#print axioms degree_rows
#print axioms surplus_height
#print axioms positive_residual
#print axioms compensation
#print axioms vertical_line_poles
#print axioms full_orbit
#print axioms orbit_degree
#print axioms integer_height

end BoundaryOrders
