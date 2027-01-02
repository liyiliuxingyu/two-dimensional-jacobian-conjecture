import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Coincidence

theorem conductor (q : ℤ) :
    (4*(2*q+1)-4)*(6*(2*q+1)-2)-3*(4*(2*q+1)-3)-(4*(2*q+1)-1)
      = 96*q^2-6 := by ring

theorem tangentDegree (q : ℤ) :
    (4*(2*q+1)-4)*(4*(2*q+1)+1)+3*(6-6*(2*q+1))=64*q^2+4*q := by ring

theorem changeProjection (I m r a b : ℤ) :
    I-a*b+(a-m)*b+(b-r)*a=I-m*r+(a-m)*(b-r) := by ring

theorem lowerBudget (q D I T Z : ℝ)
    (hc : D+I=48*q^2-3) (hz : I-T ≤ Z) (hu : Z=32*q^2+2*q) :
    16*q^2-2*q-3 ≤ D+T := by linarith

theorem endDegree (q : ℝ) :
    (2*q+1)+1/2+(q+3/4)+(q+1/4)-(1+2+3+4)=4*q-15/2 := by ring

theorem finiteBound (q b X : ℝ) (hb : 1 ≤ b)
    (he : b-7/2-5+X ≤ 4*q-15/2) :
    X ≤ 4*q+1-b ∧ X ≤ 4*q := by constructor <;> linarith

theorem oddSingle (m : ℕ) :
    -5+((m:ℤ)-4) ≤ (m:ℤ)/2+((m:ℤ)+1)/2-8 := by omega

theorem oddDouble (m r : ℕ) :
    -5+((m:ℤ)-4)+(r-4) ≤
      (m:ℤ)/2+((m:ℤ)+1)/2+(r:ℤ)/2+((r:ℤ)+1)/2-9 := by omega

theorem cluster (r a b R : ℝ) (hr : 1 ≤ r) (ha : 0 ≤ a)
    (hl : a ≤ 3*r) (hb : 0 ≤ b) (hu : r ≤ R) :
    (r+a+b)*(r+a+b-1) ≤ 16*(r*(r-1))+4*a+(8*R-1)*b+b^2 := by
  have ha1 := mul_nonneg ha (sub_nonneg.mpr hl)
  have ha2 := mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hr)
  have ha3 := mul_nonneg (show 0 ≤ 4*R-(r+a) by linarith) hb
  linarith

open Finset
variable {ι : Type*}

theorem sumSquares (S : Finset ι) (b : ι → ℝ)
    (h : ∀ i ∈ S, 0 ≤ b i) : ∑ i ∈ S, (b i)^2 ≤ (∑ i ∈ S, b i)^2 := by
  rw [sq (∑ i ∈ S, b i),sum_mul]
  apply sum_le_sum
  intro i hi
  rw [sq]
  exact mul_le_mul_of_nonneg_left (single_le_sum h hi) (h i hi)

theorem total (S : Finset ι) (r a b : ι → ℝ) (R H q D : ℝ)
    (hr : ∀ i ∈ S, 1 ≤ r i) (ha : ∀ i ∈ S, 0 ≤ a i)
    (hb : ∀ i ∈ S, 0 ≤ b i) (hl : ∀ i ∈ S, a i ≤ 3*r i)
    (hu : ∀ i ∈ S, r i ≤ R)
    (he : ∑ i ∈ S, r i*(r i-1)=2*H) (hd : ∑ i ∈ S, b i = D)
    (hq : ∑ i ∈ S, a i = 6*q-D) :
    ∑ i ∈ S, (r i+a i+b i)*(r i+a i+b i-1)
      ≤ 32*H+24*q+(8*R-5)*D+D^2 := by
  have h := sum_le_sum (s:=S) fun i hi =>
    cluster (r i) (a i) (b i) R (hr i hi) (ha i hi) (hl i hi) (hb i hi) (hu i hi)
  simp only [sum_add_distrib,←mul_sum,he,hd,hq] at h
  have hh := sumSquares S b hb
  rw [hd] at hh
  linarith

theorem finalBound (q D R H : ℝ) (h0 : 0 ≤ D) (h1 : D ≤ 4*q)
    (hr : 1 ≤ R)
    (h : 2*(16*q^2-2*q-3) ≤ 32*H+24*q+(8*R-5)*D+D^2) :
    8*q^2-4*q-3 ≤ 16*H+16*q*R := by
  linarith [mul_nonneg (show 0 ≤ 4*q-D by linarith)
    (show 0 ≤ 8*R-5+D+4*q by linarith)]

theorem parameterBound (q R H z : ℝ) (hq : 0 ≤ q)
    (hz : 0 ≤ z) (he : 2*H=z*(z+1)) (hR : R*(R-1) ≤ 2*H)
    (h : 8*q^2-4*q-3 ≤ 16*H+16*q*R) :
    2*q^2-3/2*q-1/8 ≤ (z+q+1/2)^2 := by
  have hl : R ≤ z+1 := by
    by_contra! hc
    have hh := mul_pos (sub_pos.mpr hc) (show 0 < R+z by linarith)
    linarith
  linarith [mul_le_mul_of_nonneg_left hl hq]

#print axioms conductor
#print axioms tangentDegree
#print axioms changeProjection
#print axioms lowerBudget
#print axioms endDegree
#print axioms finiteBound
#print axioms oddSingle
#print axioms oddDouble
#print axioms cluster
#print axioms sumSquares
#print axioms total
#print axioms finalBound
#print axioms parameterBound

end Coincidence
