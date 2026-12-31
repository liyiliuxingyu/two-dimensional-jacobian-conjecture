import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Group.Commute.Basic
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Tactic.LinearCombination

namespace CableCenters
section
variable {G : Type*} [Group G]

theorem adjust (t g x : G) (ht : t*x*t⁻¹=g*x*g⁻¹) :
    Commute (g⁻¹*t) x := by
  change g⁻¹*t*x=x*(g⁻¹*t)
  have hh := congrArg (fun a => g⁻¹*a*t) ht
  simpa [mul_assoc] using hh

theorem centralDifference (H : Subgroup G) (u v : G)
    (hu : ∀ x∈H, Commute u x)
    (hv : ∀ x∈H, Commute v x)
    (h : u*v⁻¹ ∈ H)
    (triv : ∀ d∈H, (∀ x∈H, Commute d x) → d=1) : u=v := by
  apply mul_inv_eq_one.mp
  apply triv _ h
  intro x hx
  exact (hu x hx).mul_left (hv x hx).inv_left

theorem conjugateCentral (H : Subgroup G) (u t : G)
    (hu : ∀ x∈H, Commute u x)
    (ht : ∀ x∈H, t⁻¹*x*t∈H) :
    ∀ x∈H, Commute (t*u*t⁻¹) x := by
  intro x hx
  have h := hu _ (ht x hx)
  have hh := congrArg (fun a => t*a*t⁻¹) h.eq
  change t*u*t⁻¹*x=x*(t*u*t⁻¹)
  simpa [mul_assoc] using hh
end

theorem slopes (p q d : ℤ) (hp : 2 ≤ p)
    (hc : IsCoprime p q) : p*d≠q := by
  rintro rfl
  obtain ⟨a,b,h⟩ := hc
  have ht : (a+b*d)*p=1 := by
    linear_combination h
  rcases lt_or_ge (a+b*d) 1 with hn|hn
  · have := mul_nonpos_of_nonpos_of_nonneg (show a+b*d≤0 by omega) (show 0≤p by omega)
    omega
  · have := mul_le_mul_of_nonneg_right hn (show 0≤p by omega)
    linarith

theorem disjoint (p q d i j : ℤ) (hp : p*d≠q)
    (hi : i=p*j) (hj : d*i=q*j) : i=0 ∧ j=0 := by
  have eq : (p*d-q)*j=0 := by rw [hi] at hj; linear_combination hj
  have ze := (mul_eq_zero.mp eq).resolve_left (sub_ne_zero.mpr hp)
  simp [ze] at hi
  exact ⟨hi,ze⟩

theorem firstCable (a b : ℤ) (ha : 1<a) (hb : 1<b) (x : ℤ) :
    a*x≠1 ∧ b*x≠1 := by
  have h : ∀ d:ℤ, 1<d → d*x≠1 := by
    intro d hd
    rcases lt_or_ge x 1 with h|h
    · have := mul_nonpos_of_nonneg_of_nonpos (show 0≤d by omega) (show x≤0 by omega)
      omega
    · have := mul_le_mul_of_nonneg_left h (show 0≤d by omega)
      linarith
  exact ⟨h a ha,h b hb⟩

#print axioms adjust
#print axioms centralDifference
#print axioms conjugateCentral
#print axioms slopes
#print axioms disjoint
#print axioms firstCable

end CableCenters
