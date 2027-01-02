import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace OuterPhase

theorem residualGrowth (a : ℚ) (ha : 3≤a) :
    4*(a+2)*(a+1)*(a-2)<a^6 := by
  have h₂ : 0≤(a-3)^3 := pow_nonneg (by linarith) _
  have h₃ : 0≤(a-3)^4 := pow_nonneg (by linarith) _
  have h₄ : 0≤(a-3)^5 := pow_nonneg (by linarith) _
  have h₅ : 0≤(a-3)^6 := pow_nonneg (by linarith) _
  nlinarith [sq_nonneg (a-3)]

theorem noHigh (a c T : ℚ) (ha : 3≤a)
    (hT : T=a+3+(a+1)*a^2) (h₁ : T<2*c+5)
    (h₂ : c^2≤(a+2)*(a+1)*(a-2)) : False := by
  have h₃ : 0≤a^3 := pow_nonneg (by linarith) _
  have h₄ : a^3<2*c := by nlinarith
  have h₅ := mul_self_le_mul_self h₃ h₄.le
  nlinarith [residualGrowth a ha]

theorem phaseIdentity (p q M s C : ℚ) :
    (M-s)*(p+q-C)-s*(p*q-p-q+C)=(p+q)*M-p*q*s-M*C := by ring

theorem firstGap (p q : ℚ) (hp : 3≤p) (hq : 2≤q) :
    p*q-q≤4*(p*q-p-q) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hq)]

theorem atLeastTwoFixed (p q M s : ℚ)
    (hp : 3≤p) (hq : 2≤q) (hM : 4<M)
    (hF : q≤(p+q)*M-p*q*s) : s<M-1 := by
  by_contra! h
  have hw : 0<p*q-p-q := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hq)]
  have h₁ := mul_lt_mul_of_pos_right hM hw
  have h₂ := mul_le_mul_of_nonneg_left h (show 0≤p*q by nlinarith)
  nlinarith [firstGap p q hp hq]

theorem exactThree (a M s F : ℚ) (ha : 3≤a) (hm : M=a+3)
    (hs : s≤M-2) (hf : 2≤F)
    (hb : F*(a+1)*a^2≤M*s) : False := by
  have h₁ := mul_le_mul_of_nonneg_right hf
    (show 0≤(a+1)*a^2 from mul_nonneg (by linarith) (sq_nonneg a))
  have h₂ := mul_le_mul_of_nonneg_left hs (show 0≤M by linarith)
  have h₃ := mul_lt_mul_of_pos_right (show M<2*a^2 by nlinarith)
    (show 0<a+1 by linarith)
  nlinarith [congrArg (fun x : ℚ => M*x) hm]

#print axioms residualGrowth
#print axioms noHigh
#print axioms phaseIdentity
#print axioms firstGap
#print axioms atLeastTwoFixed
#print axioms exactThree

end OuterPhase
