import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace TwoDisk

theorem sizes (t : ℚ) (ht : t < 0) :
    2*t<t ∧ 2*t<0 ∧ 2*t<1+2*t := by constructor <;> [linarith; constructor <;> linarith]

theorem high (d j : ℤ) (hd : 1≤d) (hj : 1≤j) :
    2*d+1<2*d+1+2*j ∧ j<2*d+1+2*j := by omega

theorem parity (i j : ℤ) :
    2*(3*i+1)-1=6*i+1 ∧ 2*(i+j)+1=2*i+(2*j+1) := by omega

variable {K : Type*} [CommRing K]

theorem eliminate (p t w B c : K) :
    let X:=w*B^2
    p*(6*X-4-p+2*t)-3*w*(w*B^4-4*B^2+16*c)=
      (6*X-4)*p-3*X^2+12*X-48*c*w-p*(p-2*t) := by dsimp only; ring

theorem rescale (P Z T c w : K) :
    let p:= -4*P
    let X:=4*Z
    p*(p+8*T)-(6*X-4)*p+3*X^2-12*X+48*c*w=
      16*(P*(P-1+6*Z-2*T)+3*Z^2-3*Z+3*c*w) := by dsimp only; ring

theorem polShift (Y Z r T c w : K) :
    let P:=Y+1-Z
    let z:=2*Z
    P*(P-1+6*Z-2*(T-Z-r))+3*Z^2-3*Z+3*c*w=
    Y^2+(1+2*r+3*z)*Y+(z-2-2*Y)*T+(2-z)*(z+r)+3*c*w := by
  dsimp only
  ring

theorem charTwo (x y : K) (h : (2:K)=0) : (x+y)^2=x^2+y^2 := by
  linear_combination (x*y)*h

theorem evenOdd (A H Y y u w k : K) (h : (2:K)=0) (hy : Y=y^2+w*u^2) :
    let b:=A^2+w*H^2
    let z:=w*b^2
    Y^2+Y+z*y^2+z*(w*b*A^2)+k^2*w=
      (Y+y+w*b*A^2)^2+w*(u+b*(y+w*A*H)+k)^2 := by
  intro b z
  rw [charTwo _ _ h, charTwo _ _ h, charTwo _ _ h, charTwo _ _ h]
  rw [mul_pow b (y+w*A*H), charTwo y (w*A*H) h]
  dsimp only [z]
  have e : b*A^2=A^4+w*A^2*H^2 := by unfold b; ring
  rw [hy]
  linear_combination (w^2*b^2)*e

theorem collapse (A H w D k : K) (h : (2:K)=0) :
    let b:=A^2+w*H^2
    let y:=D+w*A*H
    y^2+w*(b*D+k)^2+y+w*b*A^2=
       (1+w*b^2)*D^2+D+w*(A^4+A*H+k^2) := by
  intro b y
  unfold y
  rw [charTwo _ _ h, charTwo _ _ h]
  unfold b
  linear_combination (w^2*A^2*H^2)*h

theorem second (A w : K) :
    let H:=A^3
    let b:=A^2+w*H^2
    b=A^2*(1+w*A^4) ∧ (w*A*H)^2=w^2*A^8 := by
  dsimp only
  constructor <;> ring

#print axioms sizes
#print axioms high
#print axioms parity
#print axioms eliminate
#print axioms rescale
#print axioms polShift
#print axioms charTwo
#print axioms evenOdd
#print axioms collapse
#print axioms second

end TwoDisk
