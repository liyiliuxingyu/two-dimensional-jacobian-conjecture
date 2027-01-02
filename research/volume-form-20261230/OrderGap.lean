import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace OrderGap

theorem lowerIndex (m i q : ℤ) (h : 1<m) :
    m*i-q < m*(i+1)-q-1 := by nlinarith

theorem vertical (k c nu s : ℤ) (ord : 2*nu=k-c) (ordz : 2*s=k+c) :
    nu+s-k=0 := by omega

theorem genusLower (k c r g : ℤ) (hk : 0<k) (bound : r*k≤c)
    (gp : 2*g≤r) : 2*g*k≤c := by
  have h := mul_le_mul_of_nonneg_right gp hk.le
  omega

theorem loss (actual initial wp v I r last : ℤ)
    (h : last=initial+r*(wp-v)) (bound : last≤actual+r*(wp-I)) :
    initial-r*(v-I)≤actual := by nlinarith

theorem spacing (m da db k l j z : ℤ)
    (hm : 0<m) (total : k+l=m*j) (h : da-db=m*z)
    (weight : k*da+l*db=0) : k*z = -j*db := by
  have aux : m*(k*z+j*db)=0 := by
    linear_combination weight - k*h - db*total
  have eq := (mul_eq_zero.mp aux).resolve_left (ne_of_gt hm)
  nlinarith

theorem gap (k l : ℤ) (hk : 2≤k) (hl : 2≤l) : k+l≤k*l := by
  nlinarith

theorem tight (k l : ℤ) (hk : 2≤k) (hl : 2≤l) (eq : k+l=k*l) :
    k=2 ∧ l=2 := by
  have h : 0 ≤ (k-2)*(l-2) :=
    mul_nonneg (by omega) (by omega)
  have z : k+l≤4 := by nlinarith
  omega

theorem uniform (D v I r u : ℤ) (hv : 0<v) (hi : I≤v) (size : r*v≤D)
    (bound : D-r*(v-I)≤u) : I*D≤v*u := by
  have h := mul_le_mul_of_nonneg_left bound hv.le
  have w := mul_le_mul_of_nonneg_right size (show 0≤v-I by omega)
  nlinarith

theorem noCancellation (D v I r u : ℤ) (hi : 0<I) (hr : 1≤r)
    (size : r*v≤D) (bound : D-r*(v-I)≤u) : I≤u := by
  have h := mul_le_mul_of_nonneg_right hr hi.le
  nlinarith

#print axioms lowerIndex
#print axioms vertical
#print axioms genusLower
#print axioms loss
#print axioms spacing
#print axioms gap
#print axioms tight
#print axioms uniform
#print axioms noCancellation

end OrderGap
