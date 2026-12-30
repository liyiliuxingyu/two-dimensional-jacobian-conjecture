import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace OtherEnd

theorem finiteCenter (n s : ℤ) (hn : 0<n) (hs : 0<s)
    (hp : n*(s+1)≤n) : False := by nlinarith

theorem highRoot (s r D : ℤ) (hs : 0<s) (hr : 0<r)
    (h : s*(s+1)+(s-D)*r≤-s) : s<D ∧ s*(s+2)≤(D-s)*r := by
  constructor
  · by_contra hb
    have : D≤s := by omega
    nlinarith
  · nlinarith

theorem missingValue (s b D : ℤ) (hs : 0<s) (hb : 0<b) (hd : s<D)
    (h : b*D≤s*(b-1)) : False := by nlinarith

theorem infiniteOrder (l D s m : ℤ)
    (h : s*(l+1)=l*D-(s+1)*m) :
    (s+1)*(m+1)=l*(D-s)+1 := by nlinarith

theorem otherOrder (l s d u : ℤ) (hl : 1<l) (hs : 0<s)
    (hd : 0≤d) (hu : 0≤u) (h : (s+1)*u=s*(l-1)-l*d) :
    d<s ∧ u<l-1 := by
  constructor
  · by_contra hb
    have : s≤d := by omega
    nlinarith
  · by_contra hb
    have : l-1≤u := by omega
    nlinarith

theorem poleNonempty (l s D d m u v : ℤ)
    (hl : 0<l) (hs : 0<s) (hu : 0≤u) (hv : 1≤v)
    (hm : m=u+l*v) (hb : m≤s) (h : (s+1)*v=D+d-2*s) :
    l≤s ∧ 3*s+1≤D+d := by
  constructor <;> nlinarith

theorem limits (n k m l z : ℤ) (hn : 0≤k) (hh : k≤n)
    (h : k=n*(m+l+1)-l*z) :
    (m+l)*n≤l*z ∧ l*z≤(m+l+1)*n := by
  constructor <;> nlinarith

theorem remainder (D n l m u v b g : ℤ) (hl : 0<l)
    (hD : D≤(v+2)*n) (hm : m=u+l*v)
    (h1 : (m+l)*n≤l*b) (h2 : (l-1-u)*n≤l*g) :
    l*(D-b-g)≤n := by
  have hp := mul_le_mul_of_nonneg_left hD hl.le
  linear_combination hp + h1 + h2 - n*hm

#print axioms finiteCenter
#print axioms highRoot
#print axioms missingValue
#print axioms infiniteOrder
#print axioms otherOrder
#print axioms poleNonempty
#print axioms limits
#print axioms remainder

end OtherEnd
