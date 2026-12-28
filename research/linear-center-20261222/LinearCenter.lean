import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Finset
namespace LinearCenter


section Formal
variable {K : Type*} [Field K]

theorem leading_determinant (A B dA dB z : K) :
    (A-z*dA)*(B+z*dB)+z^2*dA*dB = A*B+z*(A*dB-dA*B) := by ring

theorem layers (n p r a v U j : K)
    (first : a+n*v=U) (second : (p+2-r)*a+(r+1)*v=j) :
    ((r+1)-n*(p+2-r))*v=j-(p+2-r)*U := by
  linear_combination second - (p+2-r)*first

theorem wronskian (D H dD dH p a v V U : K)
    (h : p*D*a+dD*v=V) (k : 2*H*a+dH*v=U) :
    (p*D*dH-2*dD*H)*v=p*D*U-2*H*V := by
  linear_combination p*D*k-2*H*h

variable [CharZero K]

theorem raw_symbol (d e g n c delta x : K)
    (he : 2*e=(n+1-c)*d^2)
    (hg : 6*g=d^3*((n-c)*(2*n-2*c)+delta)+6*d*e-2*d^3) :
    ((x-n)*e+(x-n)*(x-n-1)*d^2/2=d^2/2*(x-n)*(x-c)) ∧
    ((x-n)*g+(x-n)*(x-n-1)*d*e+(x-n)*(x-n-1)*(x-n-2)*d^3/6 =
      d^3/6*(x-n)*((x-c)*(x+n-2*c)+delta)) := by
  constructor
  · linear_combination (x-n)/2*he
  · linear_combination (x-n)/6*hg + (x-n)^2*d/2*he

theorem principal_elimination (d n c delta x : K) :
    3*d*(d^3/6*(x-n)*((x-c)*(x+n-2*c)+delta)) -
      d^2*(x+n-2*c)*(d^2/2*(x-n)*(x-c))=d^4*delta/2*(x-n) := by ring

theorem exact_order (r t d n delta : K) (h : d ≠ 0) (z : delta ≠ 0)
    (hs : ∀ x : K, x*r+t=d^4*delta/2*(x-n)) :
    r=d^4*delta/2 ∧ r ≠ 0 := by
  have hr : r=d^4*delta/2 := by linear_combination hs 1 - hs 0
  exact ⟨hr, hr.symm ▸ div_ne_zero (mul_ne_zero (pow_ne_zero 4 h) z) (by norm_num)⟩

theorem kill_second (v r a dv : K) :
    3*v*(v*r+a*v^2/2)-v^2*(v*dv+r+a*v)-(4*r+a*v-2*v*dv)*v^2/2=0 := by ring

theorem square_third (y z u t : K) (hy : y ≠ 0) (h : 2*y*t+2*z*u=0) :
    t=-(z/y)*u := by
  field_simp
  linear_combination h/2

theorem exact_third (v t l m n w : K)
    (hv : v ≠ 0) (h : 3*v*t-v^2*m-w*l=n)
    (hl : l=0) (hm : m=0) (hn : n=0) : t=0 := by
  rw [hl, hm, hn, mul_zero, mul_zero, sub_zero, sub_zero] at h
  exact (mul_eq_zero.mp h).resolve_left (mul_ne_zero (by norm_num) hv)

theorem clear_riccati (R S dR dS v w b : K) (hr : R ≠ 0) :
    R^2*(v^2/2*((S*dR-R*dS)/R^2+(-S/R)^2)+w*(-S/R)+b) =
    v^2/2*(S*dR-R*dS+S^2)-w*S*R+b*R^2 := by field_simp; ring

theorem riccati_difference (e u du de v w b : K) :
    (v^2/2*((du+de)+(u+e)^2)+w*(u+e)+b) -
    (v^2/2*(du+u^2)+w*u+b) = v^2/2*(de+2*u*e+e^2)+w*e := by ring
end Formal

section Divisibility
variable {A : Type*} [CommRing A]

theorem second_factor (v r a b R S X Y Z : A)
    (hr : R= -4*r^2+v*X) (hs : S= -4*r*b+v*Y) :
    v ∣ v^2*Z-(r+a*v)*S*R+b*R^2 := by
  use v*Z+(b*X-r*Y-a*S)*R
  linear_combination b*R*hr-r*R*hs

end Divisibility

section Polynomials
open Polynomial
variable {K : Type*} [Field K]

theorem forced_zero (v q : Polynomial K)
    (hv : v.natDegree=2) (hq : q.natDegree < 2) (h : v ∣ q) :
    q=0 := by
  by_contra hn
  have he := natDegree_le_of_dvd h hn
  omega

