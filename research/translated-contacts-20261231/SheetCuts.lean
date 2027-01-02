import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

open Finset
namespace SheetCuts
abbrev Bit := ZMod 2

theorem oddRow {V E : Type*} [Nonempty E]
    (T : (E → Bit) → V → Bit) (inj : Function.Injective T) (hz : T 0=0) :
    ∃ v, T (fun _ => 1) v ≠ 0 := by
  by_contra h
  have he : T (fun _ => 1) = T 0 := by
    rw [hz]
    funext v
    exact by_contradiction (fun hv => h ⟨v,hv⟩)
  obtain ⟨e⟩ := ‹Nonempty E›
  have hc := congrFun (inj he) e
  exact one_ne_zero hc

theorem singleStep (U V : Prop) [Decidable U] [Decidable V]
    (disj : ¬ (U ∧ V)) :
    (if V then (1:Bit) else 0) - (if U then 1 else 0) =
      if (U ∨ V) then 1 else 0 := by
  by_cases hu : U <;> by_cases hv : V
  · exact (disj ⟨hu,hv⟩).elim
  · simp [hu,hv]
  · simp [hu,hv]
  · simp [hu,hv]

theorem completeFlip (U V : Prop) [Decidable U] [Decidable V]
    (disj : ¬ (U ∧ V)) (cover : U ∨ V) :
    (if V then (1:Bit) else 0) - (if U then 1 else 0) = 1 := by
  rw [singleStep U V disj]
  simp [cover]

theorem partialFlip {S : Type*} [DecidableEq S] (U V : S → Prop)
    [DecidablePred U] [DecidablePred V] (e p : S)
    (disj : ¬(U p ∧ V p)) (cover : U p ∨ V p ↔ p ≠ e) :
    (if V p then (1:Bit) else 0) - (if U p then 1 else 0) =
      if p ≠ e then 1 else 0 := by
  rw [singleStep (U p) (V p) disj]
  simp only [cover]

theorem closedWalk (n : ℕ) (c m : ℕ → Bit)
    (h : ∀ i<n, c (i+1)-c i=m i)
    (he : c n=c 0) : ∑ i ∈ range n, m i=0 := by
  calc
    ∑ i ∈ range n, m i = ∑ i ∈ range n, (c (i+1)-c i) := by
      apply sum_congr rfl
      intro i hi
      exact (h i (mem_range.mp hi)).symm
    _ = 0 := by rw [sum_range_sub,he,sub_self]

theorem oddWalkImpossible (n : ℕ) (c : ℕ → Bit)
    (h : ∀ i<n, c (i+1)-c i=1) (he : c n=c 0) (hn : (n:Bit)≠0) : False := by
  have ht := closedWalk n c (fun _ => 1) h he
  simp at ht
  exact hn ht

section
variable {V E : Type*} [Fintype V] [Fintype E]
    [DecidableEq V] [DecidableEq E]
variable (u v : E → V) (f : E → Bit)

def divAt (x : V) : Bit :=
  ∑ e : E, ((if u e=x then (1:Bit) else 0) -
              (if v e=x then 1 else 0)) * f e

omit [DecidableEq E] in
theorem testPotential (p : V → Bit) :
    ∑ x : V, p x*divAt u v f x = ∑ e : E, (p (u e)-p (v e))*f e := by
  simp only [divAt, Finset.mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro e _
  simp [mul_sub,sub_mul,Finset.sum_sub_distrib,ite_mul,mul_ite]

theorem cut (e : E) (p : V → Bit)
    (hc : ∀ e', p (u e')-p (v e') = if e'=e then 1 else 0)
    (h : ∀ x, divAt u v f x=0) : f e=0 := by
  have ht := testPotential u v f p
  simp [h,hc] at ht
  exact ht.symm

theorem forest (hc : ∀ e : E, ∃ p : V → Bit,
      ∀ e', p (u e')-p (v e') = if e'=e then 1 else 0)
    (h : ∀ x, divAt u v f x=0) : f=0 := by
  funext e
  obtain ⟨p,hp⟩ := hc e
  exact cut u v f e p hp h
end

theorem fixedSheet {S G : Type*} (op : G → S → S)
    (tr : ∀ x y, ∃ g, op g x = y) (x : S) (fix : ∀ g, op g x=x) :
    ∀ y, y=x := by
  intro y
  obtain ⟨g,hg⟩ := tr x y
  exact hg.symm.trans (fix g)

#print axioms oddRow
#print axioms singleStep
#print axioms completeFlip
#print axioms partialFlip
#print axioms closedWalk
#print axioms oddWalkImpossible
#print axioms testPotential
#print axioms cut
#print axioms forest
#print axioms fixedSheet

end SheetCuts
