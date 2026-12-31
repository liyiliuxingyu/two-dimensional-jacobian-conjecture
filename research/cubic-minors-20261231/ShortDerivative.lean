import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShortDerivative

theorem rootLength (D n : ℤ) (h : D ≥ 3*(n-1)+1) :
    3*(D-n) ≥ 2*(D-1) := by omega

theorem lowDegree (m d e k : ℤ)
    (hk : k=m/2) (hd : 2*e≤d) (he : 0<e) :
    2*((m-k)*d) ≤ (m+1)*d ∧ 2*(k*d+e) ≤ (m+1)*d := by
  constructor
  · nlinarith [show m≤2*k+1 by omega]
  · nlinarith [show 2*k≤m by omega]

theorem noOverlap (m d j : ℤ)
    (hm : m≥4) (hd : 0<d) (h : 2*(j+1)≤(m+1)*d) :
    3*j < 2*(m*d-1) := by nlinarith

theorem distinctDegrees (d e i h : ℤ)
    (h1 : 0<e) (h2 : e<d) : (1+i)*d-1 ≠ h*d+e-1 := by
  rcases le_or_gt (1+i) h with hl | hr
  · nlinarith
  · nlinarith [show 1+i≥h+1 by omega]

theorem leadingCoefficient (m d e : ℤ)
    (h1 : 0<e) (h2 : 2*e≤d) (hm : m≥4) : e-m*d<0 := by nlinarith

theorem residual {K : Type*} [CommRing K] (a b c q r s u : K) :
    (b*q+c)*r+a*u-r*b*(q+s)=r*c+a*u-r*b*s := by ring

theorem dicksonCubic {K : Type*} [CommRing K] (f g p : K) :
    (f+g)^3-3*p*(f+g)=(f^3+g^3)+3*(f*g-p)*(f+g) := by ring

theorem innerDifference (m d j : ℤ) (hm : 1<m)
    (hd : 0<d) (hj : 0<j) : d<(m-1)*d+j := by nlinarith

theorem rankSix {K : Type*} [Field K]
    (w u v a x z m q p : K) (hm : m≠0) (hq : q≠0) (hp : p≠0)
    (h1 : q*p*w=0)
    (h2 : m*u=0)
    (h3 : -m*q*p*v=0)
    (h4 : -(m^2)*a=0) (h5 : x=0) (h6 : z=0) :
    w=0 ∧ u=0 ∧ v=0 ∧ a=0 ∧ x=0 ∧ z=0 := by
  exact ⟨(mul_eq_zero.mp h1).resolve_left (mul_ne_zero hq hp),
    (mul_eq_zero.mp h2).resolve_left hm,
    (mul_eq_zero.mp h3).resolve_left (mul_ne_zero (mul_ne_zero (neg_ne_zero.mpr hm) hq) hp),
    (mul_eq_zero.mp h4).resolve_left (neg_ne_zero.mpr (pow_ne_zero 2 hm)),h5,h6⟩

#print axioms rootLength
#print axioms lowDegree
#print axioms noOverlap
#print axioms distinctDegrees
#print axioms leadingCoefficient
#print axioms residual
#print axioms dicksonCubic
#print axioms innerDifference
#print axioms rankSix

end ShortDerivative