theorem degree_contradiction (v H : Polynomial K) (n : ℕ)
    (hn : n≥6) (hv : v.natDegree=2) (hh : H.natDegree=2*n)
    (h : H ∣ v) : False := by
  have nz : v ≠ 0 := by
    intro he
    simp [he] at hv
  have he := natDegree_le_of_dvd h nz
  omega

theorem degree_bounds (h n x : ℤ) (hm : h ≤ 2) (hs : 2*n-h>10)
    (hx : x≤h-n-2) :
    12+h-2*n < 2 ∧ x≤ -n ∧ x+1 < x+3 := by omega

end Polynomials


section Rational

theorem positive_coefficients (n p : ℚ) (hn : 6 ≤ n) (hp : 3 ≤ p) :
    0 < (3*n*(p+1)+p-3)/((p+1)*(n*p-3)) ∧
    0 < 2*p*(n+1)^2*(p+3)*(n*p+n-2)^2/
             ((p+1)^2*(n*p-3)^2*(n*p-n-4)) := by
  have hm : 18 ≤ n*p := by nlinarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hp)]
  have ha : 0<n*p-3 := by linarith
  have hb : 0<n*p-n-4 := by nlinarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hp)]
  have hc : 0<n*p+n-2 := by linarith
  have hd : 0<3*n*(p+1)+p-3 := by linarith
  constructor <;> positivity

theorem cubic_nonzero (x n c delta d : ℚ)
    (hn : 0<n) (hc : 0<c) (hd : 0<delta)
    (hx : x≤ -n) (hz : d≠0) :
    d^3/6*(x-n)*((x-c)*(x+n-2*c)+delta) ≠ 0 := by
  have hu : 0 < (x-c)*(x+n-2*c) := mul_pos_of_neg_of_neg (by linarith) (by linarith)
  exact mul_ne_zero (mul_ne_zero (div_ne_zero (pow_ne_zero 3 hz) (by norm_num))
    (by linarith)) (ne_of_gt (add_pos hu hd))

end Rational


section Roots
variable {K : Type*} [Field K] [CharZero K]

theorem three_rotations (x : K) (hx : x ≠ 0) : x+x+x ≠ 0 := by
  rw [show x+x+x=3*x by ring]
  exact mul_ne_zero (by norm_num) hx

omit [CharZero K] in
theorem inverse_series (h d u k T hp kp up : K)
    (hd : 22*d=22*k*h+T*(kp*h-3*k*hp))
    (h1 : u*hp+2*up*h=0) :
    22*u*d=h*((22*k+T*kp)*u+6*T*k*up) := by
  linear_combination u*hd-3*T*k*h1

omit [CharZero K] in
theorem independent_series (h y i U V L : K)
    (h1 : 2*y=h-U)
    (h2 : (22-3*i)*h+L=22*(h+y+V)) :
    (11+3*i)*h=L+11*U-22*V := by
  linear_combination -h2-11*h1

omit [CharZero K] in
theorem coefficient_vanish (x : K) (z : x^22=0 ∨ x^11=0 ∨ x^8=0 ∨
    x^6=0 ∨ x^5=0) : x=0 := by
  by_contra h
  rcases z with e | e | e | e | e <;> exact (pow_ne_zero _ h) e

theorem terminal_weight (t s v J : ℤ) (he : (5*t-1)*v=s*J)
    (h1 : s=3) (h2 : v=1) : t%3=2 := by
  rw [h1,h2] at he
  omega

theorem one_group (b d j t : ℤ) (hb : b≥6) (ht : 4*t≤b)
    (lower : 5*d≥2*b) (hj : j≥4) (upper : j*b+3*d≤6*b)
    (zeros : j=4 → d≥b-t) : False := by
  by_cases h : j=4
  · rw [h] at upper
    have := zeros h
    omega
  · have : j≥5 := by omega
    have : 5*b≤j*b := mul_le_mul_of_nonneg_right this (by omega)
    omega

theorem two_groups (d j a : ℤ) (hd : d≥5) (hl : j≥12)
    (hj : j≤18-d) (hr : 5*j+14*a≥84) (hn : d≥3+2*a) :
    False := by omega

theorem small_root (t d : ℤ) (ht : t=8 ∨ t=11)
    (hu : d≤t-4) (hl : 3*d≥2*t) : False := by omega

theorem first_split (u b m : ℚ)
    (h : 1≤b-m) (hu : u<3) (ha : (b-m)*(3-u)≤1) : 2≤u := by
  nlinarith [mul_le_mul_of_nonneg_right h (show 0≤3-u by linarith)]

