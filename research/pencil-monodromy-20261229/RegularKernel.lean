import Mathlib.GroupTheory.Index
import Mathlib.GroupTheory.GroupAction.Basic
import Mathlib.Tactic.Linarith

namespace RegularKernel

variable {B : Type*} [Group B]

def fixed (τ : B ≃* B) : Subgroup B where
  carrier := {g | τ g = g}
  one_mem' := map_one τ
  mul_mem' := by
    intro a b ha hb
    change τ a=a at ha
    change τ b=b at hb
    change τ (a*b)=a*b
    rw [map_mul,ha,hb]
  inv_mem' := by
    intro a ha
    change τ a=a at ha
    change τ (a⁻¹)=a⁻¹
    rw [map_inv,ha]

theorem at_half [Finite B] (H : Subgroup B) (proper : H ≠ ⊤)
    (many : Nat.card B ≤ 2 * Nat.card H) : H.index = 2 := by
  have pos : 0 < Nat.card H := Nat.card_pos
  have idx : 0 < H.index := Subgroup.index_pos
  have ne : H.index ≠ 1 := fun h => proper (Subgroup.index_eq_one.mp h)
  rw [← H.index_mul_card] at many
  have le : H.index ≤ 2 := le_of_mul_le_mul_right many pos
  omega

theorem squares [Finite B] (τ : B ≃* B) (move : ∃ b, τ b ≠ b)
    (many : Nat.card B ≤ 2 * Nat.card (fixed τ)) :
    ∀ b, τ (b^2) = b^2 := by
  obtain ⟨b,hb⟩ := move
  have proper : fixed τ ≠ ⊤ := by
    intro h
    have m : b ∈ fixed τ := by rw [h]; trivial
    exact hb m
  exact fun b => Subgroup.sq_mem_of_index_two (at_half _ proper many) b

variable {G Q X : Type*} [Group G] [Group Q] [MulAction G X]

theorem transitive_kernel (φ : G →* Q) (x : X)
    (orbit : ∀ y : X, ∃ g : G, g • x = y)
    (full : ∀ g : G, ∃ h : G, h • x = x ∧ φ h = φ g) :
    ∀ y : X, ∃ k : G, k ∈ φ.ker ∧ k • x = y := by
  intro y
  obtain ⟨g,hg⟩ := orbit y
  obtain ⟨h,fix,same⟩ := full g
  refine ⟨g*h⁻¹,?_,?_⟩
  · rw [MonoidHom.mem_ker,map_mul,map_inv,same,mul_inv_cancel]
  · have h' : h⁻¹ • x = x := by
      calc
        h⁻¹ • x = h⁻¹ • (h • x) := by rw [fix]
        _ = x := inv_smul_smul h x
    rw [mul_smul,h',hg]

#print axioms at_half
#print axioms squares
#print axioms transitive_kernel

end RegularKernel
