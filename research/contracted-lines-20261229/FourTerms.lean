import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FourTerms

section Linear
variable {K : Type*} [CommRing K]

theorem tangent (a b p q r s t u : K)
    (ea : a=p*r+q*s) (eb : b=p*t+q*u) :
    a+b=p*(r+t)+q*(s+u) := by
  rw [ea,eb]
  ring

theorem no_two_parallel (r s t u i j k : K)
    (e : r+s+t+u=0) (f : i*r+i*s+j*t+k*u=1) :
    (j-i)*t+(k-i)*u=1 := by
  linear_combination f-i*e

theorem weighted_pair (h k l b : K) (he : (k-h)*l=h) :
    h*((1+l)*b)+k*(-l*b)=0 := by
  linear_combination -b*he

theorem complementary (d e u v A B : K)
    (e₀ : d*u+e*v=1) :
    d*(u*A+v*B)+v*(e*A-d*B)=A ∧
    e*(u*A+v*B)-u*(e*A-d*B)=B := by
  constructor
  · linear_combination A*e₀
  · linear_combination B*e₀

theorem off_axis (h k l m z₀ z₁ z₃ : K) (he : (k-h)*l=h)
    (hc : z₃=l*(z₀+z₁)) :
    (-h*m)*z₀+(-h*m)*z₁+((k-h)*m)*z₃=0 := by
  rw [hc]
  linear_combination m*(z₀+z₁)*he
end Linear

theorem two_punctures (n g c d : ℤ) (hg : 0≤g) (hc : 1≤c) (hd : 1≤d)
    (rh : 2*g-2 = -2*n+(n-c)+(n-d)) :
    g=0 ∧ c=1 ∧ d=1 := by omega

theorem no_root (n t : ℤ) (hn : 1<n) (e : n*t=1) : False := by
  by_cases h : t≤0
  · nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0≤n by omega) h]
  · nlinarith [mul_nonneg (show 0≤n by omega) (show 0≤t-1 by omega)]

theorem shift_min (x y s t : ℚ) (hs : 0≤s) :
    min (s*x+t) (s*y+t) = s*min x y+t := by
  rcases le_total x y with h|h
  · rw [min_eq_left (add_le_add_left (mul_le_mul_of_nonneg_left h hs) t),min_eq_left h]
  · rw [min_eq_right (add_le_add_left (mul_le_mul_of_nonneg_left h hs) t),min_eq_right h]

theorem nonnegative_pair (a b c d : ℚ)
    (ha : 0≤a) (hb : 0≤b) (hc : 0≤c) (hd : 0≤d)
    (e : min (a+c) (b+d) = 0) :
    min a b + min c d = 0 := by
  rcases le_total (a+c) (b+d) with h|h
  · rw [min_eq_left h] at e
    have A : a=0 := by linarith
    have C : c=0 := by linarith
    rw [min_eq_left (show a≤b by linarith),min_eq_left (show c≤d by linarith),e]
  · rw [min_eq_right h] at e
    have B : b=0 := by linarith
    have D : d=0 := by linarith
    rw [min_eq_right (show b≤a by linarith),min_eq_right (show d≤c by linarith),e]

theorem common_negative (x y l t : ℚ) (hl : 0≤l)
    (e : min (l*x-t) (l*y-t)=0) :
    l*min x y-t=0 := by
  simpa only [sub_eq_add_neg,shift_min x y l (-t) hl] using e

theorem split_negative (x y a b c l : ℚ)
    (hb : 0≤b) (hc : 0≤c) (hl : 0≤l)
    (e : min (-a+b*x-l*c*(1-x)) (-a+b*y-l*c*(1-y))=0) :
    -a+b*min x y+c*(l*(min x y-1))=0 := by
  have ex : -a+b*x-l*c*(1-x)=(b+l*c)*x+(-a-l*c) := by ring
  have ey : -a+b*y-l*c*(1-y)=(b+l*c)*y+(-a-l*c) := by ring
  rw [ex,ey,shift_min x y _ _ (add_nonneg hb (mul_nonneg hl hc))] at e
  linear_combination e

theorem three_positive_excluded (u v w : ℚ) (hu : 0<u) (hv : 0<v)
    (hw : 0≤w) (e : min (u+w) (v+w)=0) : False := by
  have h : 0 < min (u+w) (v+w) := lt_min (by linarith) (by linarith)
  linarith

theorem distinct_rules (l : ℚ) (h : 0<l) :
    min (l*1) (l*1) ≠ l*(min 1 0+min 0 1) := by
  simp [h.ne']

#print axioms tangent
#print axioms no_two_parallel
#print axioms weighted_pair
#print axioms complementary
#print axioms off_axis
#print axioms two_punctures
#print axioms no_root
#print axioms shift_min
#print axioms nonnegative_pair
#print axioms common_negative
#print axioms split_negative
#print axioms three_positive_excluded
#print axioms distinct_rules

end FourTerms
