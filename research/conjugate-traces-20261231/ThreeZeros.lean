import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ThreeZeros

theorem zeroCases {n z q d u : ℤ}
    (hn : 1 ≤ n) (hz : 1 ≤ z) (hm : n*z=2)
    (hq : 1 ≤ q) (hd : d=1 ∨ d=3) (hu : 0 ≤ u)
    (h : q*d=3-n*u) :
    (q=1 ∧ d=3 ∧ u=0) ∨ (q=3 ∧ d=1 ∧ u=0) ∨
    (q=1 ∧ d=1 ∧ u=z) ∨ (q=2 ∧ d=1 ∧ n=1 ∧ z=2 ∧ u=1) := by
  have h1 : n ≤ 2 := by nlinarith
  rcases hd with rfl | rfl
  · rcases (show n=1 ∨ n=2 by omega) with rfl | rfl <;> omega
  · have h0 : u=0 := by nlinarith
    rw [h0, mul_zero] at h
    omega

theorem positiveOrder {W j m f L : ℤ}
    (hj : 0 < j) (hm : 0 < m)
    (h : f*L=W-j*m) : f*L < W := by
  nlinarith

theorem twoMarks {b L j e : ℤ}
    (hb : 0 < b) (hj : 0 < j)
    (h : e*b=(L-2*b*j)+b*j) : e*b < L := by
  nlinarith

theorem endpoint {p q r h l n : ℤ}
    (hp : 0 < p) (hpq : q < p) (hq : 1 < q) (hr : 1 ≤ r)
    (hh : 0 < h) (hu : h ∣ p ∨ h ∣ q)
    (hl : 0 < l) (hn : n ≤ 2)
    (he : 2*h*l=r*((p+q)*(l+3)-n)) :
    r=1 ∧ h=p ∧ (p-q)*l=3*(p+q)-n := by
  have hh1 : h ≤ p := by
    rcases hu with hh2 | hh2
    · exact Int.le_of_dvd hp hh2
    · exact (Int.le_of_dvd (by omega : 0 < q) hh2).trans hpq.le
  have hh2 : 2*h > r*(p+q) := by
    have h0 : 0 < r*(3*(p+q)-n) := mul_pos (by omega) (by omega)
    apply lt_of_mul_lt_mul_right _ hl.le
    linarith
  have hr1 : r=1 := by
    by_contra! h0
    have hre : 2 ≤ r := by omega
    nlinarith
  subst r
  have hd : h=p := by
    have hq1 : h > q := by linarith
    rcases hu with ⟨a,ha⟩ | h0
    · have hpa : h < p → 2 ≤ a := by
        intro hhp
        by_contra! hlt
        have hl1 : a ≤ 1 := by omega
        nlinarith
      by_contra! hne
      have h2 := hpa (by omega)
      nlinarith
    · exact False.elim ((not_lt_of_ge (Int.le_of_dvd (by omega : 0 < q) h0)) hq1)
  subst h
  exact ⟨rfl,rfl,by linarith⟩

#print axioms zeroCases
#print axioms positiveOrder
#print axioms twoMarks
#print axioms endpoint

end ThreeZeros
