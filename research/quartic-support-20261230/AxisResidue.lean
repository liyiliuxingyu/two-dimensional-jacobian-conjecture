import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace AxisResidue

variable {K : Type*} [CommRing K]

theorem liftIndependence (p q a b t : K) :
    p*(b-q*t)-q*(a-p*t)=p*b-q*a := by ring

theorem wedgeRestriction (p q a b u v m n : K) :
    (p*u+a*m)*(q*v+b*n)-(p*v+a*n)*(q*u+b*m)=(p*b-q*a)*(u*n-v*m) := by ring

theorem firstFour (a b z c : K) (h : a*z^2+b*z+c=0) (hd : 2*a*z+b=0) :
    b^2-4*a*c=0 := by
  linear_combination (2*a*z+b)*hd - 4*a*h

theorem levelIdentity (a b p x g : K) :
    (2*a*b^2*x+p)^2 = (p^2-4*a*g)+4*a*(a*b^4*x^2+b^2*p*x+g) := by ring

theorem nearest (d w c s n : ℚ) (hc : -d≤c) (hd : d<1)
    (hn : n>0) (h : s+c= -n) (hw : w≤s) : w<1 := by linarith

theorem holes (m d w : ℚ) (hm : 1≤m) (hd : 0<d)
    (h : m*d+1≤d*(w-1)-1) : 2<w := by
  by_contra hh
  have : w≤2 := le_of_not_gt hh
  nlinarith

theorem orderBudget (m n d k w : ℚ) (h : d*(w-1)-1≤ -(2+k+m*(n-d))) :
    1+k+m*(n-d)≤d*(1-w) := by linarith

theorem oneBound (h a n k m : ℤ) (hm : 1≤m) (hk : 1≤k)
    (hn : h<n) (ha : 0<a) (hw : 1+k+m*(n-h)≤h-a) :
    4≤h ∧ n+a+2≤2*h := by
  have hb := mul_le_mul_of_nonneg_right hm (show 0≤n-h by omega)
  omega

theorem oneFive (h a : ℤ) (hn : h<5) (ha : 0<a) (hw : 5+a+2≤2*h) :
    h=4 ∧ a=1 := by omega

theorem positiveFive (z l : ℤ) (hz : z>0) (hb : 3*z<4)
    (hl : z+l<2) : z=1 ∧ l≤0 := by omega

theorem negativeFive (l : ℤ) (hn : 0≤l-2) (hc : l-1<2) : l=2 := by omega

theorem oddInfinity (d l : ℤ) (hd : 3≤d) (hl : 1≤l) :
    0<2*l+d-3 := by omega

theorem evenInfinity (u l : ℤ) (hu : 2≤u) (hl : 1≤l) :
    0<l+u-2 := by omega

theorem poleOrder (d k : ℤ) (hd : 3≤d) : d*k≠ -2 := by
  intro he
  by_cases hk : 0≤k
  · have := mul_nonneg (show 0≤d by omega) hk
    omega
  · have := mul_le_mul_of_nonneg_left (show k≤ -1 by omega) (show 0≤d by omega)
    omega

#print axioms liftIndependence
#print axioms wedgeRestriction
#print axioms firstFour
#print axioms levelIdentity
#print axioms nearest
#print axioms holes
#print axioms orderBudget
#print axioms oneBound
#print axioms oneFive
#print axioms positiveFive
#print axioms negativeFive
#print axioms oddInfinity
#print axioms evenInfinity
#print axioms poleOrder

end AxisResidue
