import Mathlib.RingTheory.Polynomial.Resultant.Basic

namespace SpecializeResult
open Polynomial

variable {R K F : Type*} [CommRing R] [Field K] [Field F]

theorem preserve (f g : K[X]) {n : ℕ} (hn : g.natDegree ≤ n)
    (hf : f ≠ 0) (hc : IsCoprime f g) :
    f.resultant g f.natDegree n ≠ 0 := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hn
  rw [resultant_add_right_deg f g f.natDegree g.natDegree k le_rfl]
  exact mul_ne_zero (pow_ne_zero k (leadingCoeff_ne_zero.mpr hf)) (resultant_ne_zero f g hc)

theorem detected (f g : R[X]) (φ : R →+* K) {m n : ℕ}
    (hm : (f.map φ).natDegree=m) (hn : g.natDegree ≤ n)
    (hf : f.map φ ≠ 0) (hc : IsCoprime (f.map φ) (g.map φ)) :
    f.resultant g m n ≠ 0 := by
  subst m
  intro h
  have h' := preserve (f.map φ) (g.map φ) (natDegree_map_le.trans hn) hf hc
  rw [resultant_map_map,h,map_zero] at h'
  exact h' rfl

theorem rootForcesZero (f g : R[X]) {m n : ℕ}
    (hf : f.natDegree ≤ m) (hg : g.natDegree ≤ n) (hm : m ≠ 0 ∨ n ≠ 0)
    (ι : R →+* F) (x : F) (h1 : (f.map ι).eval x=0) (h2 : (g.map ι).eval x=0) :
    ι (f.resultant g m n) = 0 := by
  obtain ⟨p,q,_,_,e⟩ := exists_mul_add_mul_eq_C_resultant f g hf hg hm
  have h := congrArg (fun v : R[X] => (v.map ι).eval x) e
  simpa [eval_mul,h1,h2] using h.symm

theorem liftCoprime (f g : R[X]) (φ : R →+* K) (ι : R →+* F)
    (hi : Function.Injective ι) {m n : ℕ}
    (hf : f.natDegree ≤ m) (hg : g.natDegree ≤ n)
    (hd : (f.map φ).natDegree=m) (hm : m ≠ 0)
    (hc : IsCoprime (f.map φ) (g.map φ)) (x : F)
    (h1 : (f.map ι).eval x=0) (h2 : (g.map ι).eval x=0) : False := by
  have hn : f.map φ ≠ 0 := by
    intro h
    rw [h,natDegree_zero] at hd
    exact hm hd.symm
  apply detected f g φ hd hg hn hc
  apply hi
  rw [map_zero]
  exact rootForcesZero f g hf hg (Or.inl hm) ι x h1 h2

#print axioms preserve
#print axioms detected
#print axioms rootForcesZero
#print axioms liftCoprime

end SpecializeResult