theorem second_split (b m t : ℚ) (hb : 5≤b) (ht : 0<t)
    (ht' : t<1) (hm : m=1 ∨ m=2 ∨ (3≤m ∧ (3*m≤b ∨ (2*m≤b ∧ t=1/2)))) :
    1+(3*m-b)*t<m := by
  rcases hm with h|h|⟨h,v|⟨v,u⟩⟩
  · rw [h]
    nlinarith [mul_nonneg (sub_nonneg.mpr hb) ht.le]
  · rw [h]
    nlinarith [mul_nonneg (sub_nonneg.mpr hb) ht.le]
  · nlinarith [mul_nonneg (sub_nonneg.mpr v) ht.le]
  · rw [u]
    linarith

end Roots


section Common
variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem simple_root_pole (p a e v : K) (hp : p ≠ 1)
    (h : (p+1)*a+v=e) (k : 2*a+v=e) : a=0 := by
  have he : (p-1)*a=0 := by linear_combination h-k
  exact (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr hp)

omit [CharZero K] in
theorem affine_layer (n p r a b u j : K)
    (h : a+n*b=u) (k : (p+2-r)*a+2*b=j) :
    (2-n*(p+2-r))*b=j-(p+2-r)*u := by
  linear_combination k - (p+2-r)*h

omit [CharZero K] in
theorem coefficient_adjust (n d e c : K) (h : 2*e=(n+1-c)*d^2) :
    4*e-(n+2)*d^2=d^2*(n-2*c) := by linear_combination 2*h

theorem constant_residual (p n h l : ℚ) (hp : p ≥ 3) (hn : n ≥ 4)
    (hh : h>0) (hl : 2*l≥p*h) : 1+(h/2-n)<l+h-1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) hh.le]

theorem linear_residual (h l : ℚ) (hh : h>2) (hl : 2*l≥3*h) :
    5+(h/2-2)<l+h-1 := by linarith

theorem affine_positive (n p : ℚ) (hn : 4≤n) (hp : 3≤p) :
    0 < 2*(n*p+n-2)/((p+1)*(n*p-2)) ∧
    0 < 4*n^2*p*(n*p+n-2)^2/((p+1)^2*(n*p-2)^2*(n*p-n-2)) := by
  have hm : 12≤n*p := by nlinarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hp)]
  have : 0<n*p-2 := by linarith
  have : 0<n*p+n-2 := by linarith
  have : 0<n*p-n-2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hp)]
  constructor <;> positivity

theorem quartic_eliminate (e m : K)
    (h : 6*e^3+109*e^2-e*m-165*e+12*m-47028=0)
    (k : 24*e^3+252*e^2-3*e*m+5580*e+22*m-144296=0)
    (l : 16*e^4+1616*e^3-8*e^2*m+43076*e^2-404*e*m+114736*e+m^2-568*m+46906=0) :
    (6*e^4-231*e^3+5449*e^2-73802*e+696936=0) ∧
    (36*e^6-1572*e^5+56125*e^4-936970*e^3+12426265*e^2-46678872*e+45052344=0) := by
  have hm : m=(6*e^3-75*e^2+6075*e-3212)/14 := by linear_combination (3*h-k)/14
  rw [hm] at h l
  constructor
  · linear_combination -14*h
  · linear_combination 196*l

theorem quartic_bezout (e : K)
    (h : 6*e^4-231*e^3+5449*e^2-73802*e+696936=0)
    (g : 36*e^6-1572*e^5+56125*e^4-936970*e^3+12426265*e^2-46678872*e+45052344=0) :
    False := by
  have h0 : (7175491614410933541501840504816 : K) = 0 := by
    linear_combination (-3537068653748482020*e^5 + 104933657056948078284*e^4 - 358697603932690761717*e^3
      - 21077713484729276680040*e^2 + 1328276590026411765241477*e + 10059450561691044642701904)*h +
      (589511442291413670*e^3 - 14443133724319042419*e^2 - 281266344866902714737*e + 3655711626196933335938)*g
  norm_num at h0

end Common


section Interpolation

theorem outer_budget (d k l m : ℚ) (hl : 0<l) (hm : 0<m)
    (hd : 0≤d) (h : k < 1 + d*l/(l+m)) :
    0<d+1-k ∧ (k-1)*m/l < d+1-k := by
  have h0 := (lt_div_iff₀ (by linarith : 0<l+m)).mp (show k-1<d*l/(l+m) by linarith)
  have h1 : (k-1)*m < (d+1-k)*l := by linarith
  have h2 : (k-1)*m/l < d+1-k := (div_lt_iff₀ hl).mpr h1
  by_cases hk : 1≤k
  · exact ⟨lt_of_le_of_lt (div_nonneg (mul_nonneg (sub_nonneg.mpr hk) hm.le) hl.le) h2, h2⟩
  · exact ⟨by linarith,h2⟩

