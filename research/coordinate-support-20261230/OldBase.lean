import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace OldBase

theorem norm (j l k d e : ℤ) (hv : -l*j+k*(d-1)=d*(-l+k-1-e)+d-1) :
    d*e=(j-d)*l+k-1 := by linarith

theorem firstExponent (k h d b : ℤ) (hk : k>0) (hh : h≥0)
    (hd : d≥0) (hb : b≥0) (he : -k*h-d*b≥0) : h=0 ∧ d*b=0 := by
  have hm := mul_nonneg hd hb
  have hn := mul_nonneg hk.le hh
  have h0 : k*h=0 := by linarith
  exact ⟨(mul_eq_zero.mp h0).resolve_left hk.ne',by linarith⟩

theorem secondExponent (l h k b : ℤ) (hl : l>0) (hh : h≥0)
    (hk : k>0) (hb : b≥0) (he : -l*h-k*b=0) : h=0 ∧ b=0 := by
  have u := mul_nonneg hl.le hh
  have v := mul_nonneg hk.le hb
  exact ⟨(mul_eq_zero.mp (show l*h=0 by linarith)).resolve_left hl.ne',
    (mul_eq_zero.mp (show k*b=0 by linarith)).resolve_left hk.ne'⟩

theorem negativeK (j k l : ℤ) (hj : 1≤j) (hk : k≤ -2) (hl : l<0) :
    k-1+(j-1)*l<0 := by nlinarith

theorem simpleDegree (d h : ℤ) (hd : d≥1) (hh : h≥1) (he : d*h=1) :
    d=1 ∧ h=1 := by constructor <;> nlinarith

theorem descend (j l d b u : ℤ) (h : j*b+d*u=1)
    (h2 : d ∣ l*j) : d ∣ l := by
  obtain ⟨z,hz⟩ := h2
  refine ⟨z*b+l*u,?_⟩
  linear_combination b*hz - l*h

theorem determinant (l d k : ℤ) (hd : d=0) (hk : 1≤k)
    (he : l*d=k^2-1) : k=1 := by
  rw [hd] at he
  nlinarith

theorem squareLimit (j l r : ℤ) (hl : 0<l) (hr : 2*l≤r)
    (he : r≤l*(j-2)) (hodd : j%2=1) : 3≤j-2 := by
  have h1 : 2 ≤ j-2 := by
    by_contra hh
    nlinarith
  omega

theorem firstAxis (k l s m a b : ℤ) (hk : k≥1) (hl : l≥1)
    (hs : s≥1) (hm : m≥1) (he : a*l=(k+1)*b)
    (h : m*s*l≤b) : m*s*k<a := by
  have hm0 : 0<m*s := mul_pos (by omega) (by omega)
  have h1 := mul_le_mul_of_nonneg_left h (show 0≤k+1 by omega)
  apply lt_of_mul_lt_mul_right _ (show 0≤l by omega)
  have h2 : 0<m*s*l := mul_pos hm0 (by omega)
  linarith

theorem oneAxis (m s l : ℤ) (hm : m≥1) (hs : s≥1) (hl : l≥1)
    (h : m*s*l=1) : m=1 ∧ s=1 ∧ l=1 := by
  have h1 : m*s≥1 := by nlinarith
  obtain ⟨u,v⟩ := simpleDegree _ _ h1 hl h
  obtain ⟨w,z⟩ := simpleDegree _ _ hm hs u
  exact ⟨w,z,v⟩

theorem torus (k j : ℤ) (hk : 0≤k) (hj : 1≤j) (he : 1=k-1+(j-1)*1) :
    (k=0 ∧ j=3) ∨ (k=1 ∧ j=2) ∨ (k=2 ∧ j=1) := by omega

theorem topDegree (h : ℤ) : (3*h+1)+h=4*h+1 ∧ (3*h+1)-h=2*h+1 := by omega

#print axioms norm
#print axioms firstExponent
#print axioms secondExponent
#print axioms negativeK
#print axioms simpleDegree
#print axioms descend
#print axioms determinant
#print axioms squareLimit
#print axioms firstAxis
#print axioms oneAxis
#print axioms torus
#print axioms topDegree

end OldBase
