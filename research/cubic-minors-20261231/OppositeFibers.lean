import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace OppositeFibers

variable {K : Type*} [CommRing K]

theorem difference (y v p : K) :
    (y^3-3*p*y)-(v^3-3*p*v)=(y-v)*(y^2+y*v+v^2-3*p) := by ring

theorem symmetricSum (u v a b : K) :
    (u^3-3*a*u+b)+(v^3-3*a*v+b)=
    (u+v)^3-3*(u+v)*(u*v)-3*a*(u+v)+2*b := by ring

theorem fourSides (u w v x : K) :
    (u-x)+(v-w)=(u-w)+(v-x) := by ring

theorem offDiagonal (l m n : K) (h : l^2+l*m+m^2=0) :
    (l-m)^2+n*(l+m)^2=(n-3)*(l+m)^2 := by
  linear_combination 4*h

theorem rootFilter (z N : K) (h : z^2+z+1=0) :
    N*(1+z)^2-4*z=(N-4)*z ∧ (1-z)^2= -3*z := by
  constructor
  · linear_combination N*h
  · linear_combination h

theorem squareMoment (x N : K) :
    -2*N*x*(1-x)+2*N*x*(N-1)*(1+x)+N^2*(1+x)*(1-x)
    = N*(N*(1+x)^2-4*x) := by ring

theorem weightLoss (i j : ℕ) (h : 2*i+3*j=3) :
    i=0 ∧ j=1 := by omega

theorem coefficientGap (m n : ℤ) (hm : 3<m) (hn : n=2*m-1) :
    1-2*n<n-2 ∧ n-5<n-2 ∧ 0<n-3 := by omega

theorem scalarIdentity (m t e c x v : K) (h : x*v= m*(-t-c*x-e)+c*x) :
    x*v = -m*(t+e)-(m-1)*c*x := by linear_combination h

theorem scalarGap (m d : ℤ) (hm : 4≤m) (hd : 1<d) :
    1+2*(2*d-1)<m*d := by nlinarith

theorem triple (k r : ℕ) (hk : 2≤k) (he : k*r=3) : k=3 := by
  have hr : 1≤r := by
    by_contra h
    have : r=0 := by omega
    simp [this] at he
  have h : r=1 := by
    by_contra hn
    nlinarith [show 2≤r by omega]
  rw [h,mul_one] at he
  exact he

#print axioms difference
#print axioms symmetricSum
#print axioms fourSides
#print axioms offDiagonal
#print axioms rootFilter
#print axioms squareMoment
#print axioms weightLoss
#print axioms coefficientGap
#print axioms scalarIdentity
#print axioms scalarGap
#print axioms triple

end OppositeFibers
