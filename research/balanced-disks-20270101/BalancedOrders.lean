import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace BalancedOrders

theorem normalizedWeight (r b N Z s M : ℚ)
    (h : s*b=M*N-1) :
    s*N*r + M*N*Z - Z = s*(N*r+b*Z) := by
  linear_combination -Z*h

theorem coprimeIndex (N b M s t q : ℤ)
    (h : s*b=M*N-1) (hdiv : b*t=N*q) : N ∣ t := by
  refine ⟨M*t-s*q,?_⟩
  linear_combination t*h-s*hdiv

theorem negativeWidth (N b Z r f l T : ℤ)
    (hn : N=f*l) (h : N*T=N*r+b*Z) :
    f*(l*(r-T)) = -b*Z := by
  linear_combination (T-r)*hn-h

theorem shiftedSum (H J G g d : ℤ) (h : H-J-G=2*g*(d-1)) :
    H-J-G+2*g = 2*(g*d) := by
  linear_combination h

theorem strongerBound (H J G g d : ℤ) (hg : 0<g) (hd : 1≤d)
    (h : H-J-G=2*g*(d-1)) : J+G≤H := by
  linarith [mul_nonneg hg.le (sub_nonneg.mpr hd)]

theorem indexIntegral (m h : ℤ) (e : 2*m= -h) : 2 ∣ h := by
  exact ⟨-m,by omega⟩

theorem parityCoefficient (j l p : ℤ)
    (h : l%2=1 ∨ p%2=1) :
    2 ∣ j*(l*j-1)*p - (l*j-j) := by
  rcases (show (∃ a : ℤ, j=2*a) ∨ (∃ a : ℤ, j=2*a+1) by
    by_cases hj : j%2=0
    · exact Or.inl ⟨j/2,by omega⟩
    · exact Or.inr ⟨j/2,by omega⟩) with ⟨a,ha⟩|⟨a,ha⟩
  · rw [ha]
    exact ⟨a*((l*(2*a)-1)*p-l+1),by ring⟩
  · rw [ha]
    rcases h with hl|hp
    · obtain ⟨b,hb⟩ : ∃ b : ℤ, l=2*b+1 := ⟨l/2,by omega⟩
      rw [hb]
      exact ⟨(2*a+1)*(((2*b+1)*a+b)*p-b),by ring⟩
    · obtain ⟨b,hb⟩ : ∃ b : ℤ, p=2*b+1 := ⟨p/2,by omega⟩
      rw [hb]
      exact ⟨(2*a+1)*(b*(l*(2*a+1)-1)+l*a),by ring⟩

theorem orbitParity (N r d j : ℤ) (hp : 2 ∣ d-(N-j)) :
    2 ∣ -d-(r-1)*N-r*N+j := by
  obtain ⟨b,hb⟩ := hp
  exact ⟨-b-r*N+j,by linear_combination -hb⟩

theorem localToGlobal (a b h c : ℤ) (hs : a+b=0)
    (ha : 2 ∣ h-a) (hb : 2 ∣ c-b) : 2 ∣ h+c := by
  omega

theorem oneDegree (d B m e p q h k : ℤ)
    (hi : m*p+e*q=1) (hm : d*m=B*h) (he : d*e=B*k) :
    B ∣ d := by
  refine ⟨h*p+k*q,?_⟩
  linear_combination -d*hi+p*hm+q*he

theorem exactPole (k a r b s : ℚ) (h : r=k*b) (e : s=a+b) :
    k*a+r=k*s := by
  linear_combination h-k*e

theorem strictElevation (N d t a : ℚ) (hn : 0<N) (hd : t<d)
    (h : a+N*t=0) : 0<a+N*d := by
  linarith [mul_lt_mul_of_pos_left hd hn]

theorem equalComponents (a b p q : ℚ) (hp : 0<p) (hq : 0<q)
    (ha : a≤0) (hb : b≤0) (e : 0≤p*a+q*b) : a=0 ∧ b=0 := by
  constructor
  · by_contra h
    linarith [mul_neg_of_pos_of_neg hp (lt_of_le_of_ne ha h),
      mul_nonpos_of_nonneg_of_nonpos hq.le hb]
  · by_contra h
    linarith [mul_neg_of_pos_of_neg hq (lt_of_le_of_ne hb h),
      mul_nonpos_of_nonneg_of_nonpos hp.le ha]

theorem firstSpace (d k E : ℤ) (h : d=1+k+E) (hk : 1≤k)
    (he : 0≤E) : 2≤d := by omega

#print axioms normalizedWeight
#print axioms coprimeIndex
#print axioms negativeWidth
#print axioms shiftedSum
#print axioms strongerBound
#print axioms indexIntegral
#print axioms parityCoefficient
#print axioms orbitParity
#print axioms localToGlobal
#print axioms oneDegree
#print axioms exactPole
#print axioms strictElevation
#print axioms equalComponents
#print axioms firstSpace

end BalancedOrders
