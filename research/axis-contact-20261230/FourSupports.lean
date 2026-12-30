import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FourSupports

theorem negativeA (a b e f : ℤ) (he : 0<e) (hf : 0<f)
    (rel : b*e=(a-1)*f) (hr : a+3*b<0) : a≤0 ∧ b<0 := by
  have ha : a≤0 := by
    by_contra hn
    have ha : 1≤a := by omega
    have hb : b<0 := by omega
    nlinarith
  have hb : b<0 := by
    by_contra hn
    have : 0≤b := by omega
    nlinarith
  exact ⟨ha,hb⟩

theorem zeroA (b c : ℤ) (hb : 1≤b) (h : b*c= -1) : b=1 ∧ c= -1 := by
  have hc : c<0 := by
    by_contra hn
    have : 0≤c := by omega
    nlinarith
  have : b=1 := by
    by_contra hn
    have h2 : 2≤b := by omega
    have h3 : c≤ -1 := by omega
    nlinarith
  subst b
  simp_all

theorem nonnegativeC (k b c : ℤ) (hk : 1≤k) (hb : 1≤b) (h : b*c=k^2-1) :
    0≤c := by
  by_contra hn
  have : c<0 := by omega
  nlinarith

theorem trueAxis (k b e f z : ℤ) (hb : 0<b) (hz : 0<z)
    (h : e*b=(k+1)*f) (hk : 1≤k) (hh : z*b≤f) : z*k<e := by
  have h1 := mul_le_mul_of_nonneg_left hh (show 0≤k+1 by omega)
  by_contra hn
  have h2 := mul_le_mul_of_nonneg_right (le_of_not_gt hn) (le_of_lt hb)
  nlinarith

theorem ordinary (m k b : ℤ) (hb : 1≤b) (hk : 1≤k)
    (he : m*b=k-1+b) (ho : k-1+b≤1) : m=1 ∧ k=1 ∧ b=1 := by
  have h : b=1 := by omega
  subst b
  simp at he
  omega

theorem omitted (m b : ℤ) (hm : 1≤m) (hb : 1≤b) : 1<2*m*b := by nlinarith

theorem primeSmall (q n : ℕ) (h : 2≤q) (hu : q≤4) (hn : n=7 ∨ n=11) :
    ¬ q ∣ n := by
  have hq : q=2 ∨ q=3 ∨ q=4 := by omega
  rcases hq with rfl|rfl|rfl <;> rcases hn with rfl|rfl <;> decide

theorem criticalGrowth (n : ℤ) (h : 3≤n) :
    2*(n-1)+1<3*(n-1) ∧ (n-1)+n<3*(n-1) := by omega

variable {K : Type*} [Field K]

theorem diffSquare (a b c : K) :
    (a^2-b-c)^2-4*b*c=(a^2+b-c)^2-4*a^2*b := by ring

theorem reduction (a b h c d : K) :
    (a*b-1)+a*(h+c*a)+d=a*(b+h+c*a)-(1-d) := by ring

theorem thirdChart (s t c m b : K) :
    (c*s*t-m*b-1)*s^2=c*s^3*t-m*b*s^2-s^2 := by ring

#print axioms negativeA
#print axioms zeroA
#print axioms nonnegativeC
#print axioms trueAxis
#print axioms ordinary
#print axioms omitted
#print axioms primeSmall
#print axioms criticalGrowth
#print axioms diffSquare
#print axioms reduction
#print axioms thirdChart

end FourSupports
