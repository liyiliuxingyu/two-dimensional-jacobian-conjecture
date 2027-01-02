import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum

namespace SexticBoundary

variable {K : Type*} [Field K]

theorem squareColumn {c P H a l : K} (h : H ≠ 0)
    (s : l^2 = c*H*P) (t : l^3 = H*a) :
    c^3*H*P^3 = a^2 := by
  apply mul_left_cancel₀ (pow_ne_zero 2 h)
  calc
    _ = (c*H*P)^3 := by ring
    _ = (H*a)^2 := by rw [← s, ← t]; ring
    _ = _ := by ring

theorem fourthColumn {c P H T l : K} (h : H ≠ 0)
    (s : l^2 = c*H*P) (t : l^4 = H*T) :
    T = c^2*H*P^2 := by
  apply mul_left_cancel₀ h
  rw [← t, show l^4=(l^2)^2 by ring, s]
  ring

theorem forcing {m A z : K} (hm : m ≠ 0) (hz : z ≠ 0)
    (eq : m * A^17 * z = 0) : A = 0 := by
  by_contra h
  exact mul_ne_zero (mul_ne_zero hm (pow_ne_zero 17 h)) hz eq

theorem zeroB [CharZero K] {c d e : K} (h : d * e = 0)
    (s : c^3 = 9 * e^2) (r : c^2*e + c*d^2 = 0) : c=0 ∧ e=0 := by
  have ez : e = 0 := by
    by_contra ne
    have dz := (mul_eq_zero.mp h).resolve_right ne
    have cz : c ≠ 0 := by
      intro eq
      have q : (9 : K)*e^2 = 0 := by rw [← s, eq]; ring
      exact mul_ne_zero (by norm_num) (pow_ne_zero 2 ne) q
    rw [dz, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero] at r
    exact mul_ne_zero (pow_ne_zero 2 cz) ne r
  refine ⟨?_, ez⟩
  by_contra hn
  exact pow_ne_zero 3 hn (by rw [s, ez]; ring)

def j (t y : K) : K := -12*y*t - 72*y + 3*t^3 + t
def m (t y : K) : K := 9*y*t + 9*y + 3*t^3 - t^2
def n (t y : K) : K := 18*y + 3*t^3 - 3*t^2 - 2*t
def u (t : K) : K := 6*t^3+39*t^2-40*t-21
def v (t : K) : K := 3*t^3-6*t^2-3*t-2

theorem substitute12 (c d e : K) :
    j (6*e-1) (c^3) = 4*(6*e-1)*(1-9*e-18*c*d-3*c^3+27*e^2)
      + 72*c*((6*e-1)*d-c^2) := by
  unfold j
  ring

theorem substitute13 (c d e : K) :
    c*m (6*e-1) (c^3) = -(6*e-1)^2*(4*c-18*c*e-9*d^2-9*c^2*d)
       - (9*((6*e-1)*d+c^2)+9*(6*e-1)*c^2)*((6*e-1)*d-c^2) := by
  unfold m
  ring

theorem substitute14 (c d e : K) :
    c^2*n (6*e-1) (c^3) = -2*(6*e-1)^2*(4*d+6*c^2-18*d*e-9*c^2*e-9*c*d^2)
      - (-8*(6*e-1)+36*(6*e-1)*e+18*c*((6*e-1)*d+c^2))*((6*e-1)*d-c^2) := by
  unfold n
  ring

theorem removeY (t y : K) : t*u t = 3*j t y+(2*t+12)*n t y := by
  unfold j n u
  ring

theorem removeYAgain (t y : K) : t*v t = (t+1)*n t y-2*m t y := by
  unfold m n v
  ring

theorem bezout (t : K) :
    (-21*t^2+57*t-6)*u t + (42*t^2+243*t-481)*v t = 1088 := by
  unfold u v
  ring

theorem incompatible [CharZero K] {t y : K} (ht : t ≠ 0)
    (hj : j t y = 0) (hm : m t y = 0) (hn : n t y = 0) : False := by
  have hu := removeY t y
  have hv := removeYAgain t y
  rw [hj, hn, mul_zero, mul_zero, add_zero] at hu
  rw [hn, hm, mul_zero, mul_zero, sub_zero] at hv
  have hb := bezout t
  rw [(mul_eq_zero.mp hu).resolve_left ht, (mul_eq_zero.mp hv).resolve_left ht] at hb
  norm_num at hb

theorem normalized [CharZero K] {c d e : K}
    (h₁ : (6*e-1)*d-c^2 = 0)
    (h₂ : 1-9*e-18*c*d-3*c^3+27*e^2 = 0)
    (h₃ : 4*c-18*c*e-9*d^2-9*c^2*d = 0)
    (h₄ : 4*d+6*c^2-18*d*e-9*c^2*e-9*c*d^2 = 0) :
    c=0 ∧ d=0 ∧ 27*e^2-9*e+1=0 := by
  have cz : c=0 := by
    by_contra hc
    have ht : 6*e-1 ≠ 0 := by
      intro hz
      rw [hz, zero_mul, zero_sub, neg_eq_zero] at h₁
      exact pow_ne_zero 2 hc h₁
    have hj := substitute12 c d e
    have hm := substitute13 c d e
    have hn := substitute14 c d e
    rw [h₁, h₂, mul_zero, mul_zero, add_zero] at hj
    rw [h₁, h₃, mul_zero, mul_zero, sub_zero] at hm
    rw [h₁, h₄, mul_zero, mul_zero, sub_zero] at hn
    exact incompatible ht hj ((mul_eq_zero.mp hm).resolve_left hc)
        ((mul_eq_zero.mp hn).resolve_left (pow_ne_zero 2 hc))
  rw [cz] at h₂ h₃
  have dz : d=0 := by
    by_contra hd
    have bad : (9 : K) * d^2 = 0 := by linear_combination -h₃
    exact mul_ne_zero (by norm_num) (pow_ne_zero 2 hd) bad
  exact ⟨cz,dz,by linear_combination h₂⟩

theorem rotation (x z e : K) (h : z^3 = 1) :
    (z*x)^6+(z*x)^3+e=x^6+x^3+e := by
  rw [mul_pow, mul_pow, show z^6=(z^3)^2 by ring, h]
  ring

#print axioms squareColumn
#print axioms fourthColumn
#print axioms forcing
#print axioms zeroB
#print axioms substitute12
#print axioms substitute13
#print axioms substitute14
#print axioms removeY
#print axioms removeYAgain
#print axioms bezout
#print axioms incompatible
#print axioms normalized
#print axioms rotation

end SexticBoundary
