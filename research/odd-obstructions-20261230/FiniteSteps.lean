import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace FiniteSteps

theorem index (D i j k : ℤ) (hD : 7≤D) (hi : 0≤i)
    (hj : 0≤j) (hu : k≤2*D+5)
    (ho : k%2=1) (he : 2*i+j*D=k) : j=1 := by
  by_cases h : j≥3
  · nlinarith
  interval_cases j <;> simp_all <;> omega

theorem last (D s k i j : ℤ) (hd : 7≤D) (hs : s≤2) (hi : 0≤i)
    (hj : 0≤j) (he : 2*i+j*D=2*D+2*s+2*k) (hk : k≤2)
    (hodd : D%2=1) : j=0 ∨ j=2 := by
  have hh : j≤3 := by
    by_contra! hm
    nlinarith [show j≥4 by omega]
  interval_cases j <;> simp_all <;> omega

variable {K : Type*} [CommRing K]

theorem pure (L b A B g u v c : K) :
    L*(-2*g+2*(2+A)*u-2*(1+A+B)*v+c)+2*b*(-g+2*u-v)=
    -2*(L+b)*(g-2*u+v)+L*(2*A*(u-v)-2*B*v+c) := by ring

theorem mixed (L b A B Z M g p h u v c : K) :
    L*(-h+(2+A)*u-(1+A+B)*v+(2+Z)*g-(2+Z+M)*p+c)+
      b*(-h+2*u-v+2*g-2*p)=
    -(L+b)*(h-2*u+v-2*(g-p))+L*(A*(u-v)-B*v+Z*(g-p)-M*p+c) := by ring

theorem determinant (x e v w : K) :
    x^2-(x-e*v)*(x+e*(v+e*w))=e^2*(v*(v+e*w)-x*w) := by ring

theorem reverse (h N k a b : K) (ht : (1-2*N)*h^2+6*h+3=0) :
    (1-2*N+k)*(h*a+b)^2+6*a*(h*a+b)+3*a^2=
     (1-2*N+k)*b^2+2*((1-2*N+k)*h+3)*a*b+k*h^2*a^2 := by
  linear_combination a^2*ht

theorem width (e d x n l : ℚ) (h : 2*e≤d)
    (a : l≤x) (b : x≤l+d) (h1 : (n-2)*e≤x) (h2 : x≤(n-1)*e) :
    l-d≤(n-3)*e ∧ (n-2)*e≤l+d ∧ l-e≤(n-2)*e := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem containment (p s a b v t d : ℚ) (ht : 0≤t) (hd : t≤d)
    (hs : a≤s) (he : s≤b) (h : v=p+t*s) :
    p+d*min 0 a ≤ v ∧ v≤p+d*max 0 b := by
  constructor
  · nlinarith [min_le_left (0:ℚ) a,min_le_right (0:ℚ) a,
      mul_nonneg ht (sub_nonneg.mpr (le_trans (min_le_right 0 a) hs)),
      mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hd) (min_le_left 0 a)]
  · nlinarith [le_max_left (0:ℚ) b,le_max_right (0:ℚ) b,
      mul_nonneg ht (sub_nonneg.mpr (le_trans he (le_max_right 0 b))),
      mul_nonneg (sub_nonneg.mpr hd) (le_max_left 0 b)]

#print axioms index
#print axioms last
#print axioms pure
#print axioms mixed
#print axioms determinant
#print axioms reverse
#print axioms width
#print axioms containment

end FiniteSteps
