import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace ResidualCount
variable {ι : Type*}
variable (v : Finset ι) (S n w : ι → ℤ)
variable {M l F T x y C G Z L W b g h a H : ℤ}

theorem eliminate (hL : l=M-T) (hW : W=T-F)
    (hG : Z-G=(M-2*T)*C+L)
    (hd : 2*g+2*G+2*L=2*h-l-b+2*W*C+F-a+H) :
    2*g+2*Z=2*h-l-b+2*(l-F)*C+F-a+H := by
  rw [hW] at hd
  rw [hL] at hd ⊢
  linarith

theorem pairCoeff (hL : l=M-T) (hW : W=T-F) :
    2*W*C+2*(M-2*T)*C=2*(l-F)*C := by
  rw [hL,hW]
  ring

theorem lowerGain (hG : Z-G=(M-2*T)*C+L) (h : G≤Z) :
    (2*T-M)*C≤L := by linarith

theorem eu (hM : 1+(v.card:ℤ)=M-∑ i ∈ v, (S i-1+w i)) :
    M=1+(∑ i ∈ v, S i)+∑ i ∈ v, w i := by
  rw [sum_add_distrib,sum_sub_distrib,sum_const,nsmul_eq_mul,mul_one] at hM
  omega

theorem weightedLower (hM : M=1+(∑ i ∈ v, S i)+∑ i ∈ v, w i)
    (hl : ∀ i ∈ v, n i ≤ w i) :
    1+∑ i ∈ v, (S i+n i)≤M := by
  rw [hM,sum_add_distrib]
  have := sum_le_sum hl
  omega

theorem byPoint (hM : M=1+(∑ i ∈ v, S i)+x+y) :
    M-(∑ i ∈ v, n i*S i)-x=1+(∑ i ∈ v, (1-n i)*S i)+y := by
  simp_rw [sub_mul,one_mul]
  rw [sum_sub_distrib]
  omega

theorem attained (hM : M=1+(∑ i ∈ v, S i)+x+y)
    (hs : ∀ i ∈ v, 0≤S i) (hn : ∀ i ∈ v, n i≤1)
    (hy : 0≤y) : 1≤M-(∑ i ∈ v, n i*S i)-x := by
  rw [byPoint v S n hM]
  have h : 0≤∑ i ∈ v, (1-n i)*S i :=
    sum_nonneg (fun i hi => mul_nonneg (sub_nonneg.mpr (hn i hi)) (hs i hi))
  omega

theorem meet (hM : M=1+x+y+W) (hw : 0≤W) (hc : 0≤C) :
    C≤(M-x-y)*C := by
  have := mul_nonneg hw hc
  rw [hM]
  linarith

#print axioms eliminate
#print axioms pairCoeff
#print axioms lowerGain
#print axioms eu
#print axioms weightedLower
#print axioms byPoint
#print axioms attained
#print axioms meet

end ResidualCount
