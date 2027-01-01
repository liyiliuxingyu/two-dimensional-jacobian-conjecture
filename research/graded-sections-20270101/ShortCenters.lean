import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace ShortCenters

theorem noExtraPole (n r s R e : ℤ) (hr : 0 < r) (hs : R < s)
    (hn : n ≤ r*R) (he : e*(r*s) ≤ n) (hp : 0 < s) : e ≤ 0 := by
  by_contra h
  have he1 : 1 ≤ e := by omega
  have hx := mul_le_mul_of_nonneg_right he1 (mul_pos hr hp).le
  linarith [mul_lt_mul_of_pos_left hs hr]

theorem exactLength (R n c S s k : ℤ) (h : R*S - s*c = 1)
    (hdiv : n*c = R*k) : R ∣ n := by
  refine ⟨n*S-s*k, ?_⟩
  linear_combination -n*h - s*hdiv

theorem oneOrbit (R n c S s k : ℤ) (h : R*S - s*c = 1)
    (hd : n*c = R*k) (hn : 0 < n) (hu : n ≤ R) : n = R := by
  exact le_antisymm hu (Int.le_of_dvd hn (exactLength R n c S s k h hd))

theorem residualExponent (r R S s c : ℤ) (h : R*S-1=s*c) :
    R*(r*s+S)-1=s*(R*r+c) := by
  linear_combination h

theorem lossSum (q R N s : ℤ) (h : N=s*q+R) :
    s*(q+1)+(R-1)=s+N-1 := by linear_combination -h

theorem standardCount (d k : ℤ) (h : k+1=d+2) : k=d+1 := by omega

theorem shortValue (a b l u v t : ℚ) (h : a*t+b=l) :
    a*((v+u*t)-v)=u*(l-b) := by
  linear_combination u*h

theorem longValue (a b l u v t : ℚ) (h : a*t=l-b) :
    a*(v+u*t)=a*v+u*(l-b) := by
  linear_combination u*h

theorem reciprocalIndex (h s j r R : ℤ) (H : h*s-j*r=1) :
    (h+j*R)*s-j*(r+s*R)=1 := by linear_combination H

theorem splitMass (a b k : ℤ) (ha : a<k) (hb : b<k) (h : a+b=k) :
    0<a ∧ 0<b ∧ 2≤k := by omega

theorem divisorSubtraction (U V W a b c d P : ℚ)
    (hi : U*V=P-c) (hk : (V-b)*W=P-d) (ht : b*a=d-c) :
    (V-b)*(W-U)=b*(U-a) := by
  linear_combination hk-hi+ht

theorem opposedFactors (a b c d : ℤ) (h : a=b+c) (k : b=a+d)
    (hc : 0<c) (hd : 0<d) : False := by omega

theorem exceptionalDegree (q v h b : ℤ) (hv : v=1)
    (hh : 1≤h) (hup : h≤q-2) (hb : b=(1+h)*v) :
    2≤b ∧ b<q := by
  rw [hv,mul_one] at hb
  omega

theorem lowerBound (q v t b : ℤ) (hq : 0≤q)
    (hv : 1≤v) (ht : 0≤t) (hb : b=q*v+t) : q≤b := by
  linarith [mul_le_mul_of_nonneg_left hv hq]

theorem interpolateProduct (U V h f T a b c d : ℚ) (hu : U=f*T+h) (hh : b*a=d-c) :
    U*V+c-d=V*f*T+(V-b)*h+b*(h-a) := by
  linear_combination V*hu+hh

#print axioms noExtraPole
#print axioms exactLength
#print axioms oneOrbit
#print axioms residualExponent
#print axioms lossSum
#print axioms standardCount
#print axioms shortValue
#print axioms longValue
#print axioms reciprocalIndex
#print axioms splitMass
#print axioms divisorSubtraction
#print axioms opposedFactors
#print axioms exceptionalDegree
#print axioms lowerBound
#print axioms interpolateProduct

end ShortCenters
