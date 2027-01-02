import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProjectiveEnd

theorem pole_product (d i j p q B C D M tau : ℤ) (hi : d*i=C)
    (hj : d*j=B-D) (hM : B*q=M) (ht : C*p-D*q=tau) :
    d*(i*p+j*q)=M+tau := by
  have a := congrArg (fun z : ℤ => z*p) hi
  have b := congrArg (fun z : ℤ => z*q) hj
  change d*i*p=C*p at a
  change d*j*q=(B-D)*q at b
  nlinarith

theorem derivative_degree (d m M tau e H : ℤ) (prod : d*m=M+tau)
    (der : M+(d-2)*H+e=(d-1)*m) :
    d*e=(d-1)*tau-M-d*(d-2)*H := by
  have s := congrArg (fun z : ℤ => d*z) der
  have t := congrArg (fun z : ℤ => (d-1)*z) prod
  change d*(M+(d-2)*H+e)=d*((d-1)*m) at s
  change (d-1)*(d*m)=(d-1)*(M+tau) at t
  nlinarith

theorem wedge_lower (d H k tau M e : ℤ) (hd : 2≤d) (hk : k≤H)
    (ht : tau≤d*k) (he : d*e=(d-1)*tau-M-d*(d-2)*H) :
    2*M ≤ d*(tau-(d-2)*k-2*e) := by
  have nonneg : 0 ≤ 2*d*H-d*k-tau := by nlinarith
  have h := mul_nonneg (sub_nonneg.mpr hd) nonneg
  nlinarith

theorem both_axes (d i j A B C D p q M : ℤ) (hi : 1≤i) (hj : 1≤j)
    (h1 : d*i=C) (h2 : d*j=B-D) (hc : C≤A) (hd : 0≤D)
    (pos : 0<d) (hp : 0<p) (hq : 0<q) (ap : A*p=M) (bq : B*q=M) :
    d*(p+q)≤2*M := by
  have k : d≤A := by nlinarith
  have l : d≤B := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right k hp.le, mul_le_mul_of_nonneg_right l hq.le]

theorem area_impossible (d H k tau M e p q : ℤ) (hd : 2≤d) (hk : k≤H)
    (ht : tau≤d*k) (he : d*e=(d-1)*tau-M-d*(d-2)*H)
    (axes : d*(p+q)≤2*M) (area : tau-(d-2)*k-2*e ≤ p+q-2) :
    False := by
  have h := wedge_lower d H k tau M e hd hk ht he
  have r := mul_le_mul_of_nonneg_left area (show 0≤d by omega)
  nlinarith

#print axioms pole_product
#print axioms derivative_degree
#print axioms wedge_lower
#print axioms both_axes
#print axioms area_impossible

end ProjectiveEnd
