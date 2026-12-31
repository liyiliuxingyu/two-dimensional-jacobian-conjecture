import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Algebra.GroupWithZero.Basic

namespace CubicGap

theorem petalBound (m d : ℕ) (hm : 3 ≤ m) (hd : 3 ≤ d)
    (hc : m*d+3 ≤ 2*m+2*d) : m=3 ∧ d=3 := by
  constructor
  · nlinarith
  · nlinarith

theorem squareRows {R : Type*} [CommRing R] (x S A B : R)
    (h : x^3+A*x+B=S) :
    (3*x^2+A)^2 = -3*A*x^2+9*(S-B)*x+A^2 ∧
    x*(3*x^2+A)^2=9*(S-B)*x^2+4*A^2*x-3*A*(S-B) := by
  constructor
  · linear_combination 9*x*h
  · linear_combination (9*x^2-3*A)*h

theorem rowSum {R : Type*} [CommRing R] (a b c A S B : R) :
    3*(A^2*a-3*A*(S-B)*b+A*c) + A*(-3*A*a+9*(S-B)*b+3*c)=6*A*c := by
  ring

theorem rowDiff {R : Type*} [CommRing R] (a b c A S B : R) :
    3*(A^2*a-3*A*(S-B)*b+A*c) - A*(-3*A*a+9*(S-B)*b+3*c)=
    6*A*(A*a-3*(S-B)*b) := by
  ring

theorem firstErrors (v e d : ℤ) (hv : v<e) (he : 1<e) (hd : 3*e≤d) :
    2*v-d-1 < -e ∧ v-1-2*e < -e ∧ 2*e-2*d < e-d ∧ e-d<0 := by
  omega

theorem forcedDerivative (e r : ℕ) (he : 3≤e) (hr : 3≤r) : 2*r<r^2*e := by
  have h : 2*r<r^2 := by nlinarith
  exact lt_of_lt_of_le h (Nat.le_mul_of_pos_right _ (by omega))

theorem lastPower (e r : ℤ) (he : 1<e) : ¬ e ∣ (e-e*r+1) := by
  intro h
  obtain ⟨n,hn⟩ := h
  let k := n+r-1
  have hk : 1=e*k := by
    dsimp [k]
    linear_combination hn
  by_cases hc : k≤0
  · nlinarith
  · have h2 : 1≤k := by omega
    nlinarith

theorem cubicSubst {R : Type*} [CommRing R] (b c k : R)
    (h : b*(b^2-4*c)+16*k=0) :
    2*(25*b^5-128*b^3*c+408*b^2*k+112*b*c^2-480*c*k) = -b*(b^2-4*c)^2 := by
  linear_combination (51*b^2-60*c)*h

theorem cubicCancel {R : Type*} [CommRing R] [IsDomain R]
    (b c k t : R) (h16 : (16:R)≠0)
    (hl : (b^2-4*c)*t≠0)
    (h4 : (b^2-4*c)*(b*(b^2-4*c)+16*k)=0)
    (h2 : (b^2-4*c)*(25*b^5-128*b^3*c+408*b^2*k+112*b*c^2-480*c*k)=0) :
    b=0 ∧ k=0 := by
  have hn : b^2-4*c ≠ 0 := left_ne_zero_of_mul hl
  have hx := (mul_eq_zero.mp h4).resolve_left hn
  have hy := (mul_eq_zero.mp h2).resolve_left hn
  have hz := cubicSubst b c k hx
  rw [hy,mul_zero] at hz
  have hb := neg_eq_zero.mp ((mul_eq_zero.mp hz.symm).resolve_right (pow_ne_zero 2 hn))
  rw [hb,zero_mul,zero_add] at hx
  exact ⟨hb,(mul_eq_zero.mp hx).resolve_left h16⟩

#print axioms petalBound
#print axioms squareRows
#print axioms rowSum
#print axioms rowDiff
#print axioms firstErrors
#print axioms forcedDerivative
#print axioms lastPower
#print axioms cubicSubst
#print axioms cubicCancel

end CubicGap
