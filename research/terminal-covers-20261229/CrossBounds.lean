import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace CrossBounds

theorem basic_bounds (a R d H : ℤ)
    (aa : 2 ≤ a) (rr : 2 ≤ R) (dd : R+1 ≤ d) (eq : H=a*d-1) :
    a+1 < H ∧ 2*(a+1)*R ≤ 3*H ∧ (a+1)*(R+1) ≤ 2*H := by
  have ge : a*(R+1)-1 ≤ H := by nlinarith
  have extra : 0 ≤ (a-2)*R :=
    mul_nonneg (by omega) (by omega)
  constructor
  · nlinarith
  constructor <;> nlinarith

theorem upper_weight (a d H D B c : ℤ)
    (aa : 0 < a) (cc : 0 < c) (eq : H=a*d-1)
    (rangeD : H ≤ D) (rangeB : B*H ≤ d*D) :
    (B+1)*(a*c)*H ≤ (H+a+1)*c*D := by
  have h : (B+1)*H ≤ (d+1)*D := by nlinarith
  rw [show H+a+1=(d+1)*a by rw [eq]; ring]
  nlinarith [mul_le_mul_of_nonneg_left h (show 0 ≤ a*c by nlinarith)]

theorem monotone (a R H l c : ℤ)
    (r : 0<R) (hc : l ≤ c) (ha : a+1 ≤ H) :
    0 ≤ (c-l)*R*H - (c-l)*R*(a+1) := by
  rw [← mul_sub]
  exact mul_nonneg (mul_nonneg (by omega) r.le) (by omega)

theorem large_multiple (a R H l : ℤ)
    (r : 2≤R) (h : 0 < H)
    (bound : 2*(a+1)*R ≤ 3*H) (large : 2*R≤l) :
    R*H+(a+1)*l*R ≤ 2*l*H := by
  nlinarith [mul_le_mul_of_nonneg_left bound (show 0 ≤ l by omega)]

theorem larger_gamma (a R H c : ℤ)
    (ha : a+1 ≤ H) (hc : R+1 ≤ c)
    (bound : (a+1)*(R+1) ≤ 2*H) :
    H + (a+1)*c ≤ (c-R+2)*H := by
  nlinarith [mul_nonneg (show 0 ≤ H-(a+1) by omega) (show 0 ≤ c-(R+1) by omega)]

theorem remaining (a R H k : ℤ)
    (aa : 2 ≤ a) (hk : 1 ≤ k) (eq : H=a*(R+k)-1)
    (gap : H < (a+1)*R) :
    k ≤ a*k-1 ∧ a*k-1 < R ∧ R+k<2*R := by
  have h : k ≤ a*k-1 := by nlinarith
  have u : a*k-1 < R := by nlinarith
  omega

theorem root_count (k R H a p i : ℤ)
    (hn : H=a*(R+k)-1)
    (hi : i*H ≤ a*R*p) :
    (a*k-1)*p ≤ (p-i)*H := by
  have eq : a*k-1=H-a*R := by rw [hn]; ring
  rw [eq]
  nlinarith

theorem gap_closed (R H a k : ℤ)
    (kp : 1≤k) (low : k≤a*k-1) (up : a*k-1<R)
    (hn : H=a*(R+k)-1) :
    k*((a+1)*R-H) ≤ 2*(R-k)*(a*k-1) := by
  have eq : (a+1)*R-H=R-(a*k-1) := by rw [hn]; ring
  rw [eq]
  nlinarith [mul_nonneg (show 0 ≤ R-k by omega) (show 0 ≤ a*k-1-k by omega)]

theorem aggregate (R H a k p z : ℤ)
    (pr : 0<p) (kp : 0<k)
    (gap : k*((a+1)*R-H) ≤ 2*(R-k)*(a*k-1))
    (degree : (R-k)*(a*k-1)*p ≤ (z-p)*k*H) :
    p*(H+(a+1)*R) ≤ 2*z*H := by
  apply le_of_mul_le_mul_left _ kp
  nlinarith [mul_le_mul_of_nonneg_right gap pr.le]

#print axioms basic_bounds
#print axioms upper_weight
#print axioms monotone
#print axioms large_multiple
#print axioms larger_gamma
#print axioms remaining
#print axioms root_count
#print axioms gap_closed
#print axioms aggregate

end CrossBounds
