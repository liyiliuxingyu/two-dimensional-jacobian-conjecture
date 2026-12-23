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
namespace CriticalAxis

section Dyadic

theorem first_moment (c z : ℤ) :
    - (c-2)*(1-z)^2+6*z = -c*(1-z)^2+2*(1+z+z^2) := by ring

theorem low_bound (i e v : ℤ) (hi : 2 ≤ i) (he : 3 ≤ e) (hv : 1 ≤ v) :
    e-2 ≤ (i-1)*(e-2)-1+v := by
  nlinarith [mul_nonneg (show 0 ≤ i-2 by omega) (show 0 ≤ e-2 by omega)]

theorem high_bound (i e k u v : ℤ) (hi : u ≤ i) (he : 3 ≤ e)
    (hk : k ≤ (u-2)*(e-2)+1) (hv : 1 ≤ v) :
    e-2 ≤ (i-1)*(e-2)-k+v := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ e-2 by omega)]

theorem inverse_equation (t h f ed edd : ℚ) (hh : h*(1-ed)=1)
    (hs : f=h*(t*h+t*h^2*edd)) :
    f*(1-ed)^3=t*(1-ed+edd) := by
  rw [hs]
  have h2 := congrArg (fun a : ℚ => a^2) hh
  have h3 := congrArg (fun a : ℚ => a^3) hh
  linear_combination t*(1-ed)*h2+t*edd*h3

theorem nilpotent_inverse {T : Type*} [AddCommGroup T] (f : T →+ T)
    (h : ∀ x, f (f x) = 0) (y : T) :
    (y+f y)-f (y+f y) = y := by
  rw [map_add,h,add_zero,add_sub_cancel_right]

theorem radius_bound (j i l b : ℤ) (hj : 1 ≤ j) (hl : 0 ≤ l) (hb : 0 ≤ b)
    (hi : i+2*l ≤ j) (hz : b=0 → i=0) (hs : b=1 → i ≤ j-1) :
    15-14*b+l+28*i  ≤  28*j-12 := by omega

theorem index_range (d k h j : ℤ) (hd : 10*k ≤ d) (hk : 3 ≤ k)
    (hh : -28*k ≤ h ∧ h ≤ 28*k) (hj : 0 ≤ j ∧ j ≤ 4*d-4+h) :
    0<d-1+j ∧ d-1+j<8*d := by omega

theorem unique_carry (b d j : ℤ) (hb : 0<b ∧ b<8*d) (hd : 0<d)
    (hj : b=d-1+j) (hc : 4*d ∣ b) : j=3*d+1 := by
  obtain ⟨l,hl⟩ := hc
  have hp : 0<l := by
    by_contra! hn
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 4*d by omega) hn]
  have hq : l<2 := by
    by_contra! hn
    nlinarith [mul_nonneg (show 0 ≤ 4*d by omega) (sub_nonneg.mpr hn)]
  rw [show l=1 by omega] at hl
  omega

theorem moving_gap (e u j c l d : ℤ) (hu : j+4 ≤ u)
    (hl : d ≤ c-l) (hd : d ≥ 2) :
    e+1-u+j<e-2 ∧ c+l<2*c-d+1 ∧ 2*c-d+1 ≤ 2*c-1 := by omega

theorem moving_size (c l a : ℤ) (ha : a ≥ 0) (hc : c=l+a+1)
    (hl : l ≤ 2*a^2-1) : c<2*(c-l)^2 := by
  rw [show c-l=a+1 by omega]
  nlinarith

end Dyadic


section Cubic

theorem high_even (i e r k : ℚ) (he : 3 ≤ e) (hi : 2*r ≤ i)
    (hk : k ≤ (r-1)*(e-2)-1) : 2 ≤ (i/2-1)*(e-2)-k+1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ e-2 by linarith)]

theorem high_odd (i e r k : ℚ) (he : 3 ≤ e) (hi : 2*r+1 ≤ i)
    (hk : k ≤ (r-1)*(e-2)-1) : e/2+2 ≤ (i/2-1)*(e-2)-k+2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ e-2 by linarith)]

theorem low_odd (i e : ℚ) (he : 3 ≤ e) (hi : 7 ≤ i) :
    e/2+2 ≤ (i/2-1)*(e-2)+1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ e-2 by linarith)]

