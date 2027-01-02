import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace CycleWeights

theorem edgeSquare (v w x y : ℚ) :
    -(v*w)*(x-y)^2 = -v*w*x^2+2*v*w*x*y-v*w*y^2 := by ring

theorem weightedContribution (m e n : ℤ)
    (h : m*e = -n) : m*(-2-e) = n-2*m := by
  linear_combination -h

theorem formOrder (a b l n d : ℤ) (h : n=a*b) (ht : d=n*l) :
    n-d-1=a*b*(1-l)-1 := by
  linear_combination (1-l)*h-ht

theorem cycleSum (q h d e r g : ℤ)
    (h₁ : 2*q=2*h+(2*d-2)-2*e) (h₂ : r=1+e-h)
    (h₃ : g=q+r) : g=d := by omega

theorem directionalSum (q h m u v b r d a : ℤ)
    (h₁ : 2*q=2*h+u-2*m-v) (h₂ : r=1-h+v-b)
    (h₃ : q+r ≤ d) (h₄ : a=u+v-2*b) :
    2-2*m+a ≤ 2*d := by omega

theorem localCost (m h q d a : ℤ)
    (h₁ : 2*q=2*h-2*m+a) (h₂ : d*m≤2*a) :
    4*h+(d-4)*m≤4*q := by
  linarith

theorem twoBranches (m h g b r : ℤ)
    (hh : 2*h≤m) (hg : g=m) (hb : 2*b≤m)
    (hr : 1-h+g-b≤r) : 1≤r := by omega

theorem hiddenBranches (m b c r : ℤ)
    (hb : 2*b≤m) (hc : 2*c≤m)
    (hr : 1-m+(m-b)+(m-c)≤r) : 1≤r := by omega

theorem modulusTransfer (p n b t u v : ℤ) (hn : n=1)
    (hp : p=t*n+b*u) (hb : p=b*v) : b ∣ t := by
  rw [hn, mul_one] at hp
  exact ⟨v-u,by linear_combination hb-hp⟩

theorem preimageBlowup (p x y e b A B C : ℤ) (h : p=x+y+e)
    (hx : x=b*A) (hy : y=b*B) (he : -e=b*C) : b ∣ p := by
  refine ⟨A+B-C,?_⟩
  linear_combination h+hx+hy-he

theorem branchBound (m g b : ℤ)
    (hg : b≤g) (hb : 2*b≤m) :
    m≤2*(m+g-2*b) := by omega

theorem exactBranch (m g b : ℤ)
    (hg : b≤g) (hb : 2*b≤m)
    (he : m=2*(m+g-2*b)) : 2*b=m ∧ g=b := by omega

theorem manyRoots (m d R a : ℤ) (h : 2-2*m+a ≤ 2*d)
    (hc : R*m≤2*a) : 4+(R-4)*m≤4*d := by linarith

theorem highRamification (m d R H J G g B : ℤ)
    (hg : 0<g) (h : 4+(R-4)*m≤4*d)
    (ha : H=J+G-2*g+2*g*d) (hb : B=g*m) :
    2*(J+G)+(R-4)*B ≤ 2*H := by
  rw [ha,hb]
  linarith [mul_le_mul_of_nonneg_left h hg.le]

theorem pairIdentity (a b g : ℤ) :
    1+g-a-b=(g-a*b)+(a-1)*(b-1) := by ring

theorem twoRoots (a b g : ℤ) (ha : 1≤a) (hb : 1≤b)
    (hd : a*b≤g) (he : 1+g-a-b≤0) :
    (a=1 ∧ b=g) ∨ (b=1 ∧ a=g) := by
  have hp := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)
  have hz : (a-1)*(b-1)=0 := by linarith
  rcases mul_eq_zero.mp hz with h|h
  · have : a=1 := by omega
    rw [this, one_mul] at hd
    omega
  · have : b=1 := by omega
    rw [this, mul_one] at hd
    omega

theorem unitMarkers (g d b c : ℤ) (hb : b=1) (hc : c=1)
    (he : 1+g-b-c≤d) : g-1≤d := by omega

#print axioms edgeSquare
#print axioms weightedContribution
#print axioms formOrder
#print axioms cycleSum
#print axioms directionalSum
#print axioms localCost
#print axioms twoBranches
#print axioms hiddenBranches
#print axioms modulusTransfer
#print axioms preimageBlowup
#print axioms branchBound
#print axioms exactBranch
#print axioms manyRoots
#print axioms highRamification
#print axioms pairIdentity
#print axioms twoRoots
#print axioms unitMarkers

end CycleWeights
