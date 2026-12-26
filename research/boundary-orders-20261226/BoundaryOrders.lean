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


section LocalNorm

theorem no_multiple_period {c k : ℤ} (hc : 1 ≤ c) (hk : 0 ≤ k)
    (he : c + k*(c-1) ≤ k) : c = 1 := by
  by_contra h
  have : 0 ≤ k * (c-2) := mul_nonneg hk (by omega)
  nlinarith

theorem marked_majority {A B : Finset ℕ} {p : ℕ → ℕ}
    (hp : ∀ i ∈ B, 1 ≤ p i)
    (he : A.card = 1 + ∑ i ∈ B, p i) : B.card < A.card := by
  have hl : ∑ _i ∈ B, (1:ℕ) ≤ ∑ i ∈ B, p i := Finset.sum_le_sum hp
  simp only [Finset.sum_const, smul_eq_mul, mul_one] at hl
  omega

theorem incompatible_majorities {n a b : ℕ}
    (ha : n < 2*a) (hb : n < 2*b) : n < a+b := by omega

theorem root_slope {M Φ h d : ℚ} (hp : 0 < Φ) (hm : 0 < M)
    (hh : 0 < h) (eq : d*Φ + M*h = 0) : d < 0 := by
  by_contra! hn
  have hm' := mul_pos hm hh
  have hd := mul_nonneg hn hp.le
  linarith

theorem preserve_ratio {M Φ h x y : ℚ} (eq : y*Φ = -M*h) :
    (h+x*y)*Φ = h*(Φ-x*M) := by
  linear_combination x * eq

theorem cannot_rejoin {d h x y : ℚ}
    (hd : h < d) (hx : 0 ≤ x) (hy : y < 0) : h + x*y < d+x := by
  nlinarith [mul_nonpos_of_nonneg_of_nonpos hx hy.le]

theorem min_weight {h u M V : ℚ}
    (hu : u = h*V) : (h*(-M))*V-u*(-M) = 0 := by
  rw [hu]
  ring

theorem weighted_flow {M V d t b : ℚ} :
    V*(t-b*M) - (t*d+b*V)*(-M) = t*(V+d*M) := by ring

theorem balance_at_vertex {s : Finset ℕ} {r φ H u : ℚ}
    {b j : ℕ → ℚ}
    (hr : r = φ*(u - ∑ i ∈ s, b i)) :
    r = (φ*u-H*(∑ i ∈ s, j i)) -
        ∑ i ∈ s, (φ*b i-H*j i) := by
  rw [hr, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  ring

theorem split_contribution {s : Finset ℕ} {r d φ b : ℚ}
    {m p : ℕ → ℚ}
    (hp : ∀ i ∈ s, p i * φ = d * m i)
    (hr : r = φ*(1-b+∑ i ∈ s, p i)) :
    r=(1-b)*φ+d*(∑ i ∈ s, m i) := by
  have e : (∑ i ∈ s, p i)*φ=d*(∑ i ∈ s, m i) := by
    rw [Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_congr rfl hp
  rw [hr, ← e]
  ring

theorem first_binary {x y f n R : ℤ}
    (hx : 0 < x) (hy : 0 < y) (hf : 0 < f) (hn : 1 ≤ n)
    (hr : R = n*(f+x+y)-(f+x)-(f+y)) (hp : 0 ≤ R) :
    2 ≤ n ∧ x + y ≤ R := by
  have h2 : 2 ≤ n := by
    by_contra ht
    have h1 : n=1 := by omega
    rw [h1] at hr
    omega
  refine ⟨h2, ?_⟩
  nlinarith [mul_nonneg (show 0 ≤ n-2 by omega) (show 0 ≤ f+x+y by omega)]

theorem two_orders_one_period {A n c l s : ℕ}
    (h : Nat.Coprime l s)
    (hl : A ∣ n*c*l) (hs : A ∣ n*c*s) :
    A ∣ n*c := by
  have he := Nat.dvd_gcd hl hs
  rw [Nat.gcd_mul_left, h.gcd_eq_one, mul_one] at he
  exact he

end LocalNorm

#print axioms degree_rows
#print axioms surplus_height
#print axioms positive_residual
#print axioms compensation
#print axioms vertical_line_poles
#print axioms full_orbit
#print axioms orbit_degree
#print axioms integer_height
#print axioms no_multiple_period
#print axioms marked_majority
#print axioms incompatible_majorities
#print axioms root_slope
#print axioms preserve_ratio
#print axioms cannot_rejoin
#print axioms min_weight
#print axioms weighted_flow
#print axioms balance_at_vertex
#print axioms split_contribution
#print axioms first_binary
#print axioms two_orders_one_period

end BoundaryOrders
