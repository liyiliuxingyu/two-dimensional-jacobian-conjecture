import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace QuarticContact

theorem positiveOnce (h a : ℤ) (ha : 0 < a) (hh : h ≤ 4) (hs : 3*a<h) :
    h=4 ∧ a=1 := by omega

theorem positiveMany (h t : ℤ) (hh : 2≤h) (ht : 2≤t) (hs : h*t≤4) :
    h=2 ∧ t=2 := by
  have h1 := mul_le_mul_of_nonneg_left ht (show 0≤h by omega)
  have h2 := mul_le_mul_of_nonneg_right hh (show 0≤t by omega)
  omega

theorem positiveTwo (a : ℤ) (ha : 1≤a) (h : 2*a<4) : a=1 := by omega

theorem negativeCount (h t : ℤ) (hh : 2≤h) (ht : 1≤t) (hs : h*t≤3) :
    (h=2 ∨ h=3) ∧ t=1 := by
  have h1 := mul_le_mul_of_nonneg_left ht (show 0≤h by omega)
  have h2 := mul_le_mul_of_nonneg_right hh (show 0≤t by omega)
  omega

theorem negativeMass (z : ℤ) (hz : 1≤z) (hu : 2*z<3) : z=1 := by omega

theorem pairFixed (a b : ℤ) (ha : b≤a) (hs : a+b=1)
    (hu : 2*a-1<3) : a=1 ∧ b=0 := by omega

theorem tripleSmall (k a : ℤ) (ha : 0<a) (hb : a<3) (hm : a≤k)
    (hs : 3*k-2*a<3) : k=a := by omega

theorem obstruction (d : ℕ) (hr : 5≤d) (hb : d≤2) : False := by omega

theorem growthTest (j : ℤ) (hj : 3≤j) : 3*j-3>2*j-1 := by omega

theorem degreeCost (i j d : ℕ) (h : i+j≤d) (hp : d≤i+1-j) (hd : 2≤d) :
    j=0 := by omega

theorem maxCubic (i j : ℤ) (hi : 0≤i) (hj : 0≤j) (hd : i+j≤3)
    (ht : j≤2) (h : 7≤4*j-i) (hp : j=2 → i≠0) : i=1 ∧ j=2 := by omega

theorem maxQuartic (i j : ℤ) (hi : 0≤i) (hj : 0≤j) (hd : i+j≤4)
    (ht : j≤3) (h : 11≤4*j-i) (hp : j=3 → i≠0) : i=1 ∧ j=3 := by omega

variable {K : Type*} [CommRing K]

theorem complete (A B D b x g : K) :
    4*A*(A*b^3*x^2+b^2*(B*b+D)*x+g) =
    b*(2*A*b*x+B*b+D)^2-(b*(B*b+D)^2-4*A*g) := by ring

theorem scaled (A B D b x : K) :
    b^2*(2*A*b*x+B*b+D)^2 = (b*(2*A*b*x+B*b+D))^2 := by ring

theorem twoPoleTerms (a f c : K) :
    a^2*f-a^2*c=a^2*(f-c) := by ring

#print axioms positiveOnce
#print axioms positiveMany
#print axioms positiveTwo
#print axioms negativeCount
#print axioms negativeMass
#print axioms pairFixed
#print axioms tripleSmall
#print axioms obstruction
#print axioms growthTest
#print axioms degreeCost
#print axioms maxCubic
#print axioms maxQuartic
#print axioms complete
#print axioms scaled
#print axioms twoPoleTerms

end QuarticContact
