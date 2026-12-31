import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace RotationSums

theorem oddSum {G : Type*} [AddCommGroup G] (H : AddSubgroup G) (g : G)
    (j : ℕ) (h : 2 • g ∈ H) (hs : (2*j+1) • g ∈ H) : g ∈ H := by
  have hx : j • ((2:ℕ) • g) ∈ H := H.nsmul_mem h j
  rw [← mul_nsmul] at hx
  rw [add_nsmul,one_nsmul] at hs
  exact (H.add_mem_cancel_left hx).mp hs

theorem oddModulus {G : Type*} [AddCommGroup G] (H : AddSubgroup G) (g : G)
    (j : ℕ) (h : (2:ℕ) • g ∈ H) (hs : (2*j+1) • g = 0) : g ∈ H :=
  oddSum H g j h (by rw [hs]; exact H.zero_mem)

theorem degreeCoprime (a n t j d : ℕ)
    (h : (a*n+1)*d ∣ a*(j*t)) : a*n+1 ∣ j*t := by
  have hv : (a*n+1) ∣ a*(j*t) := dvd_trans (dvd_mul_right _ _) h
  have hw := dvd_mul_of_dvd_right hv n
  have hz : (a*n+1) ∣ (a*n+1)*(j*t) := dvd_mul_right _ _
  have e : (a*n+1)*(j*t)-n*(a*(j*t))=j*t := by
    rw [show (a*n+1)*(j*t)=j*t+n*(a*(j*t)) by ring, Nat.add_sub_cancel]
  rw [← e]
  exact Nat.dvd_sub hz hw

theorem chartDegree (a n d t : ℕ) (h : (a*n+1)*d=a*t) : a ∣ d := by
  have ha : a*(n*d)+d=a*t := by nlinarith only [h]
  have he : a*t-a*(n*d)=d := by omega
  rw [← he]
  exact Nat.dvd_sub (dvd_mul_right _ _) (dvd_mul_right _ _)

theorem noMultiplePoles (d a s : ℕ) (ha : 3 ≤ a)
    (hs : (s+1)*(a-1)*d+2*a ≤ 2*a*d) : s ≤ 1 := by
  by_contra! hc
  have hb := Nat.mul_le_mul_right (a-1) (show 3 ≤ s+1 by omega)
  have hl := Nat.mul_le_mul_right d (show 2*a ≤ (s+1)*(a-1) by omega)
  omega

theorem ordinaryRoots (a m : ℕ) (ha : 2 ≤ a) (hm : 2 ≤ m) :
    a*(m-1)+1 = m+(a-1)*(m-1) ∧ 2 ≤ a*((a-1)*(m-1)) := by
  have h := Nat.mul_le_mul (show 1 ≤ a-1 by omega) (show 1 ≤ m-1 by omega)
  have t := Nat.mul_le_mul ha h
  have hi := Nat.succ_mul (a-1) (m-1)
  rw [Nat.succ_eq_add_one,Nat.sub_add_cancel (by omega)] at hi
  omega

#print axioms oddSum
#print axioms oddModulus
#print axioms degreeCoprime
#print axioms chartDegree
#print axioms noMultiplePoles
#print axioms ordinaryRoots

end RotationSums
