import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace NormProjection

theorem negativeFromL (k l d : ℤ) (hk : k≤ -2) (hl : l<0)
    (h : l*d=k^2-1) : d<0 := by
  by_contra hn
  have := mul_nonpos_of_nonpos_of_nonneg (le_of_lt hl) (le_of_not_gt hn)
  nlinarith

theorem positivePair (k l x y : ℤ) (hk : 1≤k) (hl : 1≤l)
    (hx : 0≤x) (hy : 0≤y) (hu : 0<x+y) : 0<k*x+l*y := by
  have := mul_le_mul_of_nonneg_right hk hx
  have := mul_le_mul_of_nonneg_right hl hy
  nlinarith

theorem normSupport (k d b h : ℤ) (hk : 1≤k) (hd : 0≤d)
    (hb : 0≤b) (hh : 0≤h) (hu : 0≤ -k*h-d*b) : h=0 ∧ d*b=0 := by
  have h1 := mul_le_mul_of_nonneg_right hk hh
  have h2 := mul_nonneg hd hb
  constructor <;> nlinarith

theorem normDegree (l j k d e : ℤ)
    (h : -l*j+k*(d-1)=d*(-l+k-1-e)+d-1) :
    d*e=(j-d)*l+k-1 := by linear_combination h

theorem noNegative (k l j : ℤ) (hk : k≤ -2) (hl : l<0) (hj : 1≤j) :
    k-1+(j-1)*l<0 := by
  have := mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hj) (le_of_lt hl)
  linarith

theorem squareCost (l j e : ℤ) (hl : 0<l) (he : 2*l≤e)
    (h : e=l*(j-2)) (hodd : ∃ r : ℤ, j=2*r+1) : 3≤j-2 := by
  obtain ⟨r,hr⟩ := hodd
  by_contra hn
  have h1 : j-2≤1 := by omega
  have := mul_le_mul_of_nonneg_left h1 (le_of_lt hl)
  linarith

theorem rootCount (e k j : ℤ) (he : 3≤j-2)
    (h : e=j-2) (hk : k≤2) : e≠k := by omega

theorem indices (k j n : ℤ) (hk : 0≤k) (hj : 1≤j)
    (he : k+j=3) (hn : n-j=1) :
    (k=2 ∧ j=1 ∧ n=2) ∨ (k=1 ∧ j=2 ∧ n=3) ∨ (k=0 ∧ j=3 ∧ n=4) := by omega

theorem minPair (a b : ℕ) (ha : 4≤a) (hb : 3≤b) (hs : a+b≤7) :
    a=4 ∧ b=3 := by omega

variable {R : Type*} [CommRing R]

theorem factorization (s t c d : R) (h : 5*c+2*d=0) :
    2*(c*(s^3*t+s*t^3)+d*s^2*t^2) = c*s*t*(s-2*t)*(2*s-t) := by
  linear_combination s^2*t^2*h

theorem jacobian (s t c d : R) :
    (c*(3*s^2*t+t^3)+2*d*s*t^2)*(s^2-2*s*t) -
      (c*(s^3+3*s*t^2)+2*d*s^2*t)*(2*s*t-t^2) =
    c*(s^4*t+s*t^4)-(5*c+2*d)*(s^3*t^2+s^2*t^3) := by ring

theorem slope (s : R) : (2*s)^4*s=8*(s^4*(2*s)) := by ring

#print axioms negativeFromL
#print axioms positivePair
#print axioms normSupport
#print axioms normDegree
#print axioms noNegative
#print axioms squareCost
#print axioms rootCount
#print axioms indices
#print axioms minPair
#print axioms factorization
#print axioms jacobian
#print axioms slope

end NormProjection
