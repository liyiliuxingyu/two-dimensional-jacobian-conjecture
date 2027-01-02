import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Basic.Complex.Basic

namespace ShiftAudit

theorem earlyRoot (k z d B : ℤ) (hd : d ≤ z) (hb : B=4*z+1) :
    4*(k-d)-20*(z-d)-5 ≤ 4*k-B-4 := by omega

theorem errorCut (k z h d : ℤ) (hz : 0 ≤ h) (he : 5*z=5*h+d-2)
    (hd : 2 ≤ d) (hk : 0 < k) : h ≤ z ∧ h < 2*z+1+4*k := by
  omega

theorem fourthPolynomial {K : Type} [CommRing K] (w A L c y : K) :
    w*(y+L)^4-4*A*(y+L)^2+16*c*A^2 =
    w*y^4+4*w*L*y^3+(6*w*L^2-4*A)*y^2+
      (4*w*L^3-8*A*L)*y+(w*L^4-4*A*L^2+16*c*A^2) := by ring

theorem normalizedExponent (i s h d : ℤ) (hd : s=h+d) :
    (i-1)*h+2*h-(i+1)*s = -(i+1)*d := by
  rw [hd]; ring

theorem earlyRead (h n : ℤ) (a : 0 < n) (b : n < h) :
    -n≠0 ∧ h-n≠0 ∧ 2*h-n≠0 ∧ 3*h-n≠0 := by omega

theorem lowCases (B M x y E s k : ℤ)
    (hs : s=E*k) (he : 5*B=20*s-M-3)
    (ha : (B=E*x ∧ B+2=M+E*y) ∨ (B=M+E*x ∧ B+2=E*y)) :
    E ∣ 5 ∨ E ∣ 9 := by
  rcases ha with ⟨u,v⟩|⟨u,v⟩
  · left
    refine ⟨20*k-6*x+y, ?_⟩
    linear_combination he+20*hs-6*u+v
  · right
    refine ⟨-20*k+6*y-x, ?_⟩
    linear_combination -he-20*hs-u+6*v

theorem wideStep (a g E q : ℤ) (hg : 2 ≤ g)
    (he : 8*a < E) (hq : q ≤ 16*g*a+3) :
    q < 2*g*E := by
  have h := mul_le_mul_of_nonneg_left (show 8*a+1 ≤ E by omega)
    (show 0 ≤ g by omega)
  nlinarith

theorem shortComplement (d c w : ℤ) (h : 5*c=16*d+3) (hd : 2 ≤ d)
    (hw : w ≤ 5*c) : w-c < 16*d := by omega

#print axioms earlyRoot
#print axioms errorCut
#print axioms fourthPolynomial
#print axioms normalizedExponent
#print axioms earlyRead
#print axioms lowCases
#print axioms wideStep
#print axioms shortComplement

end ShiftAudit
