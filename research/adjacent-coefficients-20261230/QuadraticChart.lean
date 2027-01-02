import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace QuadraticChart

theorem collision (i j u v : ℤ) (ha : i-j=u-v) (hb : j-2*i=v-2*u) :
    i=u ∧ j=v := by omega

theorem smallDegree (d j i : ℤ) (hj : 0<j) (hi : j≤i) (hd : 2*i+j≤d) : 3≤d := by omega

theorem leading (d j u v : ℤ) (hd : 0 ≤ d) (hu : 0<u)
    (hf : j=d+1) (hv : j≤v) (he : u+v-1=1) : d=0 ∧ j=1 ∧ u=1 ∧ v=1 := by omega

theorem matching (n m : ℤ) (hn : 0<n) (hm : 0<m)
    (he : 3*n=2*m ∨ n+m-1=1) :
    n=1 ∧ m=1 ∨ ∃ j : ℤ, 0<j ∧ n=2*j ∧ m=3*j := by
  rcases he with he|he
  · right
    exact ⟨m-n, by omega, by omega, by omega⟩
  · left
    omega

theorem choose (j z k f : ℤ) (hj : 1≤j) (hz : 0≤z)
    (hf : f+k=1+4*z)
    (he : 3*j+f ≤ max (2*j-1+k) (1+2*z))
    (hk : k≠j → 2*j-1+k ≤ max (3*j+f) (1+2*z))
    (hc : k=j → 3*j+f ≤ max (2*j-2+k) (1+2*z)) :
    (k=j ∧ 4*z+3≤j) ∨ (k≠j ∧ 2*k=j+2+4*z ∧ j%2=0) := by
  by_cases h : k=j
  · left
    specialize hc h
    omega
  · right
    specialize hk h
    omega

theorem firstExcluded (z k : ℤ) (hz : 0≤z)
    (he : (k=1 ∧ 4*z+3≤1) ∨ (k≠1 ∧ 2*k=1+2+4*z ∧ 1%2=0)) :
    False := by omega

theorem gap (j z k f : ℤ) (hj : 1≤j) (hf : f+k=1+4*z)
    (he : (k=j ∧ 4*z+3≤j) ∨ (k≠j ∧ 2*k=j+2+4*z ∧ j%2=0)) :
    f+z-4*j+2 < 1+3*z-2*j := by omega

theorem odd (j z k f : ℤ) (hj : j%2=1) (hf : f+k=1+4*z)
    (he : (k=j ∧ 4*z+3≤j) ∨ (k≠j ∧ 2*k=j+2+4*z ∧ j%2=0)) :
    k=j ∧ 4*z+3≤j ∧ f≤ -2 := by omega

variable {K : Type*} [CommRing K]

theorem translate (A B F X : K) :
    A*X^2-2*(A*B)*X+(F+A*B^2)=F+A*(X-B)^2 := by ring

theorem central (f A a e v u d p h i X : K) :
    (f+a*X^2)*(p+2*v*X+3*h*X^2)-2*A*X*(e+u*X^2+d*X+i*X^3) =
      f*p+2*(f*v-A*e)*X+(3*h*f+a*p-2*A*d)*X^2+
      2*(a*v-A*u)*X^3+(3*a*h-2*A*i)*X^4 := by ring

theorem quartic (w Y B c : K) :
    w*(Y+B)^4-4*(Y+B)^2+16*c =
      w*B^4-4*B^2+16*c+2*(2*w*B^3-4*B)*Y+(6*w*B^2-4)*Y^2+
      4*w*B*Y^3+w*Y^4 := by ring

theorem numerator (w C d R u : K) :
    2*((C+w*d)*(w*R*C)-w*C*((R+w*u)*C-w*R*d)) =
      2*w^2*C*(2*R*d-C*u) := by ring

theorem scaled (w A h d i : K) (eq : 3*d*h-2*A*i=w) :
    2*A*h*i-3*d*h^2= -w*h := by linear_combination -h*eq

#print axioms collision
#print axioms smallDegree
#print axioms leading
#print axioms matching
#print axioms choose
#print axioms firstExcluded
#print axioms gap
#print axioms odd
#print axioms translate
#print axioms central
#print axioms quartic
#print axioms numerator
#print axioms scaled

end QuadraticChart
