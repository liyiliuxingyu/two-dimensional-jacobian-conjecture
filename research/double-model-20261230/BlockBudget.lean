import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace BlockBudget

theorem singleCycle (b j : ℤ) : b*j-1=b*(j-1)+(b-1) := by ring

theorem gapTrace (d δ j L h : ℤ) (hd : δ ≤ d) (hj : j < δ)
    (hl : 0 < L) (hh : 0 < h) :
    (j-1)*L-(d-1)*L-h < 0 := by
  have pos := mul_pos (show 0 < d-j by omega) hl
  nlinarith

theorem smallerDegree (L v δ : ℤ) (hf : 3*v+1 ≤ L)
    (hv : 0 < v) (ht : δ ≤ 2*v+1) : δ < L := by omega

theorem strictGap (v D h : ℤ) (hv : 1 ≤ v) (hd : 0 < D) (hh : 0 < h) :
    (2*v+1)*D-h < 3*v*D := by
  have pos := mul_nonneg (show 0 ≤ v-1 by omega) (le_of_lt hd)
  nlinarith

theorem notMultiple (v D h : ℤ) (hh : 0 < h) (hd : h < D) :
    ¬ D ∣ (2*v+1)*D-h := by
  intro eq
  obtain ⟨k, hk⟩ := eq
  have dh : D ∣ h := by
    refine ⟨2*v+1-k, ?_⟩
    nlinarith
  exact (not_le.mpr hd) (Int.le_of_dvd hh dh)

theorem exactCost (q a L e N n : ℤ) (hN : a*L=N)
    (he : N=(2*a+1)*e+1) (hn : n=q*(2*a+1)*e) :
    q*L*a=n+q := by
  calc q*L*a = q*(a*L) := by ring
       _ = n+q := by rw [hN, he, hn]; ring

theorem affineDeficit (q b L : ℤ) (hq : 3 ≤ q) (hb : 2 ≤ b)
    (hl : 3 ≤ L) : q+b < (b-1)*q*L := by
  have ql : 9 ≤ q*L := by nlinarith
  have spare := mul_nonneg (show 0 ≤ b-2 by omega) (show 0 ≤ q*L-1 by omega)
  have rem := mul_nonneg (show 0 ≤ L-3 by omega) (show 0 ≤ q by omega)
  nlinarith

theorem noBlocks (q b L n g R : ℤ) (hq : 3 ≤ q) (hb : 2 ≤ b) (hl : 3 ≤ L)
    (count : n=b*g) (connect : g-1 ≤ R)
    (loss : b*R+(b-1)*q*L ≤ n+q) : False := by
  have cost := affineDeficit q b L hq hb hl
  have bound := mul_le_mul_of_nonneg_left connect (show 0 ≤ b by omega)
  nlinarith

theorem fixedLetters (a e q m : ℤ) (ha : 1 ≤ a) (hm : m ≤ a)
    (he : 1 ≤ e) (hq : 3 ≤ q) : 3 ≤ q*(2*a+1)*e-(m+1) := by
  have base : 3*(2*a+1) ≤ q*(2*a+1) := by nlinarith
  have pos := mul_nonneg (show 0 ≤ q*(2*a+1) by omega) (show 0 ≤ e-1 by omega)
  nlinarith

#print axioms singleCycle
#print axioms gapTrace
#print axioms smallerDegree
#print axioms strictGap
#print axioms notMultiple
#print axioms exactCost
#print axioms affineDeficit
#print axioms noBlocks
#print axioms fixedLetters

end BlockBudget
