import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace StrictRows

theorem splitIdentity (n b d j s a : ℚ) :
    n*((d-j)*s*b+j*(a-(n-b)*s))-b*d*a = (d*b-j*n)*(n*s-a) := by ring

theorem strictStep (n b d j s a : ℚ) (h : j*n<d*b) (hs : a<n*s) :
    b*d*a < n*((d-j)*s*b+j*(a-(n-b)*s)) := by
  linarith [splitIdentity n b d j s a, mul_pos (sub_pos.mpr h) (sub_pos.mpr hs)]

theorem weakStep (n b d j s a : ℚ) (h : j*n≤d*b) (hs : a≤n*s) :
    b*d*a ≤ n*((d-j)*s*b+j*(a-(n-b)*s)) := by
  linarith [splitIdentity n b d j s a, mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hs)]

theorem strictInherited (n b d j s a t : ℚ) (hn : 0<n) (hb : 0<b)
    (h : j*n=d*b) (ht : j*(a-(n-b)*s)<b*t) : d*a<n*((d-j)*s+t) := by
  apply lt_of_mul_lt_mul_left _ hb.le
  have hi := splitIdentity n b d j s a
  rw [h,sub_self,zero_mul] at hi
  linarith [mul_lt_mul_of_pos_left ht hn]

theorem nearestSum (p r a b l : ℚ) (ha : l<a) (hb : a≤b) (hr : r≤p) :
    l<b+p-r := by linarith

theorem leadingCoefficient (k e a b d : ℚ) :
    k*(a+e)*b+d*a-k*e*b=(k*b+d)*a := by ring

theorem phase (S d s z j n h : ℤ) (hc : S*d=1+s*h) :
    S*(n*d-z*j)=n-S*z*j+s*n*h := by
  linear_combination n*hc

theorem countReverse (K z d n j x h s : ℤ) (hs : z*j+s*h=n*d) (hx : x=K*z-n) :
    z*(K*d-j)-x*d=s*h := by
  linear_combination -hs-d*hx

theorem countIdentity (K d z w f r g t : ℚ)
    (ht : t=K*d-2*f) (hr : 2*r=K*(d-g)) :
    K*(K*d+1)*z*w-2*f+2*r=K^2*d*z*w+K*(z*w-g)+t := by
  linear_combination -ht+hr

theorem globalGap (K S L H g J z T c chi : ℚ)
    (hj : J=S*L-z) (hc : 2*c=K^2*L+K*(z-g)+T)
    (hi : 2*chi=K*(K+S)*L-K*H+T) :
    2*(c-chi)=K*(H-J-g) := by
  linear_combination K*hj+hc-hi

theorem gapBudget (K H J G g l chi C E : ℤ)
    (h : 2*(C-chi)=K*(H-J-G)) :
    2*((l-1-chi)+(1+E+C-l)+(K*g-E))=K*(H-J-G+2*g) := by
  linear_combination h

theorem gapIntegral (H J G g b c d : ℤ) (hb : 0≤b) (hc : 0≤c) (hd : 0≤d)
    (h : 2*(b+c+d)=H-J-G+2*g) :
    (H-J-G+2*g)%2=0 ∧ J+G-2*g≤H ∧ (H=J+G-2*g → b=0 ∧ c=0 ∧ d=0) := by
  omega

theorem firstMissing (H J G g b c d : ℤ) (hb : 0≤b) (hc : 1≤c+d)
    (h : 2*(b+c+d)=H-J-G+2*g) :
    J+G-2*g+2≤H := by omega

theorem degreeComparison (u t L b : ℚ) (hu : 0<u)
    (h : u*b≤t*u*L) : b≤t*L := by
  apply le_of_mul_le_mul_left _ hu
  linarith

theorem jointBound (K S L H chi A T : ℚ)
    (hc : 2*chi=K*(K+S)*L-K*H+T) (ha : chi≤K*A) :
    K*((K+S)*L-2*A)+T≤K*H := by
  linarith

#print axioms splitIdentity
#print axioms strictStep
#print axioms weakStep
#print axioms strictInherited
#print axioms nearestSum
#print axioms leadingCoefficient
#print axioms phase
#print axioms countReverse
#print axioms countIdentity
#print axioms globalGap
#print axioms gapBudget
#print axioms gapIntegral
#print axioms firstMissing
#print axioms degreeComparison
#print axioms jointBound

end StrictRows
