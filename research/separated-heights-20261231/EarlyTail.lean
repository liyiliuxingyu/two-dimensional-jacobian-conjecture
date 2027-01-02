import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace EarlyTail

open Polynomial
variable {K : Type*} [Field K]

theorem difference (R P D : K) :
    (R*(2*P^3+3*P*D))^2-4*R^2*(P^2+D)^3 =
    -R^2*D^2*(3*P^2+4*D) := by
  ring

theorem longFactor (P D : K[X]) (a b : K) (ha : a ≠ 0)
    (h : D.natDegree < 2*P.natDegree) :
    (C a * P^2 + C b * D).natDegree = 2*P.natDegree := by
  have hs : (C b * D).natDegree ≤ D.natDegree := by
    simpa using natDegree_mul_le (p := C b) (q := D)
  have he : (C a * P^2).natDegree = 2*P.natDegree := by
    rw [natDegree_C_mul ha, natDegree_pow]
  exact (natDegree_add_eq_left_of_natDegree_lt
    (show (C b * D).natDegree < (C a * P^2).natDegree by omega)).trans he

theorem obstruct (P D E L H : K[X]) (a b r : K)
    (ha : a ≠ 0) (hr : r ≠ 0) (hD : D ≠ 0)
    (hj : 3 ≤ P.natDegree) (hsmall : 2*D.natDegree < P.natDegree)
    (hE : E.natDegree = P.natDegree+2)
    (hH : H.natDegree = 3*P.natDegree)
    (he : L*H = E + C r * D^2 * (C a * P^2 + C b * D)) : False := by
  have hl := longFactor P D a b ha (by omega)
  have hT : (C r * D^2 * (C a * P^2 + C b * D)).natDegree =
      2*D.natDegree+2*P.natDegree := by
    rw [natDegree_mul (mul_ne_zero (C_ne_zero.mpr hr) (pow_ne_zero 2 hD))
      (ne_zero_of_natDegree_gt (n := 0) (by omega)), hl, natDegree_C_mul hr,
      natDegree_pow]
  have hd := congrArg natDegree he
  rw [add_comm E, natDegree_add_eq_left_of_natDegree_lt (by omega)] at hd
  have hn : L*H ≠ 0 := ne_zero_of_natDegree_gt (n := 0) (by omega)
  rw [natDegree_mul (left_ne_zero_of_mul hn) (right_ne_zero_of_mul hn)] at hd
  omega

theorem precision (j z k i : ℤ) (ht : j ≤ 4*z)
    (hu : 2*i ≤ j)
    (hk : 1 ≤ k) (hl : 2*k ≤ j) :
    z+k ≤ 3*z ∧ z+k < j+z ∧
    4*(z+k)-20*z-5 < -4*i-1 ∧
    4*(z+k)-24*z-6 < -4*(i+z)-2 := by
  omega

theorem projection (z d m : ℤ) (ht : d ≤ z+m) (hu : 2*z < d) :
    -4*m-1 < 4*d-12*z-3 := by
  omega

theorem channels (j z i : ℤ) (hn : z+2 ≤ j) (hz : 1 ≤ z)
    (hu : 2*i ≤ j) :
    4*(j+z-(5*j-2)/2)-8*z-2 < -4*(i+z)-2 ∧
    4*(j-(5*j-2)/2)-1 < -4*i-1 := by
  omega

#print axioms difference
#print axioms longFactor
#print axioms obstruct
#print axioms precision
#print axioms projection
#print axioms channels

end EarlyTail