def fourTerms (n : ℤ) : ℤ := n*((n+2)^3+2*(n+2)^2+4*(n+2)+8)

theorem first_cancellation : (-3^5+fourTerms 1 : ℤ) = 2+4*(-45) := by
  norm_num [fourTerms]

theorem odd_step (x : ℤ) : ∃ q : ℤ, fourTerms (2*x+1)=1+2*q := by
  refine ⟨8*x^4+48*x^3+108*x^2+108*x+32,?_⟩
  unfold fourTerms
  ring

theorem odd_persistence (a : ℕ → ℤ) (hs : ∃ z : ℤ, a 0=2+4*z)
    (ht : ∀ j : ℕ, ∃ r : ℤ, a (j+1)= -fourTerms (2*j+3)*a j+4*r)
    (n : ℕ) : ∃ z : ℤ, a n=2+4*z := by
  induction n with
  | zero => exact hs
  | succ j ih =>
    obtain ⟨z,hz⟩ := ih
    obtain ⟨r,hr⟩ := ht j
    obtain ⟨q,hq⟩ := odd_step (j+1)
    rw [show 2*((j:ℤ)+1)+1=2*j+3 by ring] at hq
    refine ⟨r-1-z-q-2*q*z, ?_⟩
    rw [hr,hz,hq]
    ring

end Cubic


section Higher

theorem tri_radius (j i l d : ℤ) (hj : 1 ≤ j) (hl : 0 ≤ l) (hd : 0 ≤ d)
    (hi : i+l ≤ j) (hz : d=0 → i=0) (hs : d=1 → i ≤ j-1) :
    32-33*d+l+66*i ≤ 66*j-32 := by omega

theorem five_radius (j i l d : ℤ) (hj : 1 ≤ j) (hl : 0 ≤ l) (hd : 0 ≤ d)
    (hi : i+l ≤ j) (hz : d=0 → i=0) (hs : d=1 → i ≤ j-1) :
    69-74*d+l+150*i ≤ 150*j-72 := by omega

theorem tri_gap (e u j c l d r : ℤ) (hu : j+2*r-1 ≤ u)
    (hl : r*d ≤ c-l) (hd : d ≥ 2) (hr : 1 ≤ r) :
    e-u+j < e-2*r+2 ∧ c+l < 2*c-r*(d-1) ∧ 2*c-r*(d-1) ≤ 2*c-1 := by
  have : 0 ≤ r*(d-2) := mul_nonneg (by omega) (by omega)
  constructor
  · omega
  constructor <;> nlinarith

theorem five_gap (e u j r : ℤ) (hu : j+3-r ≤ u) :
    e-u+j < e+r-2 := by omega

theorem tri_high (e i k t : ℚ) (he : 4 ≤ e) (hi : t ≤ i)
    (hk : k ≤ (t/2-2)*e-t+2) : e-2 ≤ (i/2-1)*e-i-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ e-2 by linarith)]

theorem five_high (e i k t : ℚ) (he : 2 ≤ e) (hi : t ≤ i)
    (hk : k ≤ (t/2-2)*e) : e ≤ (i/2-1)*e-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ e by linarith)]

theorem low_five (e i : ℚ) (he : 2 ≤ e) (hi : 2 ≤ i) :
    e-1 ≤ (i-1)*e-i/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ e-1/2 by linarith)]

theorem five_substitution (x : ℤ) :
    (1+3*x)*(1+2*x)-(1+x^2)=5*(x+x^2) := by ring

theorem five_column (i x : ℤ) :
    (1+2*x)^2-3*(x+3*x^2)*i-x*(1+2*x)*(i^2-i) =
    1+(4-2*i-i^2)*x+(4-7*i-2*i^2)*x^2 := by ring

theorem tri_pair (x y : ℤ) (h : x % 3 = y % 3) (hu : x % 3 ≠ 0) :
    (x+y)%3 ≠ 0 := by omega

end Higher


section Variation

theorem inverse_left {K : Type*} [CommRing K] (p q a b c d r s : K) :
   a*(p*d*r-q*b*s)+q*b*(a*s-c*r)=(p*a*d-q*b*c)*r := by ring

theorem inverse_right {K : Type*} [CommRing K] (p q a b c d r s : K) :
   c*(p*d*r-q*b*s)+p*d*(a*s-c*r)=(p*a*d-q*b*c)*s := by ring

