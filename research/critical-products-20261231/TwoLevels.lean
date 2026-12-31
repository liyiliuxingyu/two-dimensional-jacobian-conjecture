import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.LinearCombination

namespace TwoLevels

theorem fewValues (k q N s : ℕ) (hn : 2*(q+1) ≤ N) (hs : s ≤ q-1)
    (hbudget : k*N+2 ≤ 2*N+s) : k ≤ 2 := by
  by_contra! h
  have ht := Nat.mul_le_mul_right N (show 3 ≤ k by omega)
  omega

theorem twoCosts (q N r s A B : ℕ) (hn : 2*(q+1) ≤ N) (hc : A+B=q-1)
    (h : N+1 ≤ r+s) (hr : 3*r ≤ N+A) (hs : 4*s ≤ 2*N+B) : False := by
  omega

theorem lastCost (q N r s A B : ℕ) (hn : 2*(q+1) ≤ N) (hc : A+B=q-1)
    (h : N+1 ≤ r+s) (hr : 3*r ≤ N+A) (hs : 2*s ≤ N+B) : 11 ≤ q := by
  omega

theorem twoRoots (q N r s A B : ℕ) (hn : 2*(q+1) ≤ N) (hc : A+B=q-1)
    (h : N+1 ≤ r+s) (hr : 4*r ≤ N+A) (hs : 2*s ≤ N+B) : False := by
  omega

theorem oddCase (c x y : ℕ) (hc : 0<c) (hs : c*x+c*y = 2*c) : x+y=2 := by
  apply Nat.eq_of_mul_eq_mul_left hc
  rw [Nat.left_distrib, hs, Nat.mul_comm]

theorem evenCase (c d x y : ℕ) (hc : 0<c) (hd : 0<d) (hx : 1≤x) (hy : 1≤y)
    (hs : c*x+d*y=c+d) : x=1 ∧ y=1 := by
  have h1 := Nat.mul_le_mul_left c hx
  have h2 := Nat.mul_le_mul_left d hy
  constructor
  · apply Nat.eq_of_mul_eq_mul_left hc
    omega
  · apply Nat.eq_of_mul_eq_mul_left hd
    omega

theorem onePower (q v : ℕ) (hpos : q ≠ 0) (h : ¬ q ∣ v) : 2*Nat.gcd q v ≤ q := by
  have hd := Nat.gcd_dvd_left q v
  have hn : Nat.gcd q v ≠ q := by
    intro he
    exact h (he ▸ Nat.gcd_dvd_right q v)
  obtain ⟨k,hk⟩ := hd
  have h2 : 2 ≤ k := by
    by_contra! hs
    rcases (show k = 0 ∨ k = 1 by omega) with hh|hh
    · rw [hh, Nat.mul_zero] at hk
      exact hpos hk
    · rw [hh, Nat.mul_one] at hk
      exact hn hk.symm
  exact le_trans (Nat.mul_le_mul_right _ h2) (by rw [Nat.mul_comm k]; exact hk.ge)

theorem laurentPell {R : Type*} [CommRing R] (v w P D : R) (hw : v*w=1) :
    (P+(v-w)*D)*(P-(v-w)*D) = P^2-((v+w)^2-4)*D^2 := by
  linear_combination 4*D^2*hw

theorem shortStrict (m d : ℕ) (hm : 4≤m) :
    3*((m+1)*d) + 4 < 4*m*d + 6 := by nlinarith

#print axioms fewValues
#print axioms twoCosts
#print axioms lastCost
#print axioms twoRoots
#print axioms oddCase
#print axioms evenCase
#print axioms onePower
#print axioms laurentPell
#print axioms shortStrict

end TwoLevels
