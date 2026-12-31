import Mathlib.RingTheory.IntegralClosure.IntegrallyClosed
import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace VertexDescent
open Polynomial

section
variable {R E : Type*} [CommRing R] [Field E] [Algebra R E]
  [IsFractionRing R E] [IsIntegrallyClosed R]

theorem rootBack (r : E) (f : R[X])
    (hf : f.Monic) (hr : aeval r f=0) :
    ∃ y : R, algebraMap R E y=r :=
  IsIntegrallyClosed.algebraMap_eq_of_integral (show IsIntegral R r from ⟨f,hf,hr⟩)

theorem powerBack (r : E) (c : R) (a : ℕ) (ha : 0<a)
    (hr : r^a = algebraMap R E c) : ∃ y : R, algebraMap R E y=r := by
  apply IsIntegrallyClosed.algebraMap_eq_of_integral
  exact IsIntegral.of_pow ha (by rw [hr]; exact isIntegral_algebraMap)

theorem vertexBack (r : E) (z : R) (a : ℕ) (f : R[X])
    (hf : f.Monic) (hr : aeval r f=0) :
    ∃ y : R, algebraMap R E y=algebraMap R E z+r^a := by
  obtain ⟨v,hv⟩ := rootBack r f hf hr
  exact ⟨z+v^a,by rw [map_add,map_pow,hv]⟩
end

section
variable {K : Type*} [Field K] [CharZero K]

theorem constantSlope (L A P : K[X]) (h : L*derivative A*P=1) :
    L.natDegree=0 ∧ A.natDegree=1 ∧ P.natDegree=0 := by
  have h1 := left_ne_zero_of_mul_eq_one h
  have h2 := right_ne_zero_of_mul_eq_one h
  obtain ⟨hL,hA⟩ := mul_ne_zero_iff.mp h1
  have hd := congrArg natDegree h
  rw [natDegree_mul h1 h2,natDegree_mul hL hA,natDegree_one,
      natDegree_derivative] at hd
  have hn : A.natDegree ≠ 0 := mt derivative_eq_zero.mpr hA
  omega
end

section
variable {K : Type*} [Field K]

theorem recover (w T z u r p l α β : K) (B : K → K) (a : ℕ)
    (hp : p ≠ 0) (hl : l ≠ 0) (ha : α ≠ 0)
    (hr : r=l*(w-B T)) (hu : u=p*r) (hz : z=α*T+β-r^a) :
    (z+(u/p)^a-β)/α = T ∧
    B ((z+(u/p)^a-β)/α) + (u/p)/l = w := by
  have h1 : u/p=r := (div_eq_iff hp).mpr (by rw [hu,mul_comm])
  have h2 : (z+(u/p)^a-β)/α=T := (div_eq_iff ha).mpr (by rw [h1,hz]; ring)
  have h3 : r/l=w-B T := (div_eq_iff hl).mpr (by rw [hr,mul_comm])
  exact ⟨h2,by rw [h2,h1,h3]; ring⟩
end

#print axioms rootBack
#print axioms powerBack
#print axioms vertexBack
#print axioms constantSlope
#print axioms recover

end VertexDescent
