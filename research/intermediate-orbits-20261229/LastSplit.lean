import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace LastSplit

theorem base (B A H X K : ℤ) (le : X ≤ A-B)
    (bound : A-B ≤ 2*H) (sub : H ≤ K)
    (large : 8 < X) (even : 2 ∣ K) :
    5 ≤ H ∧ 6 ≤ K := by omega

theorem mixed_one (m j W R : ℤ) (mj : 1 ≤ m)
    (rp : 3 ≤ R) (small : j < W) (pos : W+R ≤ j*m) :
    2 ≤ m := by
  by_contra! neg
  have : m=1 := by omega
  subst m
  omega

theorem mixed_double (s j W R : ℤ)
    (sp : 1 ≤ s) (jp : 1 ≤ j) (wp : 1 ≤ W) (rp : 3 ≤ R)
    (cap : s*W ≤ 8) (small : j < W) (pos : W+R ≤ 2*j) :
    s=1 := by
  by_contra! neg
  have s2 : 2 ≤ s := by omega
  have w5 : 5 ≤ W := by omega
  nlinarith

-- For a positive child at zero, use z as the negative orbit mass.
theorem mixed_zero (j W R f z : ℤ)
    (wp : W ≤ 8) (w0 : 1 ≤ W) (rp : 3 ≤ R) (fp : 1 ≤ f) (zp : 1 ≤ z)
    (eq : 2*j=W+f*R) (loss : W-R=j*z) : False := by
  have large : R ≤ f*R := by nlinarith
  have jpos : 0 < j := by linarith
  have z1 : z=1 := by
    by_contra! hn
    have : 2 ≤ z := by omega
    nlinarith
  subst z
  linarith

theorem mixed_nonzero (j W R f z : ℤ)
    (wp : W ≤ 8) (rp : 3 ≤ R) (fp : 1 ≤ f) (zp : 1 ≤ z)
    (jp : 1 ≤ j) (eq : 2*j=W+R) (loss : j*z=W-f*R) : False := by
  have large : R ≤ f*R := by nlinarith
  have z1 : z=1 := by
    by_contra! hn
    have : 2 ≤ z := by omega
    nlinarith
  subst z
  linarith

#print axioms base
#print axioms mixed_one
#print axioms mixed_double
#print axioms mixed_zero
#print axioms mixed_nonzero

end LastSplit
