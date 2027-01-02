import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace LeadingQuartic
variable {K : Type*} [Field K] [CharZero K]

theorem rankEq (x y u : K)
    (hz : (1:K)/768*u=0)
    (hx : -240*x+30*y-5/36864*u=0)
    (hy : -1152*x+120*y-19/13824*u=0) :
    x=0 ∧ y=0 ∧ u=0 := by
  have hu : u=0 := by linear_combination 768*hz
  rw [hu,mul_zero,sub_zero] at hx hy
  exact ⟨by linear_combination (1/48)*hx-(1/192)*hy,
         by linear_combination (1/5)*hx-(1/24)*hy, hu⟩

theorem high (z p q b : K)
    (h : -4*z*144*p+3*18432*q=0) (g : p*q=b^4) :
    96*q=z*p ∧ z*p^2=96*b^4 := by
  constructor
  · linear_combination h/576
  · linear_combination 96*g-p*h/576

omit [CharZero K] in
theorem determinant (i z p q : K) (h : 96*q=z*p) :
    144*(2*i-4*z)*p-3*18432*q=144*(2*i-8*z)*p := by
  linear_combination -576*h

omit [CharZero K] in
theorem recursion (i z p q x y r s : K) (h : 96*q=z*p)
    (h1 : 144*(2*i-4*z)*x+3*18432*y=r) (h2 : q*x+p*y=s) :
    (144*(2*i-8*z)*p)*x=p*r-3*18432*s ∧
    (144*(2*i-8*z)*p)*y=144*(2*i-4*z)*s-q*r := by
  rw [← determinant i z p q h]
  constructor
  · linear_combination p*h1-3*18432*h2
  · linear_combination 144*(2*i-4*z)*h2-q*h1

theorem detUnit (i z : ℕ) (p : K) (hp : p ≠ 0) (hi : i < 2*z) :
    144*(2*(i:K)-8*(z:K))*p ≠ 0 := by
  refine mul_ne_zero (mul_ne_zero (by norm_num) (sub_ne_zero.mpr ?_)) hp
  exact_mod_cast (show 2*i ≠ 8*z by omega)

theorem normalInv (z b a : K) (ha : a^2=96/z) (hz : z≠0) (hb : b≠0) :
    (a*b^2)*(a/(96/z*b^2))=1 := by
  rw [← ha]
  have hp : a ≠ 0 := by
    intro h
    rw [h,zero_pow (by decide)] at ha
    exact div_ne_zero (by norm_num) hz ha.symm
  field_simp

theorem errorRange (z j : ℤ) (hj : 0≤j ∧ j<2*z) :
    2*z+5-j>0 ∧ 4*z+1-j>2*z ∧ 2*z-1-j≥0 ∧ 2*j<8*z := by omega

theorem dropDefect (d n : ℤ) (hd : d+n=12*(27+25)-2*12*12)
    (hn : 2*n≥24) (h : d≥324) : d=324 ∧ n=12 := by omega

#print axioms rankEq
#print axioms high
#print axioms determinant
#print axioms recursion
#print axioms detUnit
#print axioms normalInv
#print axioms errorRange
#print axioms dropDefect

end LeadingQuartic
