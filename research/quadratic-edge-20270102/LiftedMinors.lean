import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Data.Fintype.BigOperators
open Matrix

namespace LiftedMinors

def eq19 (a b : ZMod 19) : Bool := decide (a = b)

theorem read19 (a b : ZMod 19) (e : eq19 a b = true) : a=b :=
  of_decide_eq_true e

local instance nz19 : Nontrivial (ZMod 19) := ⟨⟨1,0, by decide⟩⟩


theorem detLift {n R L K : Type*} [Fintype n] [DecidableEq n]
    [CommRing R] [CommRing L] [Field K] (M : Matrix n n R)
    (σ : R →+* L) (ι : R →+* K) (hi : Function.Injective ι)
    (h : (σ.mapMatrix M).det ≠ 0) : (ι.mapMatrix M).det ≠ 0 := by
  rw [← RingHom.map_det] at h ⊢
  intro he
  have : M.det = 0 := hi (he.trans (map_zero ι).symm)
  exact h (by rw [this,map_zero])

theorem columnObstruction {n K : Type*} [Fintype n] [DecidableEq n] [Field K]
    (M : Matrix n n K) (h : M.det ≠ 0) (x : n → K)
    (e : M *ᵥ x = 0) (j : n) (hj : x j = 1) : False := by
  have hh : IsUnit M := (isUnit_iff_isUnit_det M).mpr (isUnit_iff_ne_zero.mpr h)
  have zero : x = 0 := mulVec_injective_of_isUnit hh (e.trans (mulVec_zero M).symm)
  rw [zero] at hj
  exact zero_ne_one hj

theorem reductionObstruction {n R L K : Type*} [Fintype n] [DecidableEq n]
    [CommRing R] [CommRing L] [Field K] (M : Matrix n n R)
    (σ : R →+* L) (ι : R →+* K) (hi : Function.Injective ι)
    (h : (σ.mapMatrix M).det ≠ 0) (x : n → K)
    (e : (ι.mapMatrix M) *ᵥ x = 0) (j : n) (hj : x j = 1) : False :=
  columnObstruction _ (detLift M σ ι hi h) x e j hj

theorem firstUnique {n K : Type*} [Fintype n] [DecidableEq n] [Field K]
    (M : Matrix n n K) (h : M.det ≠ 0) {x y : n → K}
    (e : M *ᵥ x = M *ᵥ y) : x = y :=
  mulVec_injective_of_isUnit ((isUnit_iff_isUnit_det M).mpr (isUnit_iff_ne_zero.mpr h)) e

theorem interpolate {K : Type*} [Field K] (a b c : K) :
    (a + b + c) - (a - b + c) = 2*b := by ring

theorem constantColumn {K : Type*} [Field K] (a b c : K) :
    (a + b + c) - b - c = a := by ring

def base10 : Matrix (Fin 10) (Fin 10) (ZMod 19) :=
  !![17, 0, 0, 0, 0, 8, 3, 0, 0, 0;
     0, 15, 0, 0, 0, 10, 3, 6, 0, 0;
     15, 17, 13, 0, 0, 7, 14, 17, 5, 9;
     18, 0, 15, 11, 0, 11, 0, 18, 13, 18;
     16, 9, 4, 13, 9, 17, 17, 12, 8, 16;
     17, 17, 0, 8, 11, 12, 3, 4, 14, 0;
     0, 8, 18, 10, 12, 13, 6, 8, 4, 8;
     0, 0, 18, 0, 1, 10, 2, 0, 0, 0;
     0, 0, 0, 9, 1, 0, 11, 10, 14, 9;
     0, 0, 0, 0, 0, 0, 0, 12, 12, 13]

def inv10 : Matrix (Fin 10) (Fin 10) (ZMod 19) :=
  !![10, 14, 16, 11, 1, 17, 7, 9, 15, 6;
     0, 18, 10, 15, 18, 12, 11, 17, 13, 6;
     6, 1, 17, 17, 4, 12, 8, 8, 13, 16;
     17, 4, 13, 0, 8, 2, 11, 0, 2, 11;
     10, 17, 8, 6, 17, 12, 11, 4, 17, 11;
     7, 17, 15, 6, 1, 6, 15, 8, 3, 17;
     1, 2, 15, 4, 17, 8, 9, 10, 2, 3;
     10, 5, 9, 17, 5, 13, 0, 12, 9, 9;
     6, 1, 8, 18, 6, 17, 0, 18, 7, 7;
     13, 12, 15, 13, 3, 3, 0, 3, 13, 16]

set_option maxHeartbeats 5000000 in
theorem product10 : inv10 * base10 = 1 := by
  have aux : ∀ i j : Fin 10, eq19 ((inv10 * base10) i j) ((1 : Matrix (Fin 10) (Fin 10) (ZMod 19)) i j) = true := by
    decide +kernel
  exact Matrix.ext (fun i j => read19 _ _ (aux i j))

theorem nonzero10 : base10.det ≠ 0 := det_ne_zero_of_left_inverse product10

def base7 : Matrix (Fin 7) (Fin 7) (ZMod 19) :=
  !![1, 17, 0, 0, 11, 15, 7;
     15, 18, 15, 0, 1, 8, 0;
     4, 0, 16, 13, 8, 0, 10;
     17, 14, 4, 14, 10, 9, 7;
     13, 18, 5, 8, 11, 16, 15;
     0, 4, 0, 15, 6, 8, 4;
     0, 0, 14, 1, 18, 8, 15]

def inv7 : Matrix (Fin 7) (Fin 7) (ZMod 19) :=
  !![2, 5, 6, 2, 16, 4, 10;
     0, 4, 3, 10, 15, 8, 18;
     17, 18, 18, 15, 1, 13, 18;
     1, 12, 9, 3, 13, 1, 8;
     4, 10, 7, 7, 9, 6, 10;
     9, 18, 2, 16, 14, 4, 15;
     15, 14, 1, 17, 4, 0, 2]

set_option maxHeartbeats 5000000 in
theorem product7 : inv7 * base7 = 1 := by
  have aux : ∀ i j : Fin 7, eq19 ((inv7 * base7) i j) ((1 : Matrix (Fin 7) (Fin 7) (ZMod 19)) i j) = true := by
    decide +kernel
  exact Matrix.ext (fun i j => read19 _ _ (aux i j))

theorem nonzero7 : base7.det ≠ 0 := det_ne_zero_of_left_inverse product7

#print axioms read19
#print axioms detLift
#print axioms columnObstruction
#print axioms reductionObstruction
#print axioms firstUnique
#print axioms interpolate
#print axioms constantColumn
#print axioms product10
#print axioms nonzero10
#print axioms product7
#print axioms nonzero7

end LiftedMinors
