import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace BoundaryRank

theorem small (r D i j k : ℤ) (hr : 4≤r) (hD : r<D)
    (hi : 0≤i) (hj : 0≤j) (hk : 1≤k) (he : k≤3)
    (hh : 2*D+k=i*r+j*D) : j=0 ∨ j=1 := by
  have h0 : 0≤i*r := by nlinarith
  have h1 : j≤2 := by
    by_contra! h2
    have h3 : 3≤j := by omega
    nlinarith
  by_cases eq : j=2
  · rw [eq] at hh
    by_cases e : i=0
    · rw [e] at hh
      simp only [zero_mul] at hh
      omega
    have hh1 : 1≤i := by omega
    nlinarith
  omega

theorem unique (i j l D : ℤ) (hd : 4≤D) (hl : l<D)
    (hi : 0≤i) (hj : 0≤j) (hm : j%3=2)
    (he : 3*i+j*D=3*l+2*D) : j=2 ∧ i=l := by
  have h0 : j≤4 := by
    by_contra! h
    nlinarith [show 5≤j by omega]
  have hh : j=2 := by omega
  rw [hh] at he
  omega

theorem smallRange (D l s : ℤ) (hd : 4≤D) (hl : 0≤l) (hu : l≤3) (hs : 1≤s) :
    l<D ∧ 1<2*(D+s)+1-l ∧ 2*s+1+l+D<2*(D+s)+1 := by omega

theorem run (s : ℤ) (hs : 5≤s) :
    1≤2*s-8 ∧ (2*s-8)+3=2*s-5 ∧ (2*s-5)+3=2*s-2 ∧ 2*s-2≤2*s := by omega

variable {K : Type*} [CommRing K]

theorem boundary (a b c d z : K) (h1 : z*a+b=0) (h2 : z*c+d=0) :
    a*d-b*c=0 := by linear_combination a*h2 - c*h1

theorem residual (p t z c w : K) :
    (1+p)^2-2*(1+p)*t+6*z*(1+p)+3*z^2-(1+p)-3*z+3*c*w=
    p^2-2*p*t+6*z*p+3*z^2+p-2*t+3*z+3*c*w := by ring

theorem change (T : K) :
    (1-2*(6*T^2-1))+6*(2*T-1)+3*(2*T-1)^2=0 := by ring

theorem singleOrder (m n : ℤ) :
    (m≤n ∧ 2*m-1<m+n ∧ 2*m-1<2*n) ∨
    (n<m ∧ 2*n<2*m-1 ∧ 2*n<m+n) := by omega

theorem weight (i j N : ℤ) :
    (N-i)+(N-j)=2*N-(i+j) ∧ N+(N-i)=2*N-i := by omega

theorem noBoth (h N : K) (ht : (1-2*N)*h^2+6*h+3=0)
    (he : (1-2*N)*h+3=0) : 6*(N+1)=0 := by
  linear_combination (2*N-1)*ht+((1-2*N)*h+3)*he

#print axioms small
#print axioms unique
#print axioms smallRange
#print axioms run
#print axioms boundary
#print axioms residual
#print axioms change
#print axioms singleOrder
#print axioms weight
#print axioms noBoth

end BoundaryRank
