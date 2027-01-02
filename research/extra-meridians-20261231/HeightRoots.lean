import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Positivity

namespace HeightRoots

theorem leading (l d a b : ℝ)
    (hd : l < 2*d) (ha : a ≠ 0)
    (hb : d*b = a*(2*d-l)) : b ≠ 0 := by
  intro h
  rw [h,mul_zero] at hb
  exact (mul_ne_zero ha (sub_ne_zero.mpr (ne_of_gt hd))) hb.symm

theorem weighted (t p v w q : ℝ)
    (he : (1-t^2)*w-2*t*v+q*p=0) :
    -4*t*(1-t^2)*(q*p^2+(1-t^2)*v^2) +
    (1-t^2)^2*(2*q*p*v-2*t*v^2+2*(1-t^2)*v*w)
        = -4*t*(1-t^2)*q*p^2-2*t*(1-t^2)^2*v^2 := by
  linear_combination 2*(1-t^2)^2*v*he

theorem decreasing (t p v q : ℝ) (ht : 0<t) (hx : t^2<1) (hq : 0<q)
    (hp : p ≠ 0 ∨ v ≠ 0) :
    -4*t*(1-t^2)*q*p^2-2*t*(1-t^2)^2*v^2 < 0 := by
  have e := sub_pos.mpr hx
  have a : 0 < 4*t*(1-t^2)*q := by positivity
  have b : 0 < 2*t*(1-t^2)^2 := by positivity
  rcases hp with hp|hp
  · have h := mul_pos a (sq_pos_of_ne_zero hp)
    have k := mul_nonneg b.le (sq_nonneg v)
    linarith
  · have h := mul_pos b (sq_pos_of_ne_zero hp)
    have k := mul_nonneg a.le (sq_nonneg p)
    linarith

theorem reflectedWeight (s h L : ℝ) (hh : 0<h)
    (hm : s+h/2<L) : (s+h-L)^2 < (s-L)^2 := by
  nlinarith [mul_pos hh (sub_pos.mpr hm)]

theorem reflectedPoint (k h L : ℝ) (lo : (k+1/2)*h<L)
    (hi : L<(k+1)*h) :
    k*h < 2*L-(k+1)*h ∧ 2*L-(k+1)*h < L := by
  constructor <;> linarith

theorem twoSides (d k l : ℕ) (r s : ℝ)
    (r0 : 0 ≤ r) (s0 : 0 ≤ s) (r1 : r < 1) (s1 : s < 1)
    (h : (k:ℝ)+r+l+s=d+1/2)
    (bound : 1/2<r → 1/2<s → k+l+2≤d) :
    k+l=d ∧ r+s=1/2 := by
  have lo : k+l ≤ d := by
    by_contra! he
    have h1 : (d:ℝ)+1 ≤ (k:ℝ)+l := by exact_mod_cast he
    linarith
  have hi : d ≤ k+l := by
    by_contra! he
    have h1 : (k:ℝ)+l+1 ≤ d := by exact_mod_cast he
    have h2 := bound (by linarith) (by linarith)
    have h3 : (k:ℝ)+l+2 ≤ d := by exact_mod_cast h2
    linarith
  have eq := le_antisymm lo hi
  have hr : (k:ℝ)+l=d := by exact_mod_cast eq
  exact ⟨eq,by linarith⟩

#print axioms leading
#print axioms weighted
#print axioms decreasing
#print axioms reflectedWeight
#print axioms reflectedPoint
#print axioms twoSides

end HeightRoots
