import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Basic.Real.Basic

namespace CriticalPieces

theorem regularCount (L a b p s g : ℕ)
    (ha : a ≤ L) (hb : b ≤ p) (hs : b ≤ s)
    (he : a + 2*b = L + s + p + 2*g) :
    a = L ∧ p = b ∧ s = b ∧ g = 0 := by
  omega

theorem uniqueWeight (b s n : ℕ) (hb : 0 < b)
    (hn : 1 ≤ n) (h : n * b ≤ s) (he : s ≤ b) : n = 1 := by
  by_contra hh
  have h' : 2 ≤ n := by omega
  have h'' := Nat.mul_le_mul_right b h'
  omega

theorem oneCenter (r g e d l : ℕ)
    (he : l = e*d) (hle : g ≤ r)
    (hc : g < r → r*l < r*(e*d)) : r = g := by
  by_contra hh
  have ht := hc (by omega)
  rw [he] at ht
  exact lt_irrefl _ ht

theorem mixedOrder (R E a D L d S : ℝ)
    (hD : 0 < D) (h1 : L = E*D) (h2 : L = d + a*D)
    (h3 : R*L = a*d+D*(S+R*a)) :
    S = (R-a)*(E-a) := by
  apply mul_left_cancel₀ hD.ne'
  linear_combination (R-a) * h1 + a*h2 - h3

theorem gcdEquality (R E a g : ℕ)
    (ha : a < R) (he : a < E) (hg : g ∣ R-a)
    (hs : (R-a)*(E-a) ≤ g*(E-a)) : g = R-a := by
  have h1 := Nat.le_of_dvd (Nat.sub_pos_of_lt ha) hg
  exact Nat.le_antisymm h1 (Nat.le_of_mul_le_mul_right hs (Nat.sub_pos_of_lt he))

theorem allMaximal (N x z s : ℕ)
    (hx : x ≤ z) (hs : s ≤ N*z + x)
    (he : s = (N+1)*z) : x = z := by
  rw [Nat.add_mul, Nat.one_mul] at he
  omega

theorem mixedParameters (R a G n E t D : ℕ)
    (ha : a + G = R) (hR : R = n*G) (he : a+t = E) :
    t*D + R*D = (E+G)*D ∧ a+G = n*G := by
  constructor
  · rw [← Nat.add_mul]
    congr 1
    omega
  · omega

#print axioms regularCount
#print axioms uniqueWeight
#print axioms oneCenter
#print axioms mixedOrder
#print axioms gcdEquality
#print axioms allMaximal
#print axioms mixedParameters

end CriticalPieces
