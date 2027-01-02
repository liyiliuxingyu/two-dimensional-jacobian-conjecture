import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Data.Fintype.BigOperators
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
open Matrix IsLocalRing

namespace LiftSystems

variable {V K W : Type*} [CommRing V] [IsLocalRing V] [Field K] [CommRing W]
variable {n : Type*} [Fintype n] [DecidableEq n]

theorem liftDet (A : Matrix n n V)
    (h : ((residue V).mapMatrix A).det ≠ 0) : IsUnit A.det := by
  rw [←residue_ne_zero_iff_isUnit, RingHom.map_det]
  exact h

theorem liftMatrix (A : Matrix n n V)
    (h : ((residue V).mapMatrix A).det ≠ 0) : IsUnit A :=
  (isUnit_iff_isUnit_det A).mpr (liftDet A h)

theorem unitOver (A : Matrix n n V) (f : V →+* W)
    (h : ((residue V).mapMatrix A).det ≠ 0) : IsUnit (f.mapMatrix A) :=
  (liftMatrix A h).map f.mapMatrix

theorem uniqueOver (A : Matrix n n V) (f : V →+* W)
    (h : ((residue V).mapMatrix A).det ≠ 0) (b : n → W) :
    ∃! x, (f.mapMatrix A) *ᵥ x = b := by
  have u := unitOver A f h
  have d := (isUnit_iff_isUnit_det (f.mapMatrix A)).mp u
  have e : (f.mapMatrix A) *ᵥ ((f.mapMatrix A)⁻¹ *ᵥ b) = b := by
    rw [mulVec_mulVec, mul_nonsing_inv _ d, one_mulVec]
  exact ⟨_,e,fun _ hx => mulVec_injective_of_isUnit u (hx.trans e.symm)⟩

theorem specialize (A : Matrix n n W) (f : W →+* K)
    (x b : n → W) (e : A *ᵥ x = b) :
    f.mapMatrix A *ᵥ (f ∘ x) = f ∘ b := by
  subst b
  funext i
  exact (f.map_mulVec A x i).symm

theorem mappedUnique (A : Matrix n n W) (f : W →+* K)
    (h : IsUnit A) (x b : n → W) (y : n → K)
    (e : A *ᵥ x = b) (g : f.mapMatrix A *ᵥ y = f ∘ b) :
    y=f ∘ x :=
  mulVec_injective_of_isUnit (h.map f.mapMatrix)
    (g.trans (specialize A f x b e).symm)

theorem noKernel (A : Matrix n n V) (f : V →+* K)
    (h : ((residue V).mapMatrix A).det ≠ 0) (x : n → K)
    (e : f.mapMatrix A *ᵥ x = 0) : x = 0 :=
  mulVec_injective_of_isUnit (unitOver A f h)
    (e.trans (mulVec_zero (f.mapMatrix A)).symm)

def columns (a y r : K) : Fin 7 → K :=
  ![a^6,a^4*y,a^2*y^2,y^3,a^3*r,a*y*r,r^2]

theorem purePowers (a y r : K) (e : columns a y r = 0) :
    a=0 ∧ y=0 ∧ r=0 := by
  have h₁ : a^6=0 := congrFun e 0
  have h₂ : y^3=0 := congrFun e 3
  have h₃ : r^2=0 := congrFun e 6
  exact ⟨eq_zero_of_pow_eq_zero h₁, eq_zero_of_pow_eq_zero h₂,
         eq_zero_of_pow_eq_zero h₃⟩

theorem zeroParameters (A : Matrix (Fin 7) (Fin 7) V) (f : V →+* K)
    (h : ((residue V).mapMatrix A).det ≠ 0) (a y r : K)
    (e : f.mapMatrix A *ᵥ columns a y r = 0) : a=0 ∧ y=0 ∧ r=0 :=
  purePowers a y r (noKernel A f h _ e)

theorem impossible (A : Matrix (Fin 7) (Fin 7) V) (f : V →+* K)
    (h : ((residue V).mapMatrix A).det ≠ 0) (a y r C u v w z : K)
    (e : f.mapMatrix A *ᵥ columns a y r = 0)
    (hc : C=u*a^4+v*a^2*y+w*y^2+z*a*r) (hn : C ≠ 0) : False := by
  obtain ⟨ha,hy,hr⟩ := zeroParameters A f h a y r e
  apply hn
  rw [hc,ha,hy,hr]
  simp

theorem sexticSupport (i j l : ℕ) (w : i+2*j+3*l=6) :
    (i=6 ∧ j=0 ∧ l=0) ∨ (i=4 ∧ j=1 ∧ l=0) ∨ (i=2 ∧ j=2 ∧ l=0) ∨
    (i=0 ∧ j=3 ∧ l=0) ∨ (i=3 ∧ j=0 ∧ l=1) ∨ (i=1 ∧ j=1 ∧ l=1) ∨
    (i=0 ∧ j=0 ∧ l=2) := by omega

theorem quarticSupport (i j l : ℕ) (w : i+2*j+3*l=4) :
    (i=4 ∧ j=0 ∧ l=0) ∨ (i=2 ∧ j=1 ∧ l=0) ∨ (i=0 ∧ j=2 ∧ l=0) ∨
    (i=1 ∧ j=0 ∧ l=1) := by omega

#print axioms liftDet
#print axioms liftMatrix
#print axioms unitOver
#print axioms uniqueOver
#print axioms specialize
#print axioms mappedUnique
#print axioms noKernel
#print axioms purePowers
#print axioms zeroParameters
#print axioms impossible
#print axioms sexticSupport
#print axioms quarticSupport

end LiftSystems
