import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Field.Basic
import Mathlib.Data.Set.Finite.Basic
import Mathlib.Data.Nat.Cast.Field
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Finset

namespace CollisionWeights

variable {K : Type*} [Field K] {I J T : Type*}

def mono (x : I → K) (l : List I) : K := (l.map x).prod

def weight (w : I → ℤ) (l : List I) : ℤ := (l.map w).sum

theorem scaled (x : I → K) (w : I → ℤ) (t : K) (ht : t≠0) (l : List I) :
    mono (fun i => x i * t^(w i)) l = mono x l * t ^ (weight w l) := by
  induction l with
  | nil => simp [mono,weight]
  | cons i l ih =>
    change x i * t ^ w i * mono (fun j => x j * t^(w j)) l =
        x i * mono x l * t^(w i + weight w l)
    rw [ih,zpow_add₀ ht]
    ring

def valid (live : T → Finset J) (M : J → List I) (a : J → K) (x : I → K) : Prop :=
  (∀ i, x i≠0) ∧ (∀ k, ∑ j ∈ live k, a j * mono x (M j)=0)

theorem scaleValid (live : T → Finset J) (M : J → List I) (a : J → K)
    (x : I → K) (h : valid live M a x) (w : I → ℤ)
    (hw : ∀ k, ∃ b, ∀ j ∈ live k, weight w (M j)=b)
    (t : K) (ht : t≠0) :
    valid live M a (fun i => x i * t^(w i)) := by
  constructor
  · intro i
    exact mul_ne_zero (h.1 i) (zpow_ne_zero _ ht)
  intro k
  obtain ⟨b,hb⟩ := hw k
  calc
    _ = ∑ j ∈ live k, (a j * mono x (M j)) * t^b := by
      apply sum_congr rfl
      intro j hj
      rw [scaled x w t ht, hb j hj, mul_assoc]
    _ = 0 := by rw [← sum_mul,h.2 k,zero_mul]

variable [CharZero K]

theorem distinct (d : ℤ) (hd : d≠0) :
    Function.Injective (fun n : ℕ => ((n+1 : ℕ) : K)^d) := by
  intro i j h
  have ht : (((i+1 : ℕ) : K))^d.natAbs=(((j+1 : ℕ) : K))^d.natAbs := by
    cases d with
    | ofNat n =>
      change (((i+1 : ℕ) : K))^((n : ℕ) : ℤ)=
        (((j+1 : ℕ) : K))^((n : ℕ) : ℤ) at h
      rw [zpow_natCast,zpow_natCast] at h
      exact h
    | negSucc n =>
      change (((i+1 : ℕ) : K))^(-(↑(n+1) : ℤ))=
        (((j+1 : ℕ) : K))^(-(↑(n+1) : ℤ)) at h
      rw [zpow_neg,zpow_neg,zpow_natCast,zpow_natCast,inv_inj] at h
      exact h
  rw [← Nat.cast_pow, ← Nat.cast_pow] at ht
  exact Nat.succ.inj (Nat.pow_left_injective (Int.natAbs_ne_zero.mpr hd)
    (Nat.cast_injective ht))

theorem rigid (live : T → Finset J) (M : J → List I) (a : J → K)
    (x : I → K) (h : valid live M a x)
    (hfin : {y | valid live M a y}.Finite)
    (w : I → ℤ) (hw : ∀ k, ∃ b, ∀ j ∈ live k, weight w (M j)=b) : ∀ i, w i=0 := by
  intro i
  by_contra hi
  let f : ℕ → I → K := fun n j => x j * ((n+1:ℕ):K) ^ w j
  have hinj : Function.Injective f := by
    intro n m he
    exact distinct (w i) hi (mul_left_cancel₀ (h.1 i) (congrFun he i))
  have hsub : Set.range f ⊆ {y | valid live M a y} := by
    rintro _ ⟨n,rfl⟩
    exact scaleValid live M a x h w hw _ (Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _))
  exact (hfin.subset hsub).not_infinite (Set.infinite_range_of_injective hinj)

#print axioms scaled
#print axioms scaleValid
#print axioms distinct
#print axioms rigid

end CollisionWeights
