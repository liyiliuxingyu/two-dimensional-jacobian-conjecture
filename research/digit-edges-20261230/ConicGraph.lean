import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace ConicGraph

theorem one (a h m k : ℤ) (ha : 0<a) (hh : h<5)
    (hm : 1≤m) (hk : 1≤k) (he : 1+m*(5-h)+k≤h-a) :
    h=4 ∧ a=1 := by
  have h1 : 5-h≤m*(5-h) := by nlinarith
  omega

theorem lastOne (v : ℤ) (hp : 1≤v) (hb : 4*v-3<4) : v=1 := by omega

theorem two (h t : ℤ) (hh : 2≤h) (ht : 2≤t) (hu : h*t≤5) :
    h=2 ∧ t=2 := by constructor <;> nlinarith

theorem lastPositive (v : ℤ) (hp : 1+v<2) : v≤0 := by omega

theorem lastNegative (v : ℤ) (hp : 2≤v) (hb : v-1<2) : v=2 := by omega

theorem critical (f g b d k l t : ℚ)
    (he : b*t*g=(b-d)*f+k) (hc : f=l*t*g) :
    t*g*(l*d-(l-1)*b)=k := by
  rw [hc] at he
  linear_combination he

theorem graphIdentity (f g b d k l t : ℚ)
    (he : b*t*g=(b-d)*f+k) (hc : f=l*t*g) :
    f*(l*d-(l-1)*b)=l*k := by
  have h := critical f g b d k l t he hc
  rw [hc]
  linear_combination l*h

theorem correction (f g k l t : ℚ) (he : t*g=f+k) :
    l*t*g-f-k=(l-1)*t*g := by linear_combination he

theorem compressed (v k t z : ℚ) (hz : z≠0)
    (h : t*z=v+k) (hv : v= -k) : t=0 := by
  apply (mul_eq_zero.mp (show t*z=0 by linarith)).resolve_right hz

theorem polarExponent (l e : ℤ) (hl : 2≤l) (he : 1≤e) :
    0<(l-1)*e := by nlinarith

theorem discriminant (a b p d x : ℚ) :
    (2*a*b*x+p)^2=(p^2-4*a*d)+4*a*(a*b^2*x^2+b*p*x+d) := by ring

theorem distinctOdd (l : ℤ) (hl : 2≤l) :
    -8*l<1-6*l ∧ 1-6*l<1-4*l ∧ 0<2*l-2 := by omega

theorem fourth (e t : ℚ) :
    (e+t)^4-(e-t)^4=8*e^3*t+8*e*t^3 := by ring

#print axioms one
#print axioms lastOne
#print axioms two
#print axioms lastPositive
#print axioms lastNegative
#print axioms critical
#print axioms graphIdentity
#print axioms correction
#print axioms compressed
#print axioms polarExponent
#print axioms discriminant
#print axioms distinctOdd
#print axioms fourth

end ConicGraph
