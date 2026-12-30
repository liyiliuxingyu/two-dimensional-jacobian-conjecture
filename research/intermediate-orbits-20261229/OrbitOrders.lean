import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace OrbitOrders

theorem proper_divisor (x h : ℤ) (hp : 0 < h) (xp : 0 < x)
    (dvd : h ∣ x) : h = x ∨ 2*h ≤ x := by
  obtain ⟨k,hk⟩ := dvd
  by_cases a : k=1
  · left
    rw [hk,a,mul_one]
  · right
    have k0 : 0 < k := by
      by_contra! neg
      nlinarith
    have : 2 ≤ k := by omega
    nlinarith

theorem two (p q h m : ℤ) (pq : p>q) (q2 : 2 ≤ q) (hp : 0 < h)
    (mp : 0 < m)
    (choices : (h ∣ q ∧ h ∣ p*m-1) ∨ (h ∣ p ∧ h ∣ q*m-1))
    (eq : (p+q)*m-1=2*h) :
    m=1 ∧ h=q ∧ p=q+1 := by
  have upper : h ≤ p := by
    rcases choices with a|b
    · have := proper_divisor q h hp (by omega) a.1
      omega
    · have := proper_divisor p h hp (by omega) b.1
      omega
  have one : m=1 := by
    by_contra hne
    have ge : 2 ≤ m := by omega
    have bound := mul_le_mul_of_nonneg_left ge (show 0 ≤ p+q by omega)
    linarith
  subst m
  simp only [mul_one] at eq choices
  rcases choices with a|b
  · have := proper_divisor q h hp (by omega) a.1
    omega
  · have := proper_divisor (q-1) h hp (by omega) b.2
    omega

theorem three (p q h m : ℤ) (pq : p>q) (q2 : 2 ≤ q) (hp : 0 < h)
    (mp : 0 < m)
    (choices : (h ∣ q ∧ h ∣ p*m-1) ∨ (h ∣ p ∧ h ∣ q*m-1))
    (eq : (p+q)*m-1=3*h) :
    (m=1 ∧ h=q ∧ p=2*q+1) ∨ (m=1 ∧ h=q-1 ∧ p=2*q-2) ∨
    (m=2 ∧ h=p ∧ p=2*q-1) := by
  have upper : h ≤ p := by
    rcases choices with a|b
    · have := proper_divisor q h hp (by omega) a.1
      omega
    · have := proper_divisor p h hp (by omega) b.1
      omega
  have small : m=1 ∨ m=2 := by
    by_contra neg
    have ge : 3 ≤ m := by omega
    have bound := mul_le_mul_of_nonneg_left ge (show 0 ≤ p+q by omega)
    linarith
  rcases small with one|twoM
  · subst m
    simp only [mul_one] at eq choices
    rcases choices with a|b
    · have := proper_divisor q h hp (by omega) a.1
      omega
    · have := proper_divisor p h hp (by omega) b.1
      have := proper_divisor (q-1) h hp (by omega) b.2
      omega
  · subst m
    rcases choices with a|b
    · have := proper_divisor q h hp (by omega) a.1
      omega
    · have := proper_divisor p h hp (by omega) b.1
      omega

#print axioms proper_divisor
#print axioms two
#print axioms three

end OrbitOrders
