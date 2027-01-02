import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace RotationJets

theorem affineRemainder (R D e d a b : ℤ)
    (hr : R=d*a+e) (hh : 2*R-D+e-1=d*b) :
    D=3*e-1+d*(2*a-b) := by linear_combination 2*hr-hh

theorem centeredDivisor (d D k a b : ℤ) (hr : k*D=d*a)
    (hd : D+1=d*b) : d ∣ k := by
  exact ⟨k*b-a,by linear_combination k*hd-hr⟩

theorem centerImpossible (D R k a b : ℤ)
    (he : D=2*a) (hr : R=2*b+1) (hk : R=k*D) : False := by
  have h : 1=2*(k*a-b) := by linear_combination hk-hr+k*he
  omega

theorem thirdOrbit (A B : ℚ) (h : B^2=0) :
    (A+B)^2=A^2 := by
  have h0 : B=0 := by
    by_contra hh
    exact (pow_ne_zero 2 hh) h
  rw [h0,add_zero]

theorem dividePrimitive (h hp b q V Vp : ℚ) :
    h*(h*Vp+q*hp*V)-b*hp*h*V=h*(h*Vp-(b-q)*hp*V) := by ring

theorem upperCoefficient (j k q D : ℤ) (hu : j≤k*q+k-2)
    (hd : 1≤D) : j*D-k*D*q<k*D-1 := by
  linarith [mul_le_mul_of_nonneg_right hu (show 0≤D by omega)]

theorem jetPressure (j k q : ℤ) (hk : 3≤k)
    (hj : k*q≤j) : k*q<2*k+j-1 := by omega

theorem degreeComparison (q k D R : ℤ)
    (hR : R=k*D) : 2*R+(k*q-1)*D-q*R=2*R-D := by
  linear_combination -q*hR

theorem mediumIndex (k q : ℤ) (hk : 3≤k) : k*q+1≤k*q+k-2 := by omega

theorem terminalParameters (k a μ u v : ℤ)
    (hm : μ=3*k-1) (hu : u=k+a*μ) (hv : v=k-1+a*(μ-3)) :
    u-v=1+3*a ∧ v=(k-1)*(1+3*a)-a := by
  constructor
  · linear_combination hu-hv
  · linear_combination hv+a*hm

theorem inverseWidth (k a u d : ℤ)
    (hu : u=k+a*(3*k-1)) (hd : d=1+3*a) :
    u=k*d-a := by linear_combination hu-k*hd

theorem jointBound (k q u d a v : ℤ) (ha : 0≤a)
    (hd : d=1+3*a) (hu : u=k*d-a) (hv : v=(k-1)*d-a)
    (hq : q<3*v) : q*d+3*q*u<3*d*(k*q+k-1) := by
  have he : q*d+3*q*u-3*d*(k*q+k-1)=q-3*v-3*a := by
    linear_combination q*hd+3*q*hu+3*hv
  omega

theorem floorCount (d q u k n j : ℤ)
    (hd : 0<d) (hn : 3*n≤q) (hj : d*j≤q*u)
    (hc : q*d+3*q*u<3*d*(k*q+k-1)) :
    n+j≤k*q+k-2 := by
  by_contra! h
  linarith [mul_le_mul_of_nonneg_left hn hd.le,
    mul_le_mul_of_nonneg_left (show k*q+k-1≤n+j by omega) hd.le]

theorem endOfTable (m k v : ℤ) (hm : m=3*k*v) (hk : 3≤k) :
    m≤k*(3*v)+k-2 := by linarith

theorem localFactors (m v k μ n j t : ℤ)
    (hm : m=3*v*k) (hh : μ=3*k-1)
    (hl : (v-n)+(v*μ-j)≤t) :
    m-n-j≤t := by linarith [congrArg (v*·) hh]

theorem impossibleDegree (m k q n j t : ℤ)
    (hc : n+j≤k*q+k-2) (hl : m-n-j≤t)
    (hu : t≤m-k*q-k+1) : False := by omega

theorem distinctCenters (k m q t : ℤ) (hk : 3≤k)
    (hl : m-k*q-1≤t) (hu : t≤m-k*q-k+1) : False := by omega

theorem nontrivialTangent (z a : ℚ) (hz : z≠1) (h : z*a=a) :
    a=0 := by
  exact (mul_eq_zero.mp (show (z-1)*a=0 by linarith)).resolve_left (sub_ne_zero.mpr hz)

theorem vanishingJacobian (Fx Fy Gx Gy : ℚ) (hx : Gx=0) (hy : Gy=0) :
    Fx*Gy-Fy*Gx=0 := by rw [hx,hy];ring

#print axioms affineRemainder
#print axioms centeredDivisor
#print axioms centerImpossible
#print axioms thirdOrbit
#print axioms dividePrimitive
#print axioms upperCoefficient
#print axioms jetPressure
#print axioms degreeComparison
#print axioms mediumIndex
#print axioms terminalParameters
#print axioms inverseWidth
#print axioms jointBound
#print axioms floorCount
#print axioms endOfTable
#print axioms localFactors
#print axioms impossibleDegree
#print axioms distinctCenters
#print axioms nontrivialTangent
#print axioms vanishingJacobian

end RotationJets
