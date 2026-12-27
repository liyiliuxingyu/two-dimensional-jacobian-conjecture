import Mathlib.Topology.MetricSpace.Contracting
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- The interval bounds and the link from derivative to Lipschitz bound
   remain separate inputs. No properties of numerical seeds are assumed here. -/
namespace JCContact
open Metric
open scoped NNReal

theorem uniqueRoot {E : Type*} [NormedAddCommGroup E] [CompleteSpace E]
    (f Y : E → E) (b p : E) (r : ℝ) (hr : 0 < r)
    (hinj : Function.Injective Y) (hz : Y 0 = 0)
    (hmove : dist (p - Y (f p - b)) p ≤ r / 4)
    (hlip : ∀ x ∈ closedBall p r, ∀ y ∈ closedBall p r,
      dist (x - Y (f x - b)) (y - Y (f y - b)) ≤ dist x y / 8) :
    ∃! x : E, x ∈ closedBall p r ∧ f x = b := by
  let T := fun x => x - Y (f x - b)
  let S := closedBall p r
  have hp : p ∈ S := mem_closedBall_self hr.le
  have hmap : Set.MapsTo T S S := by
    intro x hx
    apply mem_closedBall.mpr
    have hxp := mem_closedBall.mp hx
    have h := dist_triangle (T x) (T p) p
    have h1 : dist (T x) (T p) ≤ dist x p / 8 := hlip x hx p hp
    have h2 : dist (T p) p ≤ r / 4 := hmove
    linarith
  let G : S → S := fun x => ⟨T x, hmap x.property⟩
  have hg : ContractingWith (1/8 : ℝ≥0) G := by
    refine ⟨by norm_num, LipschitzWith.of_dist_le_mul ?_⟩
    intro x y
    change dist (T x) (T y) ≤ _ * dist (x : E) (y : E)
    have h : dist (T x) (T y) ≤ dist (x : E) (y : E) / 8 :=
      hlip x x.property y y.property
    norm_num
    linarith
  let : Nonempty S := ⟨⟨p,hp⟩⟩
  let : CompleteSpace S := isClosed_closedBall.isComplete.completeSpace_coe
  let u := ContractingWith.fixedPoint G hg
  have hu : G u = u := hg.fixedPoint_isFixedPt
  refine ⟨u, ⟨u.property, ?_⟩, ?_⟩
  · have h : (u : E) - Y (f u - b) = (u : E) := congrArg Subtype.val hu
    have hy : Y (f u - b) = 0 := sub_eq_self.mp h
    exact sub_eq_zero.mp (hinj (hy.trans hz.symm))
  · rintro x ⟨hx, he⟩
    have hx' : G ⟨x, hx⟩ = ⟨x, hx⟩ := by
      apply Subtype.ext
      change x - Y (f x - b) = x
      simp [he, hz]
    exact congrArg Subtype.val (hg.fixedPoint_unique' hx' hu)

#print axioms uniqueRoot
end JCContact