theorem linearized {K : Type*} [CommRing K] (p q a b c d u v f g x y : K) :
    p*(u*f+a*x+q*a*g+q*b*y)*d+(p-1)*a*(c*f+p*d*g)
    -(q-1)*(a*f+q*b*g)*c-q*b*(v*f+c*x+p*c*g+p*d*y) =
    (p*u*d+(p-q)*a*c-q*b*v)*f+(p*a*d-q*b*c)*(x+(p+q-1)*g) := by ring

theorem end_incompatibility (k s i a : ℚ) (hi : 1 ≤ i) (hs : 1 < s)
    (ha : i*(k+1) ≤ a) (he : a*(s-1)=i*(k*(s-1)-2)) : False := by
  have hp := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hs.le)
  nlinarith [mul_pos (show 0 < i by linarith) (sub_pos.mpr hs)]

theorem odd_degree_rule (c : ℤ) : (2*c-9)%5=0 ↔ c%5=2 := by omega

theorem derivative_limit (q s a b : ℚ) (hq : 1 ≤ q) (hs : 1 < s) (hb : 0 < b)
    (h : (2*s-1)*(a+2) ≤ b*((q+1)*s-2*q)) : 2*a < b*(q+1) := by
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ 2*s-1 by linarith)
  nlinarith [mul_pos hb (show 0 < 3*q-1 by linarith)]

end Variation


section Strict

theorem variation_any {K : Type*} [CommRing K] (p q a b c d u v f g x y h : K) :
    p*(u*f+a*x+q*a*g+q*b*y)*d+(p-h)*a*(c*f+p*d*g)
    -(q-h)*(a*f+q*b*g)*c-q*b*(v*f+c*x+p*c*g+p*d*y) =
    (p*u*d+(p-q)*a*c-q*b*v)*f+(p*a*d-q*b*c)*(x+(p+q-h)*g) := by ring

theorem scaled_parameters (c r : ℤ) :
    let k := 2*c-1
    let t := 1+c*r
    let d := 2*t-r
    let p := (c-3)*d-t
    k*t = c*d-1 ∧ k*p-1=(k*(c-3)-c)*d ∧
      d*(2*c-3)-r=2*(p+2*d) ∧ (2*k+(k*(c-3)-c))=2*(c-1)^2-1 := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem strict_parity (c r : ℤ) (hp : ((c-3)*(2*(1+c*r)-r)-(1+c*r))%2=1) :
    r%2=0 := by
  have hh : (c-3)*(2*(1+c*r)-r)-(1+c*r) =
      2*(c-3)*(1+c*r)-2*(c*r)+3*r-1 := by ring
  rw [hh, mul_assoc] at hp
  omega

theorem remainder (c r v j : ℤ) :
    let t := 1+c*r
    let i := 2*t+v
    let n := c*i+j
    let b := 2*n+2-i
    n*(2*t-r)-t*b=v-j*r ∧ b=(2*c-1)*i+2*j+2 := by
  dsimp
  constructor <;> ring

theorem residue_split (c r : ℤ) (hc : 6 ≤ c) (hr : 1 ≤ r) :
    2*(1+c*r-r)>1+c*r ∧ 2*(1+c*r-r)>0 ∧ 1+c*r-r<1+c*r := by
  have : 0 ≤ (c-6)*r := mul_nonneg (by omega) (by omega)
  constructor
  · nlinarith
  constructor <;> nlinarith

theorem final_incompatibility (k t i b : ℚ) (hi : 0 < i) (ht : 0 < t)
    (hb : k*i < b) (he : b*t=i*(k*t-2)) : False := by
  nlinarith [mul_pos (sub_pos.mpr hb) ht]

end Strict


section Specialization

theorem frequency_size (k d p h : ℤ) (hk : 1 ≤ k) (hh : 0 < h)
    (hp : k < p) (hd : 2*d=k^2-2*k-1) (hpq : p*h=d) : 2*h<k := by
  by_contra! he
  nlinarith [mul_pos (sub_pos.mpr hp) hh, mul_le_mul_of_nonneg_left he (show 0 ≤ k by omega)]

