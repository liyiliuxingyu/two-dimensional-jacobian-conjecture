import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace NextPower

theorem omittedTail (ν j x q : ℚ)
    (hν : ν≤3/2) (hj : 3≤j) (hx : 0≤x)
    (hq : j+1≤q) (hk : q*x≤3/2) :
    (q-j)*(q-1-j)*x^2 < (j-ν)*(j+1-ν) := by
  have h₁ : 0≤(q-j)*x := mul_nonneg (by linarith) hx
  have h₂ : 0≤(q-1-j)*x := mul_nonneg (by linarith) hx
  have h₃ : (q-j)*x≤3/2 := by nlinarith
  have h₄ : (q-1-j)*x≤3/2 := by nlinarith
  have h₅ := mul_le_mul h₃ h₄ h₂ (by norm_num)
  have h₆ : 3/2≤j-ν := by linarith
  have h₇ : 5/2≤j+1-ν := by linarith
  have := mul_le_mul h₆ h₇ (by norm_num) (by linarith)
  nlinarith

theorem quotientDifference (q d : ℚ) :
    3*(q+d-1)*(2*q+d-1)-2*d*q*(q+d) =
      (3-d)*(2*(q-2)^2+(2*d+5)*(q-2)+d-1)+12 := by
  ring

theorem smallNu (q d : ℚ) (hq : 2≤q) (hd : 1≤d) (hm : d≤3) :
    2*d*q*(q+d)<3*(q+d-1)*(2*q+d-1) := by
  have h : 0≤2*(q-2)^2+(2*d+5)*(q-2)+d-1 := by
    have := mul_nonneg (show 0≤2*d+5 by linarith) (sub_nonneg.mpr hq)
    nlinarith [sq_nonneg (q-2)]
  have := mul_nonneg (sub_nonneg.mpr hm) h
  linarith [quotientDifference q d]

theorem derivativeChange (a z : ℚ) :
    (1+a*z)*(a+z)-z*(a*(a+z)+(1+a*z))=a*(1-z^2) := by
  ring

theorem smallFifth (b c : ℚ)
    (h₁ : b*(3*b^3-16*c^2)=0)
    (h₂ : b^2*(51*b^3-250*c^2)=0) :
    22*b^2*c^2=0 := by
  linear_combination h₂ - 17*b*h₁

variable {F : Type*} [Field F] [CharZero F]

theorem identity (c u : F) :
    let z:=u^4+c*u
    let t:=u^5+5*c*u^2/4
    let a:= -9*c^2/16
    z^5-t^4+10*a*t^2*z/9-5*a^2*z^2/81-t =
      -(u^2*(5*c+4*u^3)*(c^5+64))/256 := by
  dsimp
  ring

theorem recovered (c u : F) (hc : c^5= -64) :
    let z:=u^4+c*u
    let t:=u^5+5*c*u^2/4
    z^5-(t^2)^2-5*c^2*t^2*z/8-5*c^4*z^2/256=t := by
  dsimp
  linear_combination -u^2*(5*c+4*u^3)/256 * hc

#print axioms omittedTail
#print axioms quotientDifference
#print axioms smallNu
#print axioms derivativeChange
#print axioms smallFifth
#print axioms identity
#print axioms recovered

end NextPower
