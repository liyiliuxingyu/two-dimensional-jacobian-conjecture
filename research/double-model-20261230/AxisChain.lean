import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Int.Basic

namespace AxisChain

theorem stepA (a k b : ℤ) :
    (2*a+1)*((1-a*k)*b) = b-a*(((2*a+1)*k-2)*b) := by ring

theorem stepC (a v b : ℤ) :
    (2*a+1)*((1+2*v)*b) = b+2*((a+(2*a+1)*v)*b) := by ring

theorem stepE (v b : ℤ) : 3*(-v*b) = b-(3*v+1)*b := by ring

theorem weightW (a e D b h : ℤ)
    (top : (2*a+1)*e = a*D-1) (second : (2*a+1)*h = b-a*D) :
    (2*a+1)*(D*(1+a*e)+(a*D+1)*h) = D+b+a*D*b := by
  linear_combination a*D*top + (a*D+1)*second

theorem weightS (a e D b h v : ℤ)
    (top : (2*a+1)*e = a*b-1) (second : (2*a+1)*h = b+2*D)
    (deg : D = (a+(2*a+1)*v)*b) :
    (2*a+1)*((a+1)*h-D+b*(a*e+v*a*b)) = D+b+a*D*b := by
  linear_combination a*b*top + (a+1)*second - a*b*deg

theorem adjacent (a D b z t : ℤ)
    (eq : (2*a+1)*z = D+b+a*D*b) (mult : t ∣ z) :
    (2*a+1)*t ∣ (1+a*D)*(1+a*b)-1 := by
  obtain ⟨k, hk⟩ := mult
  refine ⟨a*k, ?_⟩
  rw [hk] at eq
  linear_combination -a*eq

theorem jump (M u v w : ℤ) (h : M ∣ u*v-1) (g : M ∣ v*w-1) :
    M ∣ w-u := by
  obtain ⟨k, hk⟩ := h
  obtain ⟨j, hj⟩ := g
  refine ⟨u*j-w*k, ?_⟩
  linear_combination u*hj - w*hk

theorem oddEnd (a t e : ℤ) (ha : 0 < a) (ht : 0 < t) (he : t ∣ e)
    (odd : (2*a+1)*t ∣ (1+a)*(2+(2*a+1)*e)-1) : t = 1 := by
  obtain ⟨j,hj⟩ := he
  obtain ⟨k,hk⟩ := odd
  rw [hj] at hk
  have mul : (2*a+1)*(1-t*(k-(1+a)*j)) = 0 := by
    linear_combination hk
  have one : t*(k-(1+a)*j) = 1 := by
    rcases mul_eq_zero.mp mul with h | h
    · omega
    · omega
  have pos : 0 < k-(1+a)*j := pos_of_mul_pos_right (by rw [one]; omega) (by omega)
  have upper := mul_le_mul_of_nonneg_left (show 1 ≤ k-(1+a)*j by omega) (le_of_lt ht)
  nlinarith

#print axioms stepA
#print axioms stepC
#print axioms stepE
#print axioms weightW
#print axioms weightS
#print axioms adjacent
#print axioms jump
#print axioms oddEnd

end AxisChain