theorem difference_quotient {K : Type*} [CommRing K] (n h w p : K) :
    n*(n+h)-(n+w*p)*(n+h+w*p)= -p*w*(2*n+h+w*p) := by ring

theorem geometric_separation {K : Type*} [Field K] (x y h : K)
    (he : x ≠ y) (hh : h ≠ 0) :
    h*((1-x)⁻¹-(1-y)⁻¹) ≠ 0 := by
  apply mul_ne_zero hh
  apply sub_ne_zero.mpr
  intro hc
  have hi : 1-x=1-y := inv_injective hc
  apply he
  linear_combination -hi

end Specialization


section Polygon

theorem common_split {K : Type*} [CommRing K] (l r a b u v : K) :
    (l+a*u)*(r+a*v)-(l+b*u)*(r+b*v) =
      (a-b)*(l*v+r*u)+(a^2-b^2)*u*v := by ring

theorem norm_size (k g h : ℤ) (hk : 19 ≤ k) (hg : g < 2*k) (hh : 1 ≤ h)
    (hd : 2*(g*h) = k^2-2*k-1) :
    2*k-g < (h+1)^2 ∨ g ≤ k := by
  by_cases small : g ≤ k
  · exact Or.inr small
  have h1 : k < 4*h+3 := by
    by_contra! he
    nlinarith [mul_pos (sub_pos.mpr hg) hh, mul_le_mul_of_nonneg_left he (show 0 ≤ k by omega)]
  have h2 : k+1 < 4*(h+1) := by omega
  left
  nlinarith [mul_pos (sub_pos.mpr h2) (show 0 < k+1+4*(h+1) by omega),
    mul_nonneg (show 0 ≤ k-19 by omega) (show 0 ≤ k+5 by omega)]

theorem reverse_range (c g h : ℤ) (hc : 6 ≤ c) (hh : 1 ≤ h)
    (hg : 2*c-1 < g) (hb : g < 2*(2*c-1)) (hd : g*h=2*(c-1)^2-1) :
    h+2 ≤ c ∧ c ≤ 2*h+1 := by
  constructor
  · by_contra! he
    nlinarith [mul_pos (sub_pos.mpr hg) hh,
      mul_nonneg (show 0 ≤ h-c+1 by omega) (show 0 ≤ 2*c-1 by omega)]
  · by_contra! he
    nlinarith [mul_pos (sub_pos.mpr hb) hh,
      mul_nonneg (show 0 ≤ c-2*h-2 by omega) (show 0 ≤ c by omega)]

theorem scaled_ratio (g k h : ℚ) (hg : g ≠ 0)
    (hd : 2*(g*h)=k^2-2*k-1) : h/g=(k/g)^2/2-(2*k+1)/(2*g^2) := by
  field_simp
  nlinarith

theorem sixth_endpoint : (7/12 : ℚ)^2/(2*(1/6))=49/48 := by norm_num

theorem half_pair (b a t : ℚ) (ha : 7 ≤ a) (ht : b/2+a/2 ≤ b*t) :
    b/2+3 < b*t := by linarith

end Polygon

#print axioms first_moment
#print axioms low_bound
#print axioms high_bound
#print axioms inverse_equation
#print axioms nilpotent_inverse
#print axioms radius_bound
#print axioms index_range
#print axioms unique_carry
#print axioms moving_gap
#print axioms moving_size
#print axioms high_even
#print axioms high_odd
#print axioms low_odd
#print axioms first_cancellation
#print axioms odd_step
#print axioms odd_persistence
#print axioms tri_radius
#print axioms five_radius
#print axioms tri_gap
#print axioms five_gap
#print axioms tri_high
#print axioms five_high
#print axioms low_five
#print axioms five_substitution
#print axioms five_column
#print axioms tri_pair
#print axioms inverse_left
#print axioms inverse_right
#print axioms linearized
#print axioms end_incompatibility
#print axioms odd_degree_rule
#print axioms derivative_limit
#print axioms variation_any
#print axioms scaled_parameters
#print axioms strict_parity
#print axioms remainder
#print axioms residue_split
#print axioms final_incompatibility
#print axioms frequency_size
#print axioms difference_quotient
#print axioms geometric_separation
#print axioms common_split
#print axioms norm_size
#print axioms reverse_range
#print axioms scaled_ratio
#print axioms sixth_endpoint
#print axioms half_pair

end CriticalAxis
