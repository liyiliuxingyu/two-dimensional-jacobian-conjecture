import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.LinearCombination

namespace DetectedMinor
open Matrix

variable {R K F : Type*} [CommRing R] [Field K] [Field F]
variable {ι : Type*} [DecidableEq ι] [Fintype ι]

theorem lift (M : Matrix ι ι R) (φ : R →+* K) (σ : R →+* F)
    (hi : Function.Injective σ) (hd : (φ.mapMatrix M).det ≠ 0) :
    (σ.mapMatrix M).det ≠ 0 := by
  rw [← RingHom.map_det] at hd ⊢
  intro h
  have hm : M.det=0 := hi (h.trans (map_zero σ).symm)
  exact hd (by rw [hm,map_zero])

theorem noKernel (A : Matrix ι ι F) (hd : A.det ≠ 0) (v : ι → F)
    (hv : A *ᵥ v = 0) : v=0 := by
  have hu : IsUnit A := (isUnit_iff_isUnit_det A).mpr (isUnit_iff_ne_zero.mpr hd)
  apply mulVec_injective_iff_isUnit.mpr hu
  rw [hv,mulVec_zero]

theorem forceTop (M : Matrix ι ι R) (φ : R →+* K) (σ : R →+* F)
    (hi : Function.Injective σ) (hd : (φ.mapMatrix M).det ≠ 0)
    (v : ι → F) (hv : (σ.mapMatrix M) *ᵥ v = 0)
    (i : ι) (b : F) (k : ℕ) (he : v i=b^k) : b=0 := by
  by_contra hb
  have h := noKernel _ (lift M φ σ hi hd) v hv
  exact pow_ne_zero k hb (he.symm.trans (congrFun h i))

theorem divideRow (t a b c d : F) (ht : t ≠ 0) (ha : a=0) (hb : b=0)
    (h : t*d=a-c*b) : d=0 := by
  rw [ha,hb,mul_zero,sub_zero] at h
  exact (mul_eq_zero.mp h).resolve_left ht

theorem thirdRow (t z x y u A B C V : F) (ht : t ≠ 0)
    (hz : z=0) (hx : x=0) (hy : y=0) (hu : u=0)
    (h : t*V=z-A*x-B*y-C*u) : V=0 := by
  rw [hz,hx,hy,hu,mul_zero,mul_zero,mul_zero,sub_zero,sub_zero,sub_zero] at h
  exact (mul_eq_zero.mp h).resolve_left ht

theorem joinKernel {I J B Z : Type*}
    (c : B → Z → I)
    (inKernel : (I → K) → Prop) (basis : (J → K) → I → K)
    (gen : ∀ f, inKernel f → ∃ v, basis v=f)
    (zero : basis 0=0)
    (full : ∀ v : B → J → K, (∀ i j k,
              basis (v i) (c j k)=basis (v j) (c i k)) → v=0)
    (u : B → I → K) (hu : ∀ i, inKernel (u i))
    (he : ∀ i j k, u i (c j k)=u j (c i k)) : u=0 := by
  choose v hv using fun i => gen (u i) (hu i)
  have h : v=0 := by
    apply full
    intro i j k
    rw [hv,hv]
    exact he i j k
  funext i
  rw [← hv i,h]
  exact zero

theorem overlap (a b x : F) : a*(b*x)=b*(a*x) := by
  rw [← mul_assoc, mul_comm a b, mul_assoc]

theorem topNine (t : F) (ht : t≠0) : t^2*t^7≠0 :=
  mul_ne_zero (pow_ne_zero _ ht) (pow_ne_zero _ ht)

#print axioms lift
#print axioms noKernel
#print axioms forceTop
#print axioms divideRow
#print axioms thirdRow
#print axioms joinKernel
#print axioms overlap
#print axioms topNine

end DetectedMinor
