import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Rat.Defs

namespace ExcessNode

theorem degreeSlope {D N v : ℚ}
    (h : N < D) (hd : D*v ≤ N+N*(v-1)) : v ≤ 0 := by
  by_contra! hpos
  nlinarith

theorem otherSlope {D N v : ℚ}
    (h : N < D) (hd : D*v ≤ D+N*(v-1)) : v ≤ 1 := by
  by_contra! hpos
  nlinarith

theorem incoming {s F m : ℤ}
    (hs : 1 ≤ s) (hi : m*s < 1+F*s) : m ≤ F := by
  by_contra! h
  have hh : F+1 ≤ m := by linarith
  nlinarith

theorem outgoing {e d l m : ℤ}
    (he : 0 < e) (hl : 0 < l) (h : e+d*l ≤ m*l) : d < m := by
  by_contra! hh
  nlinarith

theorem needExtra {r y F : ℤ} (he : F-1=(y-1)*r)
    (h : F=y*r) : F=y := by
  have hr : r=1 := by linarith
  rw [h,hr,mul_one]

theorem denominator {q d u n m e : ℤ}
    (hq : 1 ≤ q) (hu : 0 ≤ u) (hn : 1 ≤ n) (hm : 2 ≤ m)
    (hd : m < d) (h : e-n*u=q*d) : m+1 ≤ e ∧ 3 ≤ e := by
  have hh : m+1 ≤ d := by linarith
  constructor <;> nlinarith

theorem terminalIncrease {p q b M m l n d e : ℤ}
    (hp : 0 < p) (hq : 2 ≤ q) (hb : 0 < b)
    (hM : 0 < M) (hl : 0 < l) (hn : 0 < n)
    (hd : 1 ≤ d) (he : 0 < e)
    (h₁ : n*M=b*(e+d*l)) (h₂ : n*((p+q)*M-1) ≤ p*m*l) :
    b < m := by
  have h3 : b*l < n*M := by
    have h4 : l < e+d*l := by nlinarith
    rw [h₁]
    exact mul_lt_mul_of_pos_left h4 hb
  have h4 : p*M < (p+q)*M-1 := by nlinarith
  have h5 := mul_lt_mul_of_pos_left h3 hp
  have h6 := mul_lt_mul_of_pos_left h4 hn
  have h7 : (p*l)*b < (p*l)*m := by linarith
  exact lt_of_mul_lt_mul_left h7 (mul_pos hp hl).le

theorem uniqueAxis {r e f k : ℤ} (h : e=r*f) (hr : 0 < r)
    (hi : 1 ≤ f) (hk : r ≤ k) (hf : 1 < f → r=k) :
    r=k ↔ k ≤ e := by
  constructor
  · intro he
    nlinarith
  · intro he
    by_cases hgt : 1 < f
    · exact hf hgt
    · have h1 : f=1 := by linarith
      rw [h1,mul_one] at h
      linarith

#print axioms degreeSlope
#print axioms otherSlope
#print axioms incoming
#print axioms outgoing
#print axioms needExtra
#print axioms denominator
#print axioms terminalIncrease
#print axioms uniqueAxis

end ExcessNode
