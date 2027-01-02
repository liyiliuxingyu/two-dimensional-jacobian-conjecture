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

namespace WeightEleven

variable {V K : Type*} [CommRing V] [IsLocalRing V] [Field K]
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem gaugeKernel (D D' u v i : K) (h : i=u-v) :
    (u-i)*D*D'-v*D'*D=0 := by rw [h]; ring

theorem gaugeUnique (f w g z : K) (h : g=1)
    (hw : f+w*g=0) (hz : f+z*g=0) : w=z := by
  rw [h,mul_one] at hw hz
  exact add_left_cancel (hw.trans hz.symm)

theorem ringLift (A : Matrix ι ι V) (f : V →+* K)
    (h : ((residue V).mapMatrix A).det ≠ 0) (x : ι → K)
    (e : f.mapMatrix A *ᵥ x = 0) : x=0 := by
  have hu : IsUnit A.det := by
    rw [←residue_ne_zero_iff_isUnit,RingHom.map_det]
    exact h
  have hA : IsUnit (f.mapMatrix A) := ((isUnit_iff_isUnit_det A).mpr hu).map f.mapMatrix
  exact mulVec_injective_of_isUnit hA (e.trans (mulVec_zero _).symm)

theorem indices (i j k l : ℕ) (h : i+2*j+3*k+5*l=7) :
    1 ≤ i ∨ (j=2 ∧ k=1 ∧ l=0) ∨ (j=1 ∧ k=0 ∧ l=1) := by omega

theorem degreeEleven (i j k l : ℕ) (h : i+2*j+3*k+5*l=11) (z : i=0) :
    (j=4 ∧ k=1 ∧ l=0) ∨ (j=1 ∧ k=3 ∧ l=0) ∨
    (j=3 ∧ k=0 ∧ l=1) ∨ (j=0 ∧ k=2 ∧ l=1) := by omega

theorem obstruction (x y B b : K) (hx : x^11=0)
    (hy : y^4*B=0) (hb : y^3*b=0) :
    x=0 ∧ y^2*B=0 ∧ y*b=0 := by
  refine ⟨eq_zero_of_pow_eq_zero hx, ?_⟩
  by_cases h : y=0
  · simp [h]
  · have u := (mul_eq_zero.mp hy).resolve_left (pow_ne_zero _ h)
    have v := (mul_eq_zero.mp hb).resolve_left (pow_ne_zero _ h)
    simp [u,v]

theorem impossible (x y B b C a d g : K)
    (hx : x^11=0) (hy : y^4*B=0) (hb : y^3*b=0)
    (he : C=x*g+a*(y^2*B)+d*(y*b)) (hn : C ≠ 0) : False := by
  obtain ⟨x0,u,v⟩ := obstruction x y B b hx hy hb
  apply hn
  rw [he,x0,u,v]; ring

theorem viaMatrix (A : Matrix (Fin 24) (Fin 24) V) (f : V →+* K)
    (h : ((residue V).mapMatrix A).det ≠ 0) (z : Fin 24 → K)
    (e : f.mapMatrix A *ᵥ z = 0) (x y B b C a d g : K)
    (p : z 0=x^11) (q : z 10=y^4*B) (r : z 19=y^3*b)
    (he : C=x*g+a*(y^2*B)+d*(y*b)) (hn : C ≠ 0) : False := by
  have h0 := ringLift A f h z e
  subst z
  exact impossible x y B b C a d g p.symm q.symm r.symm he hn

theorem onlyOne (y B b : K) (h : y^4*B=0) (g : y^3*b=0)
    (r : B^2*b=0) :
    (B=0 ∧ b=0) ∨ (y=0 ∧ b=0) ∨ (y=0 ∧ B=0) := by
  by_cases hy : y=0
  · rcases mul_eq_zero.mp r with hB|hb
    · exact Or.inr (Or.inr ⟨hy,eq_zero_of_pow_eq_zero hB⟩)
    · exact Or.inr (Or.inl ⟨hy,hb⟩)
  exact Or.inl ⟨(mul_eq_zero.mp h).resolve_left (pow_ne_zero _ hy),
      (mul_eq_zero.mp g).resolve_left (pow_ne_zero _ hy)⟩

theorem pure (x c : K) (j : ℕ) (hc : c ≠ 0) (h : c*x^j=0) : x=0 :=
  eq_zero_of_pow_eq_zero ((mul_eq_zero.mp h).resolve_left hc)

theorem allZero (x y B b c d k : K) (hx : x^11=0)
    (hy : y^4*B=0) (hb : y^3*b=0) (hr : B^2*b=0)
    (hc : c ≠ 0) (hd : d ≠ 0) (hk : k ≠ 0)
    (f : c*y^3+d*B^2=0) (q : y=0 → B=0 → k*b^2=0) :
    x=0 ∧ y=0 ∧ B=0 ∧ b=0 := by
  refine ⟨eq_zero_of_pow_eq_zero hx,?_⟩
  rcases onlyOne y B b hy hb hr with ⟨B0,b0⟩|⟨y0,b0⟩|⟨y0,B0⟩
  · rw [B0] at f
    simp at f
    exact ⟨(f.resolve_left hc),B0,b0⟩
  · rw [y0] at f
    simp at f
    exact ⟨y0,(f.resolve_left hd),b0⟩
  · exact ⟨y0,B0,pure b k 2 hk (q y0 B0)⟩

theorem weightFiveSubset : ∀ i : Fin 9, ∀ j : Fin 6, i.val+j.val>0 →
    (12*i.val+31*4-19*j.val)%31 ≠ 0 := by decide +kernel

#print axioms gaugeKernel
#print axioms gaugeUnique
#print axioms ringLift
#print axioms indices
#print axioms degreeEleven
#print axioms obstruction
#print axioms impossible
#print axioms viaMatrix
#print axioms onlyOne
#print axioms pure
#print axioms allZero
#print axioms weightFiveSubset

end WeightEleven
