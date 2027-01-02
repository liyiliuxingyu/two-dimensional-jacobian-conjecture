import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace SameWeight

theorem lower_direction (b a d B D u v : ℤ)
    (ap : 0<a) (dp : 0<d) (bpos : 0 < a*d-b)
    (relation : a*v=b*u-D) (bound : d*D ≤ (a*d-b)*B)
    (below : d*u < -B) : d*u < v := by
  have h := mul_lt_mul_of_pos_left below bpos
  have k := congrArg (fun t : ℤ => d*t) relation
  change d*(a*v)=d*(b*u-D) at k
  apply lt_of_mul_lt_mul_left _ ap.le
  apply lt_of_mul_lt_mul_left _ dp.le
  nlinarith

theorem upper_direction (b a d B D u v : ℤ)
    (ap : 0<a) (dp : 0<d) (bpos : 0 < b-a*d)
    (relation : a*v=b*u+D) (bound : d*D ≤ (b-a*d)*B)
    (below : d*u < -B) : v < d*u := by
  have h := mul_lt_mul_of_pos_left below bpos
  have k := congrArg (fun t : ℤ => d*t) relation
  change d*(a*v)=d*(b*u+D) at k
  apply lt_of_mul_lt_mul_left _ ap.le
  apply lt_of_mul_lt_mul_left _ dp.le
  nlinarith

theorem middle_only (a b d B D u : ℤ)
    (bp : 0<b) (bound : d*D ≤ (a*d-b)*B) (balance : b*u-D= -a*B) :
    d*u ≤ -B := by
  apply le_of_mul_le_mul_left _ bp
  have k := congrArg (fun t : ℤ => d*t) balance
  change d*(b*u-D)=d*(-a*B) at k
  nlinarith

theorem integral_pole (d B u : ℤ) (du : -B≤d*u)
    (uh : u<0) (dp : 0<d) : d ≤ B := by
  have : u ≤ -1 := by omega
  nlinarith

theorem middle_bound (R T A W F : ℤ)
    (rr : 2≤R) (aa : R+1≤A) (tp : 0<T)
    (wloss : A*W ≤ T) (root : A*F ≤ (A-1)*T) :
    2*T*R ≤ (R+1)*((T-W)*R-(R-2)*F) := by
  have ha : 0<A := by omega
  have b1 := mul_le_mul_of_nonneg_left wloss (show 0≤R by omega)
  have b2 := mul_le_mul_of_nonneg_left root (show 0≤R-2 by omega)
  have b3 : (2*A-2)*T ≤ A*((T-W)*R-(R-2)*F) := by nlinarith
  have b4 := mul_le_mul_of_nonneg_left b3 (show 0≤R+1 by omega)
  apply le_of_mul_le_mul_left _ ha
  nlinarith [mul_nonneg (show 0≤A-R-1 by omega) tp.le]

theorem balanced_powers (p q R T : ℤ)
    (hp : (R+1)*p≤T) (hq : (R+1)*q≤T) :
    (R+1)*(p+q) ≤ 2*T := by nlinarith

theorem negative_bound (p q R T t : ℤ)
    (rr : 2≤R) (hp : R*p≤T) (hq : R*q≤T) (lt : t≤T) :
    R*(p+q) ≤ T*R - (R-2)*t := by
  nlinarith [mul_nonneg (show 0≤R-2 by omega) (show 0≤T-t by omega)]

#print axioms lower_direction
#print axioms upper_direction
#print axioms middle_only
#print axioms integral_pole
#print axioms middle_bound
#print axioms balanced_powers
#print axioms negative_bound

end SameWeight
