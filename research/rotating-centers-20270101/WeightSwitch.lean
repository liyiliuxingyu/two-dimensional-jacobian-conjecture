import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace WeightSwitch

theorem orientation (p q b a : ℕ)
    (h1 : a ∣ p*b) (h2 : ∃ n, q*b=a*n+1) :
    a ∣ p := by
  obtain ⟨n,hn⟩ := h2
  have hm := dvd_mul_of_dvd_right h1 q
  rw [show q*(p*b)=a*(p*n)+p by rw [show q*(p*b)=p*(q*b) by ring,hn];ring] at hm
  exact (Nat.dvd_add_iff_right (dvd_mul_right a (p*n))).mpr hm

theorem distinctResidues (e i j : ℕ) (he : 2 ≤ e) (hi : e ∣ i)
    (hj : ∃ n, j=e*n+1) : ¬ i ∣ j := by
  intro hij
  obtain ⟨n,hn⟩ := hj
  have h := dvd_trans hi hij
  rw [hn] at h
  have ht := (Nat.dvd_add_iff_right (dvd_mul_right e n)).mpr h
  exact (show ¬ e ≤ 1 by omega) (Nat.le_of_dvd (by omega) ht)

theorem poleAtInfinity (k r : ℚ) (hk : 1 ≤ k) (hr : 0 < r) :
    1-k*(1+r)<0 := by nlinarith

theorem finitePole (k r w t : ℚ) (hk : 1 ≤ k) (hr : 0 < r)
    (hw : w= -k*(1+r)-1) (ht : -t < w) :
    1+k*(1+r)<t ∧ 2<t := by
  constructor
  · linarith
  · nlinarith

theorem strictHeight (u n w k r : ℚ)
    (hw : w= -k*(1+r)-1) (h : -k < u+n*w) :
    n+k*((1+r)*n-1)<u := by
  rw [hw] at h
  linarith

theorem compareRatios (a n d q r : ℚ) (hn : 0<n) (hd : 0<d)
    (hl : n+d*((1+q)*n-1)<a) (hu : d ≤ -a+n*(1+d*(1+r))) :
    q<r := by
  have hc : d*n*q < d*n*r := by linarith
  by_contra! h
  exact (not_le.mpr hc) (mul_le_mul_of_nonneg_left h (mul_pos hd hn).le)

theorem noLinearTerm (a n d q z : ℚ) (hn : 0<n) (hd : 0<d)
    (hq : 1<q*n) (hl : n+d*((1+q)*n-1)<a)
    (hu : a ≤ n*z) : 0 < z-1-d := by
  have h : n*(1+d)<n*z := by nlinarith
  by_contra! ho
  exact (not_le.mpr h) (mul_le_mul_of_nonneg_left (by linarith) hn.le)

#print axioms orientation
#print axioms distinctResidues
#print axioms poleAtInfinity
#print axioms finitePole
#print axioms strictHeight
#print axioms compareRatios
#print axioms noLinearTerm

end WeightSwitch
