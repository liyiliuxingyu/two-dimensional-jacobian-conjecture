import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.GCD.Basic

/- Arithmetic and the two-by-two differential calculation only.
   Geometry is recorded in connected6.md and incidence6.md. -/
namespace Families

theorem quotientBudget (m l w : ℕ) (bound : l*w+1 ≤ l*m) :
    w < m := by
  by_contra! bad
  have h := Nat.mul_le_mul_left l bad
  omega

theorem twoBranches (m l : ℕ) (hm : 3 ≤ m) (hl : 1 ≤ l) :
    m*l < 2*(m-1)*l := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

theorem cost (m l r : ℕ) (hm : 1 ≤ m) (hr : l ≤ r)
    (budget : (m-1)*l + r + 1 ≤ m*l) : False := by
  have h : (m-1)*l+l=m*l := by
    have he := congrArg (fun x : ℕ => x*l) (Nat.sub_add_cancel hm)
    simpa [Nat.add_mul] using he
  omega

theorem divisibility (m l e : ℕ) (hi : 2 ≤ e) (lo : e ≤ m-2)
    (hc : Nat.Coprime (m-2) l) (hd : m-2 ∣ l*(e-1)) : False := by
  have hh : m-2 ∣ e-1 := hc.dvd_of_dvd_mul_left hd
  have h := Nat.le_of_dvd (by omega : 0 < e-1) hh
  omega

theorem linearDegree (p q m u : ℕ)
    (hp : q ≤ p) (hq : 1 ≤ q) (hm : 2 ≤ m) (hu : u ≤ m-1) :
    p+q-2 < (2*m-2-u)*p + u*q := by
  have h : 2*m-2-u = (m-1)+(m-1-u) := by omega
  have h' : m-1-u+u = m-1 := by omega
  rw [h, Nat.add_mul, Nat.add_assoc]
  have hq' : q ≤ (m-1-u)*p + u*q := by
    calc
      _ ≤ (m-1)*q := by simpa using Nat.mul_le_mul_right q (by omega : 1 ≤ m-1)
      _ = (m-1-u)*q + u*q := by rw [← Nat.add_mul, h']
      _ ≤ _ := Nat.add_le_add_right (Nat.mul_le_mul_left _ hp) _
  have hp' : p ≤ (m-1)*p := by
    simpa using Nat.mul_le_mul_right p (by omega : 1 ≤ m-1)
  omega

theorem wedge (a b da db x₁ x₂ y₁ y₂ : ℚ) :
    (da*x₁+db*y₁)*(-a*x₂-b*y₂)-(da*x₂+db*y₂)*(-a*x₁-b*y₁)
      = (a*db-da*b)*(x₁*y₂-x₂*y₁) := by ring

theorem holeCost (g a h r sumK : ℕ) (ha : 1 ≤ a) (hh : 1 ≤ h)
    (rh : sumK+2=r+2*g+a+h) : r ≤ sumK := by omega

theorem contact (m wi others ei ej restricted weighted slack cost : ℕ)
    (hb : m=1+wi+others+ei+ej+slack)
    (hr : m+cost=wi+ei+weighted+restricted)
    (he : restricted ≤ ej) :
    others + 1 + slack + cost + (ej-restricted) = weighted := by omega

theorem heavy (m w j : ℕ) (hm : 5 ≤ m)
    (step : m < 2*w → 2 ≤ j ∧ w+j+1 ≤ m) : w ≤ m-3 := by
  by_cases h : m < 2*w
  · have := step h
    omega
  · omega

#print axioms holeCost
#print axioms contact
#print axioms heavy
#print axioms quotientBudget
#print axioms twoBranches
#print axioms cost
#print axioms divisibility
#print axioms linearDegree
#print axioms wedge
end Families
