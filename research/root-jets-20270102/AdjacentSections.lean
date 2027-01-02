import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.RingTheory.Polynomial.Basic

open Polynomial

namespace AdjacentSections

variable {K : Type*} [Field K]

noncomputable def weighted (h U : K[X]) (b : K) : K[X] :=
  h * derivative U - C b * derivative h * U

theorem weightedShift (h U : K[X]) (b : K) :
    weighted h (h*U) (b+1) = h * weighted h U b := by
  unfold weighted
  rw [derivative_mul, map_add, map_one]
  ring

theorem removePrimitive (h U V : K[X]) (b a : K) (hv : weighted h V b = 1) :
    weighted h (U - C a * (h*V)) (b+1) = weighted h U (b+1) - C a * h := by
  have hs := weightedShift h V b
  rw [hv, mul_one] at hs
  calc
    _ = weighted h U (b+1) - C a * weighted h (h*V) (b+1) := by
      unfold weighted
      rw [map_sub, derivative_C_mul]
      ring
    _ = _ := by rw [hs]

theorem atRoot (h U : K[X]) (b c : K) (z : eval c h = 0) :
    eval c (weighted h U b) = -b * eval c (derivative h) * eval c U := by
  unfold weighted
  rw [eval_sub, eval_mul, z, zero_mul, eval_mul, eval_mul, eval_C]
  ring

theorem consecutive {k : ℕ} {H a t l : K} (nz : H ≠ 0)
    (s : l^k = H*a) (u : l^(k+1) = H*t) : t = a*l := by
  apply mul_left_cancel₀ nz
  rw [← u, pow_succ, s, mul_assoc]

theorem valueNe {k : ℕ} {H a l : K} (nz : l ≠ 0)
    (s : l^k = H*a) : a ≠ 0 := by
  intro hz
  exact pow_ne_zero k nz (by rw [s, hz, mul_zero])

theorem squareBound {D : ℕ} {T A P : K[X]} (ht : T.natDegree ≤ D+1)
    (ha : A.natDegree ≤ 1) (hp : P.natDegree ≤ 2*D) :
    (T^2 - A^2*P).natDegree ≤ 2*D+2 := by
  apply (natDegree_sub_le _ _).trans
  apply max_le
  · rw [natDegree_pow]
    omega
  · apply natDegree_mul_le.trans
    rw [natDegree_pow]
    omega

theorem squareIdentity {D : ℕ} {T A P : K[X]} (s : Finset K) (l : K → K)
    (ht : T.natDegree ≤ D+1) (ha : A.natDegree ≤ 1) (hp : P.natDegree ≤ 2*D)
    (big : 2*D+2 < s.card)
    (ta : ∀ c ∈ s, eval c T = eval c A * l c)
    (pv : ∀ c ∈ s, eval c P = l c ^ 2) : T^2 = A^2*P := by
  apply sub_eq_zero.mp
  apply eq_zero_of_natDegree_lt_card_of_eval_eq_zero' _ s _ ((squareBound ht ha hp).trans_lt big)
  intro c hc
  rw [eval_sub, eval_pow, eval_mul, eval_pow, ta c hc, pv c hc, mul_pow, sub_self]

