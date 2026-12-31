import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic

namespace SmallIntersections

theorem minDegree (p q r c d : ℕ) (hp : 1 < p)
    (h1 : (p - 1)*(q - 1) ≤ c)
    (h2 : c ≤ d) (h3 : d ≤ (r - 1)*(p - 1))
    (hq : 1 < q) : q ≤ r := by
  rw [Nat.mul_comm (r-1)] at h3
  have h := Nat.le_of_mul_le_mul_left (h1.trans (h2.trans h3)) (Nat.sub_pos_of_lt hp)
  omega

theorem equalLength (p q c d : ℕ)
    (h1 : (p - 1)*(q - 1) ≤ c)
    (h2 : c ≤ d) (h3 : d ≤ (q - 1)*(p - 1)) :
    c = d ∧ d = (q-1)*(p-1) := by
  rw [Nat.mul_comm] at h1
  omega

theorem uniqueRepresentative (p b i : ℕ)
    (h : b + i*p < p) : i = 0 := by
  by_contra hh
  have h' := Nat.mul_le_mul_right p (show 1 ≤ i by omega)
  omega

theorem oddDegree (p d : ℕ) (h : (p*d)%2 = 1) :
    p%2 = 1 ∧ d%2 = 1 := by
  rw [Nat.mul_mod] at h
  have hp : p%2 = 0 ∨ p%2 = 1 := by omega
  have hd : d%2 = 0 ∨ d%2 = 1 := by omega
  rcases hp with ha|ha <;> rcases hd with hb|hb <;>
    simp [ha,hb] at h ⊢

theorem transferred (p q d e h i j : ℕ)
    (hd : 0 < d) (he : 0 < e) (hp : q < p) (hj : j ≤ d)
    (hx : i < p*d*e) (hy : h*d ≤ q*e*j ∨ i = d*h) : h < p*e := by
  suffices h * d < p * e * d from Nat.lt_of_mul_lt_mul_right this
  rcases hy with ha|ha
  · exact lt_of_le_of_lt ha (lt_of_le_of_lt (Nat.mul_le_mul_left _ hj)
      (Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_pos_right hp he) hd))
  · rw [Nat.mul_comm h, ← ha, Nat.mul_right_comm p e d]
    exact hx

theorem projected (q i : ℕ) (hq : 0 < q) (h : q*i = q) : i = 1 := by
  exact Nat.eq_of_mul_eq_mul_left hq (by simpa using h)

theorem firstJump (w q e : ℕ) (h : q ≤ w) (hq : 0 < q)
    (he : 2 ≤ e) : q < w*e := by
  have hh := Nat.mul_le_mul_left w he
  omega

theorem smallJump (e : ℕ) (h : 2 ≤ e) (ho : e % 2 = 1) : 2 < 1*e := by
  omega

#print axioms minDegree
#print axioms equalLength
#print axioms uniqueRepresentative
#print axioms oddDegree
#print axioms transferred
#print axioms projected
#print axioms firstJump
#print axioms smallJump

end SmallIntersections
