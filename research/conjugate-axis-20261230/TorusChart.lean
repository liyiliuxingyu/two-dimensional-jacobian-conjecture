import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace TorusChart

theorem firstTrue (A B c m : ℤ) (ha : 2≤A) (hc : B*c=A^2-1)
    (hb : m*A≤c) : m*A<c := by
  by_contra hn
  have h : c=m*A := by omega
  subst c
  have q : A*(A-B*m)=1 := by linear_combination -hc
  by_cases ht : A-B*m≤0
  · nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0≤A by omega) ht]
  · have h1 : 1≤A-B*m := by omega
    nlinarith [mul_le_mul_of_nonneg_left h1 (show 0≤A by omega)]

theorem meeting (A B c m : ℤ) (ha : 2≤A) (hb : 1≤B)
    (hm : 1≤m) (hc : B*c=A^2-1) (he : m*B≤A-1)
    (ho : A-1≤1) : A=2 ∧ B=1 ∧ m=1 ∧ c=3 := by
  have h2 : A=2 := by omega
  have h1 : B=1 := by nlinarith
  subst A
  subst B
  norm_num at *
  omega

theorem eigCount (k g : ℤ) (eq : g-k=0) : k=g := by omega

theorem torusEuler (Y Z fixed : ℤ) (hz : Z=3) (hf : fixed=1)
    (eq : Z=2*Y-fixed) : Y=2 := by omega

theorem short (q g k : ℤ) (hk : k=1 ∨ k=2) (eq : 2*q=k*g+1) :
    k=1 := by
  rcases hk with h|h
  · exact h
  · subst k
    omega

theorem smallMonomial (i j : ℤ) (hj : 1≤j) (hd : i+j≤3) :
    0≤2*j-i := by omega

theorem criticalGap (v d : ℤ) (hv : 4≤v) (hd : 4≤d) :
    5<v+d-2 := by omega

theorem chartRelation (s t C : ℤ) :
    (s+C*s^3*t)*t-(t+C*t^3*s)*s=C*s^2*t^2*(s-t) := by ring

theorem gapAfterSwap (s t C a b : ℤ) :
    (s^2+C*s^4*t-a-b*s)-(t^2+C*t^4*s-a-b*t) =
    (s-t)*(s+t+C*s*t*(s^2+s*t+t^2)-b) := by ring

#print axioms firstTrue
#print axioms meeting
#print axioms eigCount
#print axioms torusEuler
#print axioms short
#print axioms smallMonomial
#print axioms criticalGap
#print axioms chartRelation
#print axioms gapAfterSwap

end TorusChart
