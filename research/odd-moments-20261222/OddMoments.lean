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
namespace OddMoments

section Cancel
variable {K : Type*} [Field K]

theorem cancel_last (i c d : K) :
    (2*i+1)*(c-d)-(i-(2*i+1)*d)=(2*i+1)*c-i := by ring

theorem combine_moment (c z : K) :
    -(2*c-1)*(1-z)^2+3*(1+z)^2=2*(-(c-2)*(1-z)^2+6*z) := by ring

theorem third_root (c z : K) (h : z^2+z+1=0) :
    -(c-2)*(1-z)^2+6*z=3*z*c := by
  linear_combination -(c-2)*h

theorem cube_gain (x y d : ℤ) (b : ℕ) (h : x-y=3^(b+1)*d) :
    (3:ℤ)^(b+2) ∣ x^3-y^3 := by
  have he : x = y+3^(b+1)*d := by rw [←h]; ring
  rw [he]
  refine ⟨y^2*d+3^(b+1)*y*d^2+3^b*3^(b+1)*d^3, ?_⟩
  ring

theorem bound_first (e i k : ℚ) (he : 5≤e) (hi : 2≤ i) (hk : k≤e-4) :
    4≤(i-1)*e-k := by nlinarith

theorem bound_odd (e i k : ℚ) (he : 8≤e) (hi : 5≤ i) (hk : k≤e-4) :
    3≤(i/2-1)*e-i-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hi)]

theorem bound_even (e i k : ℚ) (he : 8≤e) (hi : 6≤ i) (hk : k≤e-4) :
    6≤(i/2-1)*e-i-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hi)]

theorem skip_positive (e i k : ℚ) (he : 6≤e) (hi : 5≤ i)
    (hk : k≤(i-2)/2) : 0<(i/2-1)*e-i-k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hi)]

theorem diff_shift (k d h : ℕ) (hd : 23*d ≤ 27*k)
    (hh : h ≤ d) : 46*h < 27*(2*(k+1)) := by omega

theorem greater_even (c L A : ℕ) (he : 22≤c)
    (ha : 2≤A) (hl : L+A+1≤c) (hb : L ∣ 2*A^2-1) :
    c+L < 2*c-4 := by
  by_cases h : 4 ≤ A
  · omega
  have h' : A=2 ∨ A=3 := by omega
  rcases h' with h'|h' <;> subst A <;> norm_num at hb <;>
    have := Nat.le_of_dvd (by decide) hb <;> omega

end Cancel


section Jets
variable {T K : Type*} [Field K]

theorem commute_iter (d g : T → T) (h : Function.Commute d g)
    (n : ℕ) (x : T) : g (d^[n] x) = d^[n] (g x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ←h, ih]

theorem lower_order (d : T → T) (ord : ℕ → T → Prop)
    (h : ∀ a y, ord (a+1) y → ord a (d y))
    (j b : ℕ) (v : T) (hv : ord (j+b) v) :
    ord b (d^[j] v) := by
  induction j generalizing v with
  | zero => simpa using hv
  | succ j ih =>
    rw [Function.iterate_succ_apply]
    apply ih
    apply h
    simpa [Nat.succ_add] using hv

theorem jet_identity (d g : T → T) (ev : T → K) (ord : ℕ → T → Prop)
    (D : K → K) (p : K) (hp : p≠0) (v : T)
    (comm : Function.Commute d g)
    (step : ∀ a y, ord (a+1) y → ord a (d y))
    (van : ∀ a y, ord (a+1) y → ev y = 0)
    (split : ∀ y, ev (g y)=D (ev y)-p*ev (d y))
    (j b : ℕ) (jac : ord (j+(b+1)) (g v)) :
    ev (d^[j+1] v) = D (ev (d^[j] v))/p := by
  have hz := van b _ (lower_order d ord step j (b+1) (g v) jac)
  rw [←commute_iter d g comm, split] at hz
  rw [Function.iterate_succ_apply', eq_div_iff hp]
  linear_combination -hz

theorem normalized_commutator (p r b c d w m : K) (hp : p≠0) :
    (c*p-b*w)/p^2-r*((d*p-b*m)/p^2)/p =
    (c-((w*b+r*d)*p-r*b*m)/p^2)/p := by
  field_simp
  ring

theorem next_denominator (a b f g j : K) (hf : f≠0) (m : ℕ) :
    (b*f^ (m+1)-a*j*f^m*g)/(f^(m+1))^2/f =
       (f*b-j*g*a)/f^(m+3) := by
  simp only [pow_succ]
  field_simp

end Jets


section Endpoint

theorem gap_deduct (j N M a b : ℚ)
    (hj : 1≤j) (h : j*N-M≤(2*j-1)*b) (hb : b≤N-a-2) :
    (2*j-1)*(a+2) ≤ (j-1)*N+M := by
  nlinarith [mul_nonneg (show 0≤2*j-1 by linarith) (sub_nonneg.mpr hb)]

theorem gap_scale (j q p B t L a : ℚ)
    (hj : 1≤j) (hB : 0<B) (hL : 0<L)
    (ha : 2*B*t≤a*L)
    (h : (2*j-1)*(a+2) ≤ (j-1)*(B*q)+B*p) :
    2*(2*j-1)*t < (j-2)*(q*L)+(p+q)*L := by
  apply lt_of_mul_lt_mul_left _ hB.le
  have hr : 0<2*j-1 := by linarith
  have hs : 2*B*t < (a+2)*L := by linarith
  linarith [mul_lt_mul_of_pos_left hs hr,mul_le_mul_of_nonneg_right h hL.le]

theorem three_tau (c t x y : ℚ)
    (hc : 4≤c) (ht : 0<t) (hy : y≤(2*c-3)*t)
    (h : 2*(2*(2*c-3)-1)*t < ((2*c-3)-2)*x+y) :
    3*t < x := by
  by_contra! hn
  linarith [mul_le_mul_of_nonneg_left hn (show 0≤2*c-5 by linarith)]

theorem force_large_A (A t d x : ℚ)
    (hd : 0<d) (hd' : d≤2*t)
    (hx : 3*t<x) (h : x≤A*d-t) : 2<A := by
  by_contra! hn
  nlinarith

theorem force_one (l : ℕ) (ho : Odd l) (x y : ℚ)
    (hy : 0<y) (h : (l+1:ℚ)*y≤x) (k : x<4*y) : l=1 := by
  have hl : (l:ℚ)<3 := by
    by_contra! hn
    nlinarith
  have ht : l<3 := by exact_mod_cast hl
  obtain ⟨j,hj⟩:=ho
  omega

end Endpoint

#print axioms cancel_last
#print axioms combine_moment
#print axioms third_root
#print axioms cube_gain
#print axioms bound_first
#print axioms bound_odd
#print axioms bound_even
#print axioms skip_positive
#print axioms diff_shift
#print axioms greater_even
#print axioms commute_iter
#print axioms lower_order
#print axioms jet_identity
#print axioms normalized_commutator
#print axioms next_denominator
#print axioms gap_deduct
#print axioms gap_scale
#print axioms three_tau
#print axioms force_large_A
#print axioms force_one

end OddMoments
