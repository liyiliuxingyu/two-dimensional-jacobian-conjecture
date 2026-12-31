import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace AllGroups

theorem groupWeight (b L p n f d x : ℚ) (hb : 0<b) (hn : 0<n)
    (hp : 0<p) (h : b*x+(b*L/(p*n))*(p*f*d)=0) : x= -L*f*d/n := by
  field_simp at h ⊢
  nlinarith

theorem groupSum {ι : Type} (I : Finset ι) (a f d : ι → ℚ)
    (L n : ℚ) :
    (∑ i ∈ I, a i * (-L*f i*d i/n)) = -L/n * (∑ i ∈ I, a i*f i*d i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem groupSquare (m n : ℚ) (hn : 0<n) :
    n^2*(-m/n)= -(n*m) := by
  field_simp

theorem effectiveCost (v P k M s m : ℚ)
    (hk : 0<k) (hM : 0<M) (hs : 0<s) (hm : 0<m)
    (h : M=m*(P*M-v*s)) :
    (v-P)/(k*M)-(1/(k*s)-1/(k*M))*P= -1/(k*m*s) := by
  field_simp
  nlinarith

theorem minRepresentative (m m' s : ℤ) (hm : 0≤m) (hm' : 0≤m')
    (hs : m<s) (heq : m' ≡ m [ZMOD s]) : m≤m' := by
  by_contra! h
  have hx : m'%s=m%s := heq
  rw [Int.emod_eq_of_lt hm' (lt_trans h hs), Int.emod_eq_of_lt hm hs] at hx
  exact (ne_of_lt h) hx

theorem sumLower {ι : Type} (I : Finset ι) (n u : ι → ℤ) (k s m : ℤ)
    (hm : 0≤m) (hs : m<s) (hn : ∀ i ∈ I, 0≤n i) (hu : ∀ i ∈ I, 0≤u i)
    (heq : ∀ i ∈ I, u i ≡ m [ZMOD s]) (h : ∑ i ∈ I, n i=k*s) :
    k*m*s ≤ ∑ i ∈ I, n i*u i := by
  calc
    k*m*s = (∑ i ∈ I, n i)*m := by rw [h]; ring
    _ = ∑ i ∈ I, n i*m := Finset.sum_mul I n m
    _ ≤ ∑ i ∈ I, n i*u i := by
      apply Finset.sum_le_sum
      intro i hi
      exact mul_le_mul_of_nonneg_left
        (minRepresentative m (u i) s hm (hu i hi) hs (heq i hi)) (hn i hi)

theorem clash (k s m H : ℚ) (hk : 0<k) (hs : 0<s) (hm : 0<m)
    (hl : k*m*s ≤ H) (hu : -H < -1/(k*m*s)*H^2) : False := by
  have h₀ := mul_pos (mul_pos hk hm) hs
  have hn := mul_le_mul_of_nonneg_right hl (le_trans h₀.le hl)
  field_simp at hu
  nlinarith

#print axioms groupWeight
#print axioms groupSum
#print axioms groupSquare
#print axioms effectiveCost
#print axioms minRepresentative
#print axioms sumLower
#print axioms clash

end AllGroups
