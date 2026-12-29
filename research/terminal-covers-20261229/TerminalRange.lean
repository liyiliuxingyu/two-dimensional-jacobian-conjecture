import Mathlib.Tactic.Linarith
namespace TerminalRange

theorem two_defects (b a c : ℤ)
    (ha : b ≤ 2*a) (hc : b ≤ 2*c) (total : a+c ≤ b-1) : False := by
  omega

theorem single_defect (b e d : ℤ)
    (cost : b-d = b-1) (size : b=e*d) : e=b := by
  have : d=1 := by omega
  rw [this, mul_one] at size
  exact size.symm

theorem long_cycle (p q m h u : ℤ)
    (hp : q < p) (hq : 2 ≤ q) (hm : 1 ≤ m)
    (hh : 1 ≤ h) (bound : h ≤ p)
    (lu : h*u=(p+q)*m-1) : 2 ≤ u := by
  by_contra! eq
  have hu : u ≤ 1 := by omega
  nlinarith [mul_nonneg (show 0 ≤ p+q by omega) (show 0 ≤ m-1 by omega)]

theorem low_degree (p q m h n : ℤ)
    (hp : q < p) (hq : 2 ≤ q) (hm : 1 ≤ m)
    (hh : 1 ≤ h) (bound : h ≤ p) (side : h ≤ q ∨ h ≤ q*m-1)
    (deg : h*n=p*(q*m)) (short : n < 8) : p ≤ 7 ∧ m ≤ 3 := by
  have nne : h*n ≤ 7*h := by nlinarith
  have ppos : 0 ≤ p := by omega
  have qm : q ≤ q*m := by nlinarith
  have qpos : 0 < q*m := by omega
  have lower : 2*m ≤ q*m := by nlinarith
  have hqm : h ≤ q*m := by omega
  constructor
  · by_contra! contra
    nlinarith
  · by_contra! contra
    have eight : 8 ≤ q*m := by omega
    nlinarith

theorem few_fixed (p q m h : ℤ)
    (hp : q < p) (hq : 2 ≤ q) (hm : 1 ≤ m)
    (bound : h ≤ p) (side : h ≤ q ∨ h ≤ q*m-1)
    (few : ((q-2)*p+(p-q))*m + 1 ≤ 2*h) :
    (q=2 ∧ m ≤ 5 ∧ p ≤ 5) ∨ (q=3 ∧ m=1 ∧ p ≤ 4) := by
  have ppos : 0 < p := by omega
  have extra : 0 ≤ (p-q)*m := by nlinarith
  have cut : (q-2)*m < 2 := by
    by_contra! contra
    nlinarith [mul_le_mul_of_nonneg_left contra ppos.le]
  have small : q ≤ 3 := by nlinarith
  by_cases b : q=2
  · subst q
    left
    have main : (p-2)*m+1 ≤ 2*h := by simpa using few
    have m5 : m ≤ 5 := by
      by_contra! big
      nlinarith
    have p5 : p ≤ 5 := by
      by_contra! big
      by_cases tiny : m=1
      · subst m
        nlinarith [show h ≤ 2 by omega]
      · nlinarith [show h ≤ 2*m-1 by omega]
    exact ⟨rfl,m5,p5⟩
  · have b3 : q=3 := by omega
    subst q
    have one : m=1 := by nlinarith
    subst m
    have three : h ≤ 3 := by omega
    right
    exact ⟨rfl, rfl, by nlinarith⟩

#print axioms two_defects
#print axioms single_defect
#print axioms long_cycle
#print axioms low_degree
#print axioms few_fixed

end TerminalRange
