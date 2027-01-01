import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace RotationInterval

theorem soleResidue (b e d j : ℕ) (hb : b=e+d)
    (hu : d<e) (hh : j<b)
    (hr : j%e=b%e) : j=d := by
  rw [hb, Nat.add_mod_left, Nat.mod_eq_of_lt hu] at hr
  have hx := Nat.mod_add_div j e
  rw [hr] at hx
  by_cases h : j/e=0
  · simp [h] at hx
    exact hx.symm
  · have hw : e ≤ e*(j/e) := Nat.le_mul_of_pos_right e (Nat.pos_of_ne_zero h)
    omega

theorem degreeOfAverage (l e d : ℕ)
    (hd : d<e) (hl : e+1≤l) (hu : l<e+d)
    (hr : ∃ n, l=e*n+1) : l=e+1 := by
  obtain ⟨n,hn⟩ := hr
  have h : n≤1 := by
    by_contra! h
    nlinarith
  have hx : n=0 ∨ n=1 := by omega
  rcases hx with h0|h1
  · simp [h0] at hn
    omega
  · simpa [h1] using hn

theorem width (e d t : ℤ)
    (h : (e+1)*t=(e+d)*(t-1)) : (d-1)*t=e+d := by linarith

theorem targetHeight (t e d s a : ℚ)
    (ht : (d-1)*t=e+d) (h : (d-1)*t=d+(d*s-1)*a) :
    (d*s-1)*a=e := by linarith

theorem coprimeObstruction (a t e : ℕ)
    (hta : t ∣ a) (ht : 1<t) (hc : Nat.Coprime t e) : ¬ a ∣ e := by
  intro h
  have h1 : t ∣ Nat.gcd t e := Nat.dvd_gcd (dvd_refl t) (dvd_trans hta h)
  rw [hc.gcd_eq_one] at h1
  have h2 := Nat.eq_one_of_dvd_one h1
  omega

theorem resonant (a d e j : ℕ)
    (h : j*d*a + a=e) : a ∣ e := by
  rw [←h]
  exact ⟨j*d+1,by ring⟩

theorem lowDegree (a e d : ℚ) (he : 0<e) (ha : a<e+d) :
    (e+d)*(a-e)<d*a := by
  linarith [mul_pos he (sub_pos.mpr ha)]

theorem weight (l e d g a s : ℚ) (hg : g=d-1)
    (hl : l=e-g*s*a) (he : (d*s-1)*a=e) :
    d*l=e-g*a := by
  rw [hl,hg]
  linear_combination (1-d)*he

theorem distance (e d g a l : ℚ)
    (hd : 0<d) (hd' : d≤e-1) (h : g*a<1) (hl : d*l=e-g*a) :
    1<l ∧ d<e*l := by
  have h1 : 1<l := by
    by_contra! hn
    linarith [mul_le_mul_of_nonneg_left hn hd.le]
  constructor
  · exact h1
  · nlinarith

theorem rootChart (e d g : ℤ) (hg : g=d-1) :
    -g-1+(e+d-1) = e-1 := by linarith


theorem equalityExcluded (e t : ℤ) (he : 2 ≤ e) (ht : 3 ≤ t)
    (heq : (2*e+1)*(t-1)=(e+1)*t) : False := by
  nlinarith

theorem faceDivisor (d t c l : ℤ)
    (h : d*(t-1)=l*(c*t)) : d=(d-c*l)*t := by linarith

theorem orbitTotal (e d j m : ℤ)
    (h : 2*e+2=d) (hm : d=j+e*m) (he : 2≤e) (hj : 2≤j) :
    m≤2 := by
  by_contra! hn
  nlinarith

theorem specialSimple (e t : ℤ) (he : 1<e)
    (h : (2*e+2)*(t-1)=(e+1)*t) : t=2 := by
  have h' : (e+1)*(t-2)=0 := by linarith
  rcases mul_eq_zero.mp h' with h0|h1 <;> linarith

theorem outerWidth (e r : ℚ) (he : 0<e)
    (h : (r-1)*(e+1)*e=e*(e+2)*(e+1)) : r=e+3 := by
  have eq : (r-(e+3)) * (e*(e+1))=0 := by linarith
  rcases mul_eq_zero.mp eq with h1|h2
  · linarith
  · nlinarith

theorem totalHeight (e : ℤ) :
    2*(e+1)+2*e*(e+2)=(2*e+2)*(e+2)-2 := by ring

#print axioms soleResidue
#print axioms degreeOfAverage
#print axioms width
#print axioms targetHeight
#print axioms coprimeObstruction
#print axioms resonant
#print axioms lowDegree
#print axioms weight
#print axioms distance
#print axioms rootChart
#print axioms equalityExcluded
#print axioms faceDivisor
#print axioms orbitTotal
#print axioms specialSimple
#print axioms outerWidth
#print axioms totalHeight

end RotationInterval
