import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace EndWeight

theorem endpoint (S u v z : ℤ) (h : u+z*v<S) (E : ℤ) (he : 0<E) :
    (1+u+z*v)*E < (S+1)*E := by
  exact mul_lt_mul_of_pos_right (by omega) he

theorem binaryEndpoint (p u v z : ℤ) (h : 2*u ≤ p+1) (g : 2*z*v ≤ p) :
    u+z*v < p+2 := by linarith

theorem independent (a i j n : ℤ) :
    2*j - 2*(i+j) = -2*i ∧
    (2*j+1) - 2*(1+i+j) = -2*i-1 ∧
    (2*a+1)*n + 2*j - 2*(a*n+j) = n := by
  constructor
  · ring
  constructor <;> ring

theorem lowPart (x y q M e : ℤ) (hq : 0<q) (he : 0<e)
    (lower : y ≤ 2*x) (wt : 2*x+(q-1)*y ≤ (q*M-1)*e) :
    y < M*e := by
  by_contra! neg
  have prod := mul_le_mul_of_nonneg_left neg (le_of_lt hq)
  nlinarith

theorem shortPart (n j q M e : ℤ) (hq : 0<q) (hn : n<e)
    (wt : (q*M-1)*n + 2*q*j ≤ (q*M-1)*e) :
    M*n+2*j < M*e := by
  by_contra! neg
  have prod := mul_le_mul_of_nonneg_left neg (le_of_lt hq)
  nlinarith

theorem companion (a e : ℤ) : (2*a+1)*e-2*(a*e)=e := by ring

theorem profile (q p M g e : ℤ) (rel : q*M=2*g+1) (high : p=g*e) :
    (p+q)*M-1-g = g*(M*e+1) := by
  rw [high]
  linear_combination rel

#print axioms endpoint
#print axioms binaryEndpoint
#print axioms independent
#print axioms lowPart
#print axioms shortPart
#print axioms companion
#print axioms profile

end EndWeight
