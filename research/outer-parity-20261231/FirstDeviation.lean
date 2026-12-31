import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace FirstDeviation

def Spaced (p N : ℕ) (f : ℕ → ℚ) : Prop :=
  ∀ i ≤ N, ¬ p ∣ i → f i = 0

theorem spacedProduct (p N : ℕ) (f g : ℕ → ℚ)
    (hf : Spaced p N f) (hg : Spaced p N g) :
    Spaced p N (fun n => ∑ i ∈ Finset.range (n+1), f i * g (n-i)) := by
  intro n hn hd
  apply Finset.sum_eq_zero
  intro i hi
  have h : i ≤ n := Nat.le_of_lt_succ (Finset.mem_range.mp hi)
  by_cases hpi : p ∣ i
  · have hq : ¬ p ∣ n-i := by
      intro hq
      have hw := Nat.dvd_add hpi hq
      rw [Nat.add_sub_of_le h] at hw
      exact hd hw
    rw [hg _ (by omega) hq, mul_zero]
  · rw [hf _ (by omega) hpi, zero_mul]

theorem spacedInverse (p N : ℕ) (f g : ℕ → ℚ) (hf : Spaced p N f)
    (hf0 : f 0 ≠ 0)
    (hi : ∀ n, 0 < n → n ≤ N →
      f 0*g n + ∑ i ∈ Finset.range n, f (i+1)*g (n-(i+1)) = 0) :
    Spaced p N g := by
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro hn hd
    have hp : 0 < n := Nat.pos_of_ne_zero (by intro h; subst n; exact hd (dvd_zero _))
    have hzero : (∑ i ∈ Finset.range n, f (i+1)*g (n-(i+1))) = 0 := by
      apply Finset.sum_eq_zero
      intro i h
      have hlt := Finset.mem_range.mp h
      by_cases hpi : p ∣ i+1
      · have hq : ¬ p ∣ n-(i+1) := by
          intro hq
          have hw := Nat.dvd_add hpi hq
          rw [Nat.add_sub_of_le (by omega : i+1 ≤ n)] at hw
          exact hd hw
        rw [ih _ (by omega) (by omega) hq, mul_zero]
      · rw [hf _ (by omega) hpi, zero_mul]
    have eq := hi n hp hn
    rw [hzero, add_zero] at eq
    exact (mul_eq_zero.mp eq).resolve_left hf0

theorem lowerShifts (d r j i h : ℤ) (hd : 0 < d) (hr : 0 < r) (hj : j ≤ d+r)
    (hi : i=2 ∨ i=3 ∨ i=4) (hh : d+r < h) :
    j-i*d < r ∧ 0 < h-j ∧ 0 < 2*h-j ∧ 0 < 3*h-j := by
  rcases hi with hi|hi|hi <;> subst i <;> omega

theorem isolated (c f L e h b x : ℚ) (hc : c ≠ 0) (hf : f ≠ 0)
    (he : e ≠ 0) (hl : L ≠ 0) (hh : b < 3*h)
    (hx : (3*h-b)*x = c*(-2*f)*(-e/L^2)) :
    x = 2*c*f*e/((3*h-b)*L^2) ∧ x ≠ 0 := by
  have hp : 3*h-b ≠ 0 := by linarith
  have eq : x = 2*c*f*e/((3*h-b)*L^2) := by
    field_simp at hx ⊢
    linarith
  exact ⟨eq, eq.symm ▸ (show 2*c*f*e/((3*h-b)*L^2) ≠ 0 by
    exact div_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (by decide) hc) hf) he)
      (mul_ne_zero hp (pow_ne_zero _ hl)))⟩

theorem support (m n o v b : ℤ) (hv : 0 < v) (hm : 2 ∣ m)
    (hn : ¬2 ∣ n) (ho : ¬2 ∣ o) (hb : ¬2*v ∣ b) :
    ¬2*v ∣ (m-n)*v ∧ ¬2*v ∣ b-(n-o)*v := by
  constructor
  · rintro ⟨u,hu⟩
    have hc : (m-n)*v=(2*u)*v := by linear_combination hu
    have hd := mul_right_cancel₀ (ne_of_gt hv) hc
    omega
  · rintro ⟨u,hu⟩
    have hd : 2 ∣ n-o := by omega
    obtain ⟨r,hr⟩ := hd
    apply hb
    exact ⟨u+r,by linear_combination hu + v*hr⟩

theorem rowPrecision (a o v b E U B D R : ℚ) (hv : 0 < v)
    (hb : 0 < b) (he : 4*v < E) (hu : U*v=b*E)
    (hd : D=o*E) (hl : E=4*v+a) (hao : 2 < o*a) :
    4*(o*v+b)-B-D < U-B-o*a ∧ R-U+(U-B-o*a) < R-B-2 := by
  have h : 4*b < U := by
    apply lt_of_mul_lt_mul_right _ (le_of_lt hv)
    have hh := mul_lt_mul_of_pos_left he hb
    linarith
  constructor
  · nlinarith
  · linarith

#print axioms spacedProduct
#print axioms spacedInverse
#print axioms lowerShifts
#print axioms isolated
#print axioms support
#print axioms rowPrecision

end FirstDeviation
