import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace PrimitiveChoice

theorem atMostOnePole (e n d : ℤ) (hd : d=e-n) (hn : e-1≤d) : n≤1 := by omega

theorem integralPhase (m r w R s k : ℤ) (hr : 0<r)
    (hm : m=r*(s-R*k)) (h : m*w=r*R) : (s-R*k)*w=R := by
  apply mul_left_cancel₀ hr.ne'
  rw [← mul_assoc, ← hm, h]

theorem horizontalOne (s R w k A c : ℤ)
    (h : (s-R*k)*w=R) (he : R*A-s*c=1)
    (hpos : 0<s-R*k) : s-R*k=1 := by
  have ht : (s-R*k) ∣ (1 : ℤ) := by
    refine ⟨w*(A-k*c)-c, ?_⟩
    linear_combination -he-(A-k*c)*h
  exact le_antisymm (Int.le_of_dvd (by decide) ht) (by omega)

theorem correction (s R k A c l C : ℤ)
    (he : s*c=R*A-1) (hl : l=s-R*k) (hc : C=A-k*c) :
    l*c=R*C-1 := by
  linear_combination he+c*hl-R*hc

theorem branchReduced (w s c e : ℤ)
    (h : c*w+s-1=s*e) : w*c-s*(e-1)=1 := by
  linear_combination h

theorem forcedBranch (w s C p : ℤ) (h : C*w+s-1=s*p)
    (hw : w=s) : s ∣ (1 : ℤ) := by
  refine ⟨C+1-p, ?_⟩
  linear_combination -h+C*hw

theorem survivingPower (m A u a : ℚ) (h : m=A*u) :
    (m-a)*u + a*u=A*u^2 := by
  linear_combination u*h

theorem distanceRatio (d E b x : ℚ) :
    (d-x)*E - d*(E-b*x) = x*(b*d-E) := by ring

theorem downwardShift (d E b x : ℚ)
    (hx : 0<x) (hb : b*d<E) : (d-x)*E < d*(E-b*x) := by
  linarith [distanceRatio d E b x, mul_neg_of_pos_of_neg hx (sub_neg.mpr hb)]

theorem upperShift (d E b x : ℚ)
    (hx : 0<x) (hb : E<b*d) : d*(E-b*x) < (d-x)*E := by
  linarith [distanceRatio d E b x, mul_pos hx (sub_pos.mpr hb)]

theorem heightShift (K N s : ℤ) (h : (K-1)*N < s) (hs : s ≤ K*N) :
    0 ≤ K*N-s ∧ K*N-s < N := by
  constructor <;> linarith

theorem shortWeight (N K s e j : ℤ) (hN : 0<N)
    (h : (K-1)*N<s) (he : 1-K≤e) (hj : 0≤j) :
    -s<N*e+j := by
  linarith [mul_le_mul_of_nonneg_left he hN.le]

theorem boundedShort (s a : ℤ) (hs : 0<s) (ha : -s<a) (hd : s ∣ a) :
    0≤a := by
  obtain ⟨l,rfl⟩ := hd
  by_contra h
  have hl : l < 0 := lt_of_not_ge (fun hp => h (mul_nonneg hs.le hp))
  have hp : l ≤ -1 := by omega
  linarith [mul_le_mul_of_nonneg_left hp hs.le]

theorem principalWeight (K N s : ℤ) :
    -K*N+(K*N-s) = -s := by ring

theorem sliceDimension (K N s q R d l : ℤ) (h : N=s*q+R) (hdiv : K*R=s*l+d) :
    K*N=s*(K*q+l)+d := by
  linear_combination K*h+hdiv

#print axioms atMostOnePole
#print axioms integralPhase
#print axioms horizontalOne
#print axioms correction
#print axioms branchReduced
#print axioms forcedBranch
#print axioms survivingPower
#print axioms distanceRatio
#print axioms downwardShift
#print axioms upperShift
#print axioms heightShift
#print axioms shortWeight
#print axioms boundedShort
#print axioms principalWeight
#print axioms sliceDimension

end PrimitiveChoice
