import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RatioDigits

theorem merged (j k m : ℤ) (h : m≤j+k) :
    1+(j-1)+(k-1)≥m-1 ∧ (1+(j-1)+(k-1)=m-1 ↔ j+k=m) := by omega

theorem middle (m : ℤ) (hm : 1≤m) :
    m-1≤2*m-2 ∧ (2*m-2=m-1 ↔ m=1) := by omega

theorem splitCount (i : ℕ) (h : 2≤i) :
    ∃ n : ℕ, 2^(i-1)-1=2*n+1 := by
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le h
  rw [hj,show 2+j-1=j+1 by omega,pow_succ]
  have hp : 0<(2:ℕ)^j := by exact Nat.pow_pos (by decide)
  exact ⟨2^j-1,by omega⟩

theorem higher (j k m a b t : ℤ) (hm : j+k≥m+t-1)
    (ht : 0≤t) (ha : j+1≤a) (hb : k≤b) : m-1<a+b := by omega

theorem least (j k m a b : ℤ) (hm : j+k≥m)
    (ha : j+1≤a) (hb : k-1≤b) : m-1<a+b := by omega

theorem oddWeight (s t : ℤ) : (s-1)+1+(1+t)=s+1+t := by omega

theorem low (s s' a b x y z : ℤ) (hs : s'=s+1-b)
    (hn : 0≤a) (ht : 0≤b) (he : 0<a ∨ 0<b)
    (hx : x=s-1) (hy : y=s+1+a) (hz : z=s'-1) :
    2*y-x-z=3+2*a+b ∧ 4≤2*y-x-z := by omega

theorem quadratic {K : Type*} [CommRing K] (q t : K) :
    let h:=2*t-1
    (1-2*(2*q+1))*h^2+6*h+3= -4*((4*q+1)*t^2-4*(q+1)*t+q+1) := by
  dsimp only
  ring

theorem translation {K : Type*} [CommRing K] (q u : K) :
    (4*q+1)*(1+u)^2-4*(q+1)*(1+u)+q+1=(4*q+1)*u^2+(4*q-2)*u+q-2 := by ring

theorem uniqueMin (r : ℚ) (hr : r=3/2) (k : ℤ) :
    ((k:ℚ)<1+r ∧ (k:ℚ)<2*r) ∨ (1+r<(k:ℚ) ∧ 1+r<2*r) := by
  by_cases hk : k≤2
  · have hl : (k:ℚ)≤2 := by exact_mod_cast hk
    left; constructor <;> linarith
  · have hl : 3≤(k:ℚ) := by exact_mod_cast (show 3≤k by omega)
    right; constructor <;> linarith

theorem first (r : ℚ) (hp : 0<r) (hs : r<3/2) :
    2*r<3 ∧ 2*r<3+r ∧ 2*r<3*r ∧ 2*r<4 ∧ 2*r<2+r := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem last (r : ℚ) (hs : 3/2<r) :
    3<3+r ∧ 3<2*r ∧ 3<3*r ∧ 3<4 ∧ 3<2+r := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem opposite (r A F G : ℚ) (hA : 0<A)
    (hh : (r<3/2 ∧ F=2*r ∧ G=2*r) ∨ (3/2<r ∧ F=3 ∧ 3<G)) :
    2*F-4-A-G<0 := by rcases hh with ⟨_,_,_⟩|⟨_,_,_⟩ <;> linarith

theorem obstruction (a b : ℚ) (ha : 4≤a) (hb : b<0) (he : a=b) : False := by
  linarith

#print axioms merged
#print axioms middle
#print axioms splitCount
#print axioms higher
#print axioms least
#print axioms oddWeight
#print axioms low
#print axioms quadratic
#print axioms translation
#print axioms uniqueMin
#print axioms first
#print axioms last
#print axioms opposite
#print axioms obstruction

end RatioDigits