theorem inner_budget (r k e x : ℚ) (hx : 0<x) :
    r-1 < (k-e)/x ↔ e<k-(r-1)*x := by
  rw [lt_div_iff₀ hx]
  constructor <;> intro h <;> linarith

theorem seven_obstruction {K : Type*} [Field K] (m h V G : K)
    (hg : G≠0) (hh : h*V≠0) (hn : m=0 → h*V=0) (he : m^2*G=0) : False :=
  hh (hn (sq_eq_zero_iff.mp ((mul_eq_zero.mp he).resolve_right hg)))

end Interpolation


section RootRelations

variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem two_triples (u v z t : K) (hz : z≠0)
    (hs : z+t=0) (hc : u^3*z^7=(-v)^3*t^7) :
    u-v=0 ∨ u^2+u*v+v^2=0 := by
  have h : t = -z := by linear_combination hs
  rw [h] at hc
  have he : ((u-v)*(u^2+u*v+v^2))*z^7=0 := by linear_combination hc
  exact mul_eq_zero.mp ((mul_eq_zero.mp he).resolve_right (pow_ne_zero _ hz))

omit [CharZero K] in
theorem two_residues (a b x y : K) (h : a≠b)
    (hs : x+y=0) (ht : a*x+b*y=0) : x=0 ∧ y=0 := by
  have k : (a-b)*x=0 := by linear_combination ht - b*hs
  have hx := (mul_eq_zero.mp k).resolve_left (sub_ne_zero.mpr h)
  exact ⟨hx,by linear_combination hs - hx⟩

theorem four_centers (a x y : K) (hx : x≠0)
    (hp : 7*a^4-18*a^2+27=0)
    (h : -(3-2*a)*x+(3+2*a)*y=0)
    (k : (-5+3*a)*x+(-5-3*a)*y=0) : False := by
  have hd : (30-12*a^2)*x = 0 := by
    linear_combination (-5-3*a)*h - (3+2*a)*k
  have h0 := (mul_eq_zero.mp hd).resolve_right hx
  have hc : (618 : K)=0 := by
    linear_combination 24*hp + (14*a^2-1)*h0
  norm_num at hc

omit [CharZero K] in
theorem fractional_relation (a b c d r : K)
    (h : c=r^2*a) (k : d=r^2*b) : a*d-b*c=0 := by
  linear_combination a*k - b*h

omit [CharZero K] in
theorem two_coefficients (a b c d r : K)
    (h : c=r*a) (k : d=r*b) : a*d-b*c=0 := by
  linear_combination a*k - b*h

theorem edge_nonzero (l m : K) (hm : m≠0)
    (h : 35*l^4-126*l^2*m+54*m^2=0) : l≠0 := by
  intro hz
  rw [hz] at h
  have k : (54:K)*m^2=0 := by linear_combination h
  exact (pow_ne_zero 2 hm) ((mul_eq_zero.mp k).resolve_left (by norm_num))

theorem seven_child (s : ℕ) (hs : s=34) (h : s ∣ 2 ∨ s ∣ 3) : False := by
  rw [hs] at h
  norm_num at h

end RootRelations

#print axioms leading_determinant
#print axioms layers
#print axioms wronskian
#print axioms raw_symbol
#print axioms principal_elimination
#print axioms exact_order
#print axioms kill_second
#print axioms square_third
#print axioms exact_third
#print axioms clear_riccati
#print axioms riccati_difference
#print axioms second_factor
#print axioms forced_zero
#print axioms degree_contradiction
#print axioms degree_bounds
#print axioms positive_coefficients
#print axioms cubic_nonzero
#print axioms three_rotations
#print axioms inverse_series
#print axioms independent_series
#print axioms coefficient_vanish
#print axioms terminal_weight
#print axioms one_group
#print axioms two_groups
#print axioms small_root
#print axioms first_split
#print axioms second_split
#print axioms simple_root_pole
#print axioms affine_layer
#print axioms coefficient_adjust
#print axioms constant_residual
#print axioms linear_residual
#print axioms affine_positive
#print axioms quartic_eliminate
#print axioms quartic_bezout
#print axioms outer_budget
#print axioms inner_budget
#print axioms seven_obstruction
#print axioms two_triples
#print axioms two_residues
#print axioms four_centers
#print axioms fractional_relation
#print axioms two_coefficients
#print axioms edge_nonzero
#print axioms seven_child

end LinearCenter
