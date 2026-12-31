import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CuspTransfer

theorem lineCubic (t w : ℚ) :
    w^3-3*(w^2-2*t)*w+2*(w^3-3*t*w)=0 := by ring

theorem tangentNorm (t w : ℚ) :
    (w^2-2*t)^3-(w^3-3*t*w)^2=3*t^2*w^2-8*t^3 := by ring

theorem partialCoefficient {N c r t m l k : ℚ}
    (h : N*c*r = N*t-m*l-k) :
    N*(3*c^2*r - 3*t*c) = -3*c*(m*l+k) := by
  linear_combination 3*c*h

theorem linearCoefficient {a J C N t l m : ℚ}
    (h : 6*a*J*C = -1) :
    (-2)*a*C*(3*J*m*l^2 - 6*J*N*t^2)=m*l^2-2*N*t^2 := by
  linear_combination (-m*l^2+2*N*t^2)*h

theorem gap {n m : ℤ} (hm : 0 < m) (hn : m < n) :
    2*m+3*n < 5*n ∧ 5*n < 2*(2*m+3*n) ∧
    0 < 3*n ∧ 3*n < 2*m+3*n := by omega

theorem twoPowers {d : ℤ} (hd : 0 < d) (h3 : d ∣ 3) (h5 : d ∣ 5) :
    d=1 := by
  obtain ⟨i,hi⟩ := h3
  obtain ⟨j,hj⟩ := h5
  have he : 1 = d*(2*i-j) := by
    linear_combination 2*hi-hj
  have hp : 1 ≤ 2*i-j := by
    by_contra! h
    have hle : 2*i-j ≤ 0 := by omega
    nlinarith
  nlinarith

theorem reducePole {a s : ℤ} (hs : 0 < s) (ha : s < a) :
    2 ≤ a+1-s ∧ a+1-s ≤ a ∧ (a+1-s=a ↔ s=1) := by omega

theorem alternateRoot (t w u : ℚ) (h : u^2+w*u-2*w^2+6*t=0) :
    u^3-3*(w^2-2*t)*u+2*(w^3-3*t*w)=0 := by
  linear_combination (u-w)*h

#print axioms lineCubic
#print axioms tangentNorm
#print axioms partialCoefficient
#print axioms linearCoefficient
#print axioms gap
#print axioms twoPowers
#print axioms reducePole
#print axioms alternateRoot

end CuspTransfer
