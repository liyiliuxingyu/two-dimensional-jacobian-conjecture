import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace FinitePhase

theorem wronskianPole (q h a z t : ℚ)
    (hp : z≤q*(h-1)-q*(q-1)/2-t)
    (hf : q-t≤a/2) :
    z≤q*(h-2)+a/2-q*(q-1)/2 := by linarith

theorem integerLoss (q : ℤ) : 0≤q*(q-1) := by
  rcases le_or_gt q 0 with h|h
  · exact mul_nonneg_of_nonpos_of_nonpos h (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem poleRelax (q h a z : ℚ)
    (hh : 2≤h) (hq : q≤a) (hn : 0≤q*(q-1))
    (hp : z≤q*(h-2)+a/2-q*(q-1)/2) :
    z≤a*(h-3/2) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hq) (sub_nonneg.mpr hh)]

theorem critical (n r : ℚ) (e : ℚ)
    (h : e=n-r) : e+(r-1)=n-1 := by linarith

theorem sumBudget (n h k : ℚ)
    (hn : 0<n)
    (hp : h*(h-1)/2-(1-k)/n≤(n-1)*(h-3/2)) :
    k≤1+n*((n-1)*(h-3/2)-h*(h-1)/2) := by
  have hq : h*(h-1)/2-(n-1)*(h-3/2)≤(1-k)/n := by linarith
  have hr := (le_div_iff₀ hn).mp hq
  linarith

theorem widthDrop (n h : ℚ) :
    (n-1)*(h+1-3/2)-(h+1)*h/2 -
     ((n-1)*(h-3/2)-h*(h-1)/2)=n-1-h := by ring

theorem cubicIdentity (n h : ℚ) :
    (1+n*(n-1)*(n-3)/2) -
    (1+n*((n-1)*(h-3/2)-h*(h-1)/2)) =
    n*(n-1-h)*(n-h)/2 := by ring

theorem cubicBound (n h k : ℚ) (hn : 0≤n) (hh : h≤n-1)
    (hp : k≤1+n*((n-1)*(h-3/2)-h*(h-1)/2)) :
    k≤1+n*(n-1)*(n-3)/2 := by
  have hz : 0≤n*(n-1-h)*(n-h) :=
    mul_nonneg (mul_nonneg hn (by linarith)) (by linarith)
  linarith [cubicIdentity n h]

theorem phaseDivisor (n r k u : ℤ) (hr : r ∣ n)
    (hu : r ∣ u) (h : n ∣ k-u) : r ∣ k := by
  have hk := dvd_trans hr h
  obtain ⟨a,ha⟩ := hk
  obtain ⟨b,hb⟩ := hu
  exact ⟨a+b,by linarith⟩

theorem phaseNotOne (n r k : ℤ) (hr : r ∣ n)
    (hk : r ∣ k) (h : 1<r) : ¬ n ∣ k-1 := by
  intro hp
  obtain ⟨a,ha⟩ := hk
  obtain ⟨b,hb⟩ := dvd_trans hr hp
  have hz : r ∣ 1 := ⟨a-b,by linarith⟩
  have h₁ := Int.le_of_dvd (by decide : (0:ℤ)<1) hz
  omega

theorem firstIndex (k r L : ℕ) (hr : 0<r) (h : k*r≤L) :
    k≤L/r := (Nat.le_div_iff_mul_le hr).mpr h

theorem residueSign (c n h b z v : ℚ) (hn : 0<n)
    (hh : 0<h) (hb : b=-z/h) (hv : v=c*h/n*b) :
    v= -c/n*z := by
  rw [hv,hb]
  field_simp

#print axioms wronskianPole
#print axioms integerLoss
#print axioms poleRelax
#print axioms critical
#print axioms sumBudget
#print axioms widthDrop
#print axioms cubicIdentity
#print axioms cubicBound
#print axioms phaseDivisor
#print axioms phaseNotOne
#print axioms firstIndex
#print axioms residueSign

end FinitePhase
