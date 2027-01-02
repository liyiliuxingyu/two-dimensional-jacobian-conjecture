import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace FirstSplits

theorem slopeIdentity (r d E D J t : ℚ)
    (h : t*E=D*(d-1)) (hj : J=r*(D*(d-1)-E)) :
    J=r*E*(t-1) := by linear_combination hj-r*h

theorem localDivisor (r J l D a : ℤ)
    (h : r=J*l) (he : D*a=r) : D ∣ J*l := by
  exact ⟨a,by omega⟩

theorem properDivisor (D l J x y p : ℤ)
    (hb : x*D+y*J=1) (hd : l*J=D*p) :
    D ∣ l := by
  refine ⟨x*l+y*p,?_⟩
  linear_combination -l*hb+y*hd

theorem positiveCoefficient (n b l d E : ℚ)
    (h : l*E=n*(d-1)) (hd : 0<d) (hn : 0<n)
    (hb : b*d≤E) (hl : 0<l) : l*b<n := by
  by_contra! a
  linarith [mul_le_mul_of_nonneg_left hb hl.le, mul_le_mul_of_nonneg_right a hd.le]

theorem gcdGreater (n b l v h : ℤ)
    (hv : 0<v) (h1 : n=v*h) (hl : v≤l) (hk : l*b<n) (hb : 0<b) :
    b<h := by
  by_contra! he
  linarith [mul_le_mul_of_nonneg_left he hv.le, mul_le_mul_of_nonneg_right hl hb.le]

theorem localLower (m a b v j L : ℤ) (ha : a=b*v) (hh : 2≤v)
    (hb : 0<b) (hj : 0≤j) (hl : L=m+a-2*b+2*j) : m≤L := by
  linarith [mul_le_mul_of_nonneg_left hh hb.le]

theorem integerDecrease (J K r f D a t E : ℚ)
    (h : J=r*(D*(t-1)-E)) (e : K=r*f*(a*(t-1)-E)) :
    J-K=r*((D-f*a)*(t-1)+(f-1)*E) := by
  linear_combination h-e

theorem endpointLarger (S s g Z a J : ℤ)
    (hs : 0<s) (hS : s+2≤S) (hZ : 1≤Z) (hm : 1≤g*a)
    (h : s*J=(S*g*a-1)*Z) : g*a<J := by
  have he := mul_le_mul_of_nonneg_right hS (show 0≤g*a by omega)
  have hw : 0<S*g*a-1 := by
    linarith [mul_pos hs (show 0<g*a by omega)]
  by_contra! hn
  linarith [mul_le_mul_of_nonneg_left hn hs.le, mul_le_mul_of_nonneg_left hZ hw.le]

theorem threeDegree (d l : ℤ) (h : 2≤l) (hl : l<3)
    (he : l*d=3*(d-1)) : d=3 := by
  have : l=2 := by omega
  rw [this] at he
  omega

theorem fourDegree (d l : ℤ) (h : 2≤l) (hl : l<4)
    (he : l*d=4*(d-1)) : (l=2 ∧ d=2) ∨ (l=3 ∧ d=4) := by
  rcases (show l=2 ∨ l=3 by omega) with h2|h3
  · rw [h2] at he
    omega
  · rw [h3] at he
    omega

theorem lowerRay (d a : ℚ) (hd : 1<d)
    (h : 3*(2*d-a)=4*(d-1)) : 1<a := by linarith

theorem endTooSmall (a g j : ℤ) (ha : 2≤a) (hg : 1≤g)
    (hj : j≤2) (he : g*a<j) : False := by
  linarith [mul_le_mul_of_nonneg_right hg (show 0≤a by omega)]

theorem firstFive (s S g Z : ℤ)
    (hS : s+2≤S) (hs : 0<s) (hg : 1≤g) (hZ : 1≤Z)
    (h : (3*S*g-1)*Z=5*s) : g=1 ∧ Z=1 := by
  have he := mul_le_mul_of_nonneg_right hg (show 0≤Z by omega)
  have hb : 0<3*S-1 := by omega
  have hw : g*Z<2 := by
    by_contra! hc
    linarith [mul_le_mul_of_nonneg_left hc hb.le]
  have hn := mul_le_mul_of_nonneg_left hZ (show 0≤g by omega)
  omega

theorem lastModulus (u v s : ℤ) (hu : v<u) (hv : 1<v)
    (h : 5*s=3*(u+v)-1) : u<2*s ∧ v<s := by omega

theorem parameterForm (u v : ℤ) (hv : 1<v) (h : 5*u=3*(u+v)-1) :
    ∃ k : ℤ, 1≤k ∧ u=3*k+1 ∧ v=2*k+1 := by
  exact ⟨v/2,by omega⟩

theorem equalDirections (a b c : ℤ)
    (hb : 2*b≤a) (hc : 2*c≤a) (h : a≤b+c) :
    a=2*b ∧ a=2*c := by omega

theorem oddBranch (m p q : ℤ) (h : m=2*p+1)
    (hd : m ∣ q*(m-2)) : m ∣ q := by
  obtain ⟨a,ha⟩ := hd
  refine ⟨p*a+(1-p)*q,?_⟩
  linear_combination p*ha-q*h

#print axioms slopeIdentity
#print axioms localDivisor
#print axioms properDivisor
#print axioms positiveCoefficient
#print axioms gcdGreater
#print axioms localLower
#print axioms integerDecrease
#print axioms endpointLarger
#print axioms threeDegree
#print axioms fourDegree
#print axioms lowerRay
#print axioms endTooSmall
#print axioms firstFive
#print axioms lastModulus
#print axioms parameterForm
#print axioms equalDirections
#print axioms oddBranch

end FirstSplits
