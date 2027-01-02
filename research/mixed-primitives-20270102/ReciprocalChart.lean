import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace ReciprocalChart

variable {K : Type*} [Field K]

theorem firstJac (X h : K) (hx : X*h = 1) :
    -(h^2)*X^3 = -X := by
  linear_combination (-h*X^2-X) * hx

theorem atSection (c f g X : K) (hc : c ≠ 0) (hx : X ≠ 0)
    (hj : f*g = -c*X) : f ≠ 0 := by
  intro h
  rw [h, zero_mul] at hj
  exact mul_ne_zero (neg_ne_zero.mpr hc) hx hj.symm

theorem jacReverse (z s B T : K) (hz : z*s = 1) :
    z^2 * ((-B)*0-T*(-s^2)) = T := by
  linear_combination (z*s+1)*T * hz

theorem reverseLead (a b t p : K) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : t ≠ 0) (hp : p = a*b*t) : p ≠ 0 := by
  rw [hp]
  exact mul_ne_zero (mul_ne_zero ha hb) ht

theorem indexFormula (k a : ℤ) :
    (3*k-1)*(1+3*a) = 3*(k+a*(3*k-1))-1 := by ring

theorem paramShift (k a : ℤ) :
    k*(1+3*a)-(k+a*(3*k-1)) = a := by ring

theorem secondIndex (k a : ℤ) :
    k-1+a*(3*k-4) = (k+a*(3*k-1))-(1+3*a) := by ring

theorem changeWeight (k a i j : ℤ) :
    (1+3*a)*(k*i-j) = (k+a*(3*k-1))*i-(1+3*a)*j+a*i := by ring

theorem cap (a n i d p : ℤ) (ha : 0 ≤ a) (hn : 1+3*a = n)
    (hi : i ≤ 3*d) (hp : n*p ≤ d+a*i) : p ≤ d := by
  have hh := mul_le_mul_of_nonneg_left hi ha
  have h : n*p ≤ n*d := by rw [← hn] at hp ⊢; linarith
  exact le_of_mul_le_mul_left h (by omega)

theorem capTop (a n i d : ℤ) (ha : 0 < a) (hn : 1+3*a = n)
    (hi : i ≤ 3*d) (hp : n*d ≤ d+a*i) : i = 3*d := by
  rw [← hn] at hp
  have : a*(3*d) ≤ a*i := by linarith
  exact le_antisymm hi (le_of_mul_le_mul_left this ha)

theorem inverseScale (r k : ℤ) : -r-1+(r-k+1) = -k := by omega

theorem lowIndex (r k : ℤ) (hr : 2 ≤ r) (hk : r < k) :
    r-k+1 ≤ 0 ∧ 1 ≤ k-r ∧ k-r ≤ k-2 := by omega

theorem edgeF (u n i j : ℤ) (h : u*i - n*j = u) :
    u*(i-1) = n*j := by linarith

theorem edgeG (u n i j : ℤ) (h : u*i - n*j = u-n) :
    u*(i-1) = n*(j-1) := by linarith

theorem edgeJac (f g F G T n u : K) :
    (f+n*T*F)*(g+u*T*G)-(u*T*F)*(g+n*T*G) =
        f*g+u*T*f*G-(u-n)*T*F*g := by ring

theorem edgeOrder (u v r s : ℤ) :
    u*(r+s)-v*r = (u-v)*r+u*s := by ring

#print axioms firstJac
#print axioms atSection
#print axioms jacReverse
#print axioms reverseLead
#print axioms indexFormula
#print axioms paramShift
#print axioms secondIndex
#print axioms changeWeight
#print axioms cap
#print axioms capTop
#print axioms inverseScale
#print axioms lowIndex
#print axioms edgeF
#print axioms edgeG
#print axioms edgeJac
#print axioms edgeOrder

end ReciprocalChart
