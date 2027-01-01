import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace ResidualPowers

theorem shiftedWindow (c l h j a d x : ℚ) (hc : c=(j+h)*l)
    (hd : d=(j+h)*(a-l)) :
    (-j*l < x ∧ x ≤ d-j*a) ↔ (h*l < x+c ∧ x+c ≤ h*a) := by
  constructor <;> intro hyp <;> constructor <;> linarith

theorem strictTriangle (a j N Z l p s : ℚ) (hs : 0<s) (hn : 0<N)
    (hc : s*N*(p-l)=Z) :
    -j*l < a ↔ Z*j < s*(a+j*p)*N := by
  have he : s*(a+j*p)*N-Z*j=(s*N)*(a+j*l) := by
    linear_combination j*hc
  have hp : 0<s*N := mul_pos hs hn
  constructor
  · intro h
    linarith [mul_pos hp (show 0<a+j*l by linarith)]
  · intro h
    by_contra! hh
    linarith [mul_nonpos_of_nonneg_of_nonpos hp.le (show a+j*l≤0 by linarith)]

theorem boundTriangle (N Z n j k : ℤ) (hZ : 0<Z) (hN : 0<N)
    (h : n≤k*Z) (hl : Z*j<n*N) : j<k*N := by
  by_contra! hh
  linarith [mul_le_mul_of_nonneg_right h hN.le, mul_le_mul_of_nonneg_left hh hZ.le]

theorem phaseToSlot (N S s j Z n c a : ℤ)
    (h : S*N=1+s*c) (e : n=S*Z*j+s*a) :
    n*N-Z*j=s*(a*N+c*Z*j) := by
  linear_combination N*e+Z*j*h

theorem slotToPhase (N S s j Z n c a : ℤ)
    (h : S*N=1+s*c) (e : n*N-Z*j=s*a) :
    n-S*Z*j=s*(a*S-n*c) := by
  linear_combination S*e-n*h

theorem defectSplit (d e t b x y c u : ℤ)
    (h₁ : x=u+c+b) (h₂ : y=u+e) (h₃ : x-y=d)
    (h₄ : t=c-d) : b+t=e := by omega

theorem codimensionStep (a b m n c h t : ℤ) (h₁ : a-b=n)
    (h₂ : m-c=h) (h₃ : t=(a-m)-(b-c)) : t=n-h := by omega

theorem unitCokernel (a b : ℤ) (ha : 0≤a) (hb : 0≤b)
    (h : a+b=0) : a=0 ∧ b=0 := by omega

theorem quotientByPowers (a b c : ℤ) (ha : a=b+1)
    (hc : a=c+1) : b=c := by omega

theorem splitCenter (r s e t d : ℚ)
    (h : r*s*e*(t-d)=1) : 1+r*s*e*(d-t)=0 := by
  linear_combination -h

theorem onlyFinal (a b c j : ℤ) (h : c≤a+b+1)
    (hj : a+b<j) (hc : j≤c) : j=c := by omega

theorem productCoordinates (p q a b : ℚ) (h : p*a+q*b=0)
    (hb : b=0) : p*a=0 := by
  linear_combination h-q*hb

theorem orthogonalCoefficients (a b : ℚ) (ha : a≠0) (h : a*b=0) :
    b=0 := (mul_eq_zero.mp h).resolve_left ha

theorem cannotVanish (x a c : ℚ) (hx : x=0)
    (hc : c=a*x) (h : c≠0) : False := by
  apply h
  linear_combination hc+a*hx

theorem zeroOrbitCorrection (S N e q s : ℤ) (h : N=e+s*q) :
    -(S*e-1)-s-s*S*q= -(S*N-1)-s := by
  linear_combination S*h

theorem nonzeroOrbit (S e : ℤ) :
    (1-S*e-1) = -S*e := by ring

theorem lossFromRoot (e s r a : ℚ) (h : s*r*e*a=1) :
    s*r*e*(e-1)*a=e-1 := by
  linear_combination (e-1)*h

theorem massSum (N q e s : ℚ) (h : N=e+s*q) :
    N-1+s = (e-1)+s*(q+1) := by
  linear_combination h

#print axioms shiftedWindow
#print axioms strictTriangle
#print axioms boundTriangle
#print axioms phaseToSlot
#print axioms slotToPhase
#print axioms defectSplit
#print axioms codimensionStep
#print axioms unitCokernel
#print axioms quotientByPowers
#print axioms splitCenter
#print axioms onlyFinal
#print axioms productCoordinates
#print axioms orthogonalCoefficients
#print axioms cannotVanish
#print axioms zeroOrbitCorrection
#print axioms nonzeroOrbit
#print axioms lossFromRoot
#print axioms massSum

end ResidualPowers
