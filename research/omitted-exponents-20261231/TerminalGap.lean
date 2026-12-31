import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Algebra.Order.Ring.Int

namespace TerminalGap

theorem bothReturns {d s z f : ℕ} (hs : d ∣ s*z) (hf : d ∣ 1+f*s) :
    d ∣ z := by
  have h1 : d ∣ z + f*(s*z) := by
    have ht := dvd_mul_of_dvd_left hf z
    rw [add_mul, one_mul, mul_assoc] at ht
    exact ht
  exact (Nat.dvd_add_iff_left (dvd_mul_of_dvd_right hs f)).mpr h1

theorem localQuotient {a b n w e d D r h u : ℤ} (h₁ : a = D*d)
    (h₂ : e-n*u = d*w) :
    b*(D*r)*(n*(u+a*h)-e) = b*a*r*(n*D*h-w) := by
  rw [h₁, show e = n*u + d*w by linarith]
  ring

theorem oneStep {a u i j : ℤ} (ha : 0 < a) (h : u + a*i < u + a*j) :
    u+a*i+a ≤ u+a*j := by
  have hij : i < j := by
    by_contra! hh
    nlinarith
  have hc : i+1 ≤ j := by linarith
  nlinarith

theorem endBound {p q m g L J : ℤ}
    (hp : 0 < p) (hq : 2 ≤ q) (hm : 1 ≤ m)
    (hg : g ≤ p) (hl : 1 ≤ L) (hj : 0 < J)
    (h : J*g = ((p+q)*m-1)*L) : m < J := by
  have h1 : 0 < (p+q)*m-1 := by nlinarith
  have h2 : (p+q)*m-1 ≤ J*g := by nlinarith
  by_contra! hh
  nlinarith [mul_le_mul_of_nonneg_left hg hj.le, mul_le_mul_of_nonneg_right hh hp.le]

theorem equalExponents {m v d : ℕ}
    (hm : m < d) (hv : v < d) (h : m % d = v % d) :
    m = v := by
  rwa [Nat.mod_eq_of_lt hm, Nat.mod_eq_of_lt hv] at h

theorem noDirect {m s a u b : ℤ} (hu : 0 < u) (hb : 0 < b)
    (hm : b*(u+a) ≤ m) (hs : s ≤ b*a) : ¬ m < s := by
  nlinarith

theorem perNode {k s G b a r : ℤ} (hb : 0 < b)
    (ha : 0 < a) (hs : 0 < s) (hG : b*a*r ≤ G)
    (h : s*G ≤ b*a*k) : s*r ≤ k := by
  have h1 := mul_le_mul_of_nonneg_left hG hs.le
  have h2 : b*a*(s*r) ≤ b*a*k := by linarith
  exact le_of_mul_le_mul_left h2 (mul_pos hb ha)

#print axioms bothReturns
#print axioms localQuotient
#print axioms oneStep
#print axioms endBound
#print axioms equalExponents
#print axioms noDirect
#print axioms perNode

end TerminalGap
