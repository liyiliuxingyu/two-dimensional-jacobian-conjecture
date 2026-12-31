import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Rat.Defs

namespace ConjugateBound

theorem bracketIterate {d : ℕ → ℚ} {M : ℕ} {c : ℚ}
    (h : ∀ i, i < M → d (i+1) ≤ d i + c) :
    d M ≤ d 0 + (M : ℚ)*c := by
  induction M with
  | zero => simp
  | succ n ih =>
    have hn := h n (Nat.lt_succ_self n)
    have hi := ih (fun i h' => h i (Nat.lt_succ_of_lt h'))
    rw [Nat.cast_succ]
    linarith

theorem subtractConstant {m N h u a : ℚ}
    (hb : -m*h ≤ u+N*(-h+a)) : (N-m)*h ≤ u+N*a := by
  linarith

theorem forceHigh {m N h u a : ℚ}
    (hne : m ≠ N) (hh : 0 < h) (hu : u+N*a ≤ 0)
    (hb : (N-m)*h ≤ u+N*a) : N < m := by
  by_contra! hn
  have hp : 0 < (N-m)*h := mul_pos (sub_pos.mpr (lt_of_le_of_ne hn hne)) hh
  linarith

theorem weightBound {D N r s v : ℚ}
    (h : N < D) (hr : 0 ≤ r)
    (hv : 0 < v → D*v ≤ D*r+N*s+N*(v-r-s)) : v ≤ r := by
  by_contra! hf
  have hp := hv (lt_of_le_of_lt hr hf)
  nlinarith

theorem secondWeight {D N r s v : ℚ}
    (h : N < D)
    (hv : N*v ≤ D*r+N*s+D*(v-r-s)) : s ≤ v := by
  by_contra! hf
  nlinarith

theorem sameCorner {D N r s v w : ℚ}
    (h : N < D) (hw : v+w = r+s)
    (hu : D*v+N*w = D*r+N*s) : v=r ∧ w=s := by
  have he : (D-N)*(v-r)=0 := by
    have hh := congrArg (fun z : ℚ => N*z) hw
    linarith
  have hz := (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr (ne_of_gt h))
  constructor <;> linarith

theorem rootCost {D N h l : ℚ}
    (hD : N < D) (hl : l < h)
    (he : (D-N)*h ≤ (D-N)*l) : False := by
  exact (not_lt_of_ge he) (mul_lt_mul_of_pos_left hl (sub_pos.mpr hD))

#print axioms bracketIterate
#print axioms subtractConstant
#print axioms forceHigh
#print axioms weightBound
#print axioms secondWeight
#print axioms sameCorner
#print axioms rootCost

end ConjugateBound