theorem linearDivides {T A P : K[X]} (a : A ≠ 0) (ha : A.natDegree ≤ 1)
    (sq : T^2 = A^2*P) : A ∣ T := by
  by_cases h : A.natDegree = 0
  · have h' := eq_C_of_natDegree_eq_zero h
    have hn : A.coeff 0 ≠ 0 := C_ne_zero.mp (by rw [← h']; exact a)
    rw [h']
    exact (isUnit_C.mpr (isUnit_iff_ne_zero.mpr hn)).dvd
  · have one : A.natDegree = 1 := by omega
    apply (irreducible_of_natDegree_eq_one one).prime.dvd_of_dvd_pow (n:=2)
    rw [sq, pow_two, mul_assoc]
    exact dvd_mul_right _ _

theorem lowSection {D : ℕ} {T A P : K[X]} (s : Finset K) (l : K → K)
    (ht : T.natDegree ≤ D+1) (ha : A.natDegree ≤ 1) (hp : P.natDegree ≤ 2*D)
    (big : 2*D+2 < s.card)
    (an : ∀ c ∈ s, eval c A ≠ 0)
    (ta : ∀ c ∈ s, eval c T = eval c A * l c)
    (pv : ∀ c ∈ s, eval c P = l c ^ 2) :
    ∃ L : K[X], L.natDegree ≤ D ∧ L^2 = P ∧ ∀ c ∈ s, eval c L = l c := by
  have sq := squareIdentity s l ht ha hp big ta pv
  obtain ⟨c, hc⟩ := Finset.card_pos.mp (show 0 < s.card by omega)
  have a : A ≠ 0 := fun h => an c hc (by rw [h, eval_zero])
  obtain ⟨L, r⟩ := linearDivides a ha sq
  rw [r, mul_pow] at sq
  have le := mul_left_cancel₀ (pow_ne_zero 2 a) sq
  have dd : L.natDegree ≤ D := by
    rw [← le, natDegree_pow] at hp
    omega
  refine ⟨L, dd, le, ?_⟩
  intro z hz
  have eq := ta z hz
  rw [r, eval_mul] at eq
  exact mul_left_cancel₀ (an z hz) eq

theorem adjacentSection {D k : ℕ} {T A P : K[X]} (s : Finset K) (l H : K → K)
    (ht : T.natDegree ≤ D+1) (ha : A.natDegree ≤ 1) (hp : P.natDegree ≤ 2*D)
    (big : 2*D+2 < s.card) (hn : ∀ c ∈ s, H c ≠ 0) (ln : ∀ c ∈ s, l c ≠ 0)
    (av : ∀ c ∈ s, l c ^ k = H c * eval c A)
    (tv : ∀ c ∈ s, l c ^ (k+1) = H c * eval c T)
    (pv : ∀ c ∈ s, eval c P = l c ^ 2) :
    ∃ L : K[X], L.natDegree ≤ D ∧ L^2 = P ∧ ∀ c ∈ s, eval c L = l c := by
  apply lowSection s l ht ha hp big _ _ pv
  · exact fun c hc => valueNe (ln c hc) (av c hc)
  · exact fun c hc => consecutive (hn c hc) (av c hc) (tv c hc)

theorem largeCount {k D : ℕ} (hk : 3 ≤ k) (hd : 2 ≤ D) (extra : k ≠ 3 ∨ D ≠ 2) :
    2 * D + 2 < k*D := by
  rcases extra with h | h
  · have hh : 4 ≤ k := by omega
    nlinarith
  · nlinarith [show 3 ≤ D by omega]

theorem wronskianDerivative (h A : K[X]) :
    derivative (derivative A * h - A * derivative h) =
        derivative (derivative A) * h - A * derivative (derivative h) := by
  rw [map_sub, derivative_mul, derivative_mul]
  ring

theorem wronskianAtRoot {h A : K[X]} {a c : K} (ha : a ≠ 0)
    (w : derivative A * h - A * derivative h = C a) (r : eval c h = 0) :
    eval c (derivative (derivative h)) = 0 := by
  have d := wronskianDerivative h A
  rw [w, derivative_C] at d
  have atC := congrArg (eval c) d
  rw [eval_zero, eval_sub, eval_mul, r, mul_zero, eval_mul, zero_sub, eq_neg_iff_add_eq_zero,
    zero_add] at atC
  apply (mul_eq_zero.mp atC).resolve_left
  intro hA
  have ww := congrArg (eval c) w
  rw [eval_sub, eval_mul, r, mul_zero, eval_mul, hA, zero_mul, sub_self, eval_C] at ww
  exact ha ww.symm

theorem wronskianRoots {h A : K[X]} {a : K} (ha : a ≠ 0)
    (w : derivative A * h - A * derivative h = C a)
    (s : Finset K) (roots : ∀ c ∈ s, eval c h = 0)
    (card : h.natDegree = s.card) (many : 2 ≤ s.card) :
    derivative (derivative h) = 0 := by
  refine eq_zero_of_natDegree_lt_card_of_eval_eq_zero' _ s
    (fun c hc => wronskianAtRoot ha w (roots c hc)) ?_
  have h₁ := natDegree_derivative_le h
  have h₂ := natDegree_derivative_le (derivative h)
  omega

theorem secondNonzero [CharZero K] {h : K[X]} (many : 2 ≤ h.natDegree) :
    derivative (derivative h) ≠ 0 := by
  intro hz
  obtain ⟨n, hn⟩ : ∃ n : ℕ, h.natDegree = n+2 := ⟨h.natDegree-2, by omega⟩
  have hc := congrArg (fun p : K[X] => p.coeff n) hz
  change (derivative (derivative h)).coeff n = (0 : K[X]).coeff n at hc
  rw [coeff_derivative, coeff_derivative, coeff_zero, show n+1+1 = h.natDegree by omega,
    coeff_natDegree] at hc
  have nn : h.leadingCoeff ≠ 0 := by
    intro hh
    have he := leadingCoeff_eq_zero.mp hh
    rw [he, natDegree_zero] at many
    omega
  have nn1 : (n : K) + 1 ≠ 0 := by
    rw [← Nat.cast_succ]
    exact Nat.cast_ne_zero.mpr (by omega)
  have nn2 : ((n+1 : ℕ) : K) + 1 ≠ 0 := by
    rw [← Nat.cast_succ]
    exact Nat.cast_ne_zero.mpr (by omega)
  exact mul_ne_zero (mul_ne_zero nn nn2) nn1 hc

theorem noWronskian [CharZero K] {h A : K[X]} {a : K} (ha : a ≠ 0)
    (w : derivative A * h - A * derivative h = C a)
    (s : Finset K) (roots : ∀ c ∈ s, eval c h = 0)
    (card : h.natDegree = s.card) (many : 2 ≤ s.card) : False := by
  exact secondNonzero (h:=h) (by omega) (wronskianRoots ha w s roots card many)

#print axioms weightedShift
#print axioms removePrimitive
#print axioms atRoot
#print axioms consecutive
#print axioms valueNe
#print axioms squareBound
#print axioms squareIdentity
#print axioms linearDivides
#print axioms lowSection
#print axioms adjacentSection
#print axioms largeCount
#print axioms wronskianDerivative
#print axioms wronskianAtRoot
#print axioms wronskianRoots
#print axioms secondNonzero
#print axioms noWronskian

end AdjacentSections
