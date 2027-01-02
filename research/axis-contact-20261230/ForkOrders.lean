import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace ForkOrders

theorem leading (s i n : ℤ) : 2*(n-s*i)-2*i=2*(n-(s+1)*i) := by ring

theorem oddPivot (s n i : ℤ) : 2*(n-s*i)-(2*i-1)≠0 := by omega

theorem singularColumn (s k : ℤ) (hk : 0≤k) :
    0≤k ∧ s*k≤(s+1)*k := by exact ⟨hk,by nlinarith⟩

theorem shiftDivides (s a : ℤ) : (s+1) ∣ s*a ↔ (s+1) ∣ a := by
  constructor
  · rintro ⟨k,h⟩
    refine ⟨a-k,?_⟩
    linear_combination -h
  · rintro ⟨k,h⟩
    refine ⟨s*k,?_⟩
    linear_combination s*h

theorem highPole (s l : ℤ) (hs : 2≤s) (hl : 1≤l) :
    s*l<s+1 ↔ l=1 := by
  constructor
  · intro h
    by_contra hh
    have : 2≤l := by omega
    nlinarith
  · rintro rfl
    omega

theorem kernelDivides (v a : ℤ) : 2*v+1 ∣ v*a ↔ 2*v+1 ∣ a := by
  constructor
  · rintro ⟨k,h⟩
    refine ⟨a-2*k,?_⟩
    linear_combination -2*h
  · rintro ⟨k,h⟩
    refine ⟨v*k,?_⟩
    linear_combination v*h

theorem tieBound (v m : ℤ) (hv : 1≤v) (hm : 2≤m) :
    v*(m-1)<2*v+1 ↔ m=2 ∨ m=3 := by
  constructor
  · intro h
    by_contra hh
    have : 4≤m := by omega
    nlinarith
  · rintro (rfl|rfl) <;> nlinarith

theorem defectTwo (v : ℤ) : 2*v+2-2*(2*v+1-v)=0 := by ring

theorem defectThree (s : ℤ) : s+2-3*((s+1)-s)=s-1 := by ring

variable {K : Type*} [Field K]

theorem highRatio (t a b w : K) (h : t*(a+b)=w*a) : t*b=(w-t)*a := by
  linear_combination h

theorem doubleRoot (r c : K) (hc : c^2=r) :
    -r*(-1:K)=c^2 := by rw [hc]; ring

theorem tripleRoot (v r c a : K) (h1 : (2*v-1)*a=-3*c) (h2 : r*a=c^3)
    (hc : c≠0) : (2*v-1)*c^2=-3*r := by
  apply mul_left_cancel₀ hc
  linear_combination r*h1-(2*v-1)*h2

#print axioms leading
#print axioms oddPivot
#print axioms singularColumn
#print axioms shiftDivides
#print axioms highPole
#print axioms kernelDivides
#print axioms tieBound
#print axioms defectTwo
#print axioms defectThree
#print axioms highRatio
#print axioms doubleRoot
#print axioms tripleRoot

end ForkOrders
