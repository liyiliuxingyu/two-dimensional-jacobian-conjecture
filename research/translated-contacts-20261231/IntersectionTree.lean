import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace IntersectionTree
variable {r : ℝ}

theorem iterate (x y z : ℝ) (h : z=(r^2-2)*y-x)
    (hh : 2<r) (hxy : x≤y) (hy : 0<y) :
    y<z ∧ (r^2-3)*y≤z := by
  have hq : 4<r^2 := by nlinarith
  have hp := mul_pos (sub_pos.mpr hq) hy
  constructor <;> linarith

theorem exponential (w : ℕ → ℝ) (hh : 2<r)
    (hz : w 0=0) (ho : w 1=r)
    (rec : ∀ n, w (n+2)=(r^2-2)*w (n+1)-w n) (n : ℕ) :
    w n < w (n+1) ∧ 0<w (n+1) ∧ r*(r^2-3)^n≤w (n+1) := by
  induction n with
  | zero => simp only [zero_add,hz,ho,pow_zero,mul_one]; exact ⟨by linarith,by linarith,le_rfl⟩
  | succ n ih =>
    obtain ⟨lt, hp, he⟩ := ih
    obtain ⟨hl, hu⟩ := iterate _ _ _ (rec n) hh lt.le hp
    refine ⟨hl, hp.trans hl, ?_⟩
    rw [pow_succ,← mul_assoc,mul_comm _ (r^2-3)]
    exact (mul_le_mul_of_nonneg_left he (show 0≤r^2-3 by nlinarith)).trans hu

theorem transfer (x y : ℝ) :
    -r*((1-r^2)*x+r*y)+(-r*x+y) = (2-r^2)*(-r*x+y)-y := by ring

section
variable {V E : Type*} [Fintype V] [DecidableEq V] [Fintype E]
    (u v : E → V)
def degree (i : V) : ℕ :=
  ∑ e : E, ((if u e=i then 1 else 0) + (if v e=i then 1 else 0))

def point (i : V) (t : ℝ) (j : V) : ℝ := 1+(if j=i then t else 0)

theorem vertices (i : V) (t : ℝ) :
    ∑ j : V, (point i t j)^2=(Fintype.card V : ℝ)+(2*t+t^2) := by
  have hh : ∀ j, (point i t j)^2 = 1+if j=i then 2*t+t^2 else 0 := by
    intro j
    unfold point
    split <;> ring
  simp [hh,sum_add_distrib]

omit [Fintype V] in
theorem edges (hne : ∀ e, u e ≠ v e) (i : V) (t : ℝ) :
    ∑ e : E, point i t (u e)*point i t (v e) =
    (Fintype.card E : ℝ)+t*degree u v i := by
  have hh : ∀ e : E, point i t (u e)*point i t (v e) =
      1+t*((if u e=i then 1 else 0)+(if v e=i then 1 else 0)) := by
    intro e
    unfold point
    split_ifs with hu hv
    · exact (hne e (hu.trans hv.symm)).elim
    all_goals ring
  simp only [hh,sum_add_distrib,degree,Nat.cast_sum,Nat.cast_add, Nat.cast_ite,
    Nat.cast_one,Nat.cast_zero, mul_add,mul_sum,sum_const,card_univ,nsmul_eq_mul,mul_one]

theorem twoRegular (hne : ∀ e, u e ≠ v e)
    (h : ∀ f : V → ℝ, (∑ e : E, f (u e)*f (v e))≤∑ j : V, (f j)^2)
    (hc : Fintype.card V≤Fintype.card E) (i : V) : degree u v i=2 := by
  have hb : ∀ t : ℝ, (Fintype.card E : ℝ)+t*degree u v i≤
      Fintype.card V+(2*t+t^2) := by
    intro t
    rw [← vertices i,← edges u v hne i]
    exact h _
  have h1 := hb (1/2)
  have h2 := hb (-1/2)
  have h0 : (Fintype.card V:ℝ)≤Fintype.card E := by exact_mod_cast hc
  have ha : (1:ℝ)<degree u v i := by linarith
  have he : (degree u v i:ℝ)<3 := by linarith
  have hc1 : 1<degree u v i := by exact_mod_cast ha
  have hc2 : degree u v i<3 := by exact_mod_cast he
  omega

theorem fewerEdges (hne : ∀ e, u e ≠ v e)
    (h : ∀ f : V → ℝ, (∑ e : E, f (u e)*f (v e))≤∑ j : V, (f j)^2)
    (ho : ∃ i, degree u v i % 2 = 1) :
    Fintype.card E < Fintype.card V := by
  by_contra hc
  obtain ⟨i,hi⟩ := ho
  rw [twoRegular u v hne h (by omega)] at hi
  omega
end

theorem signedEdge (a b : ℤ) (h : b=0 ∨ b=1) (hb : a=b ∨ a= -b) :
    a^2=b := by rcases h with rfl|rfl <;> rcases hb with rfl|rfl <;> norm_num

theorem connected (s v e t : ℤ) (hs : 0<s)
    (h : e=v-s) (ht : t=v-e) (hu : t≤1) : s=1 := by omega

#print axioms iterate
#print axioms exponential
#print axioms transfer
#print axioms vertices
#print axioms edges
#print axioms twoRegular
#print axioms fewerEdges
#print axioms signedEdge
#print axioms connected

end IntersectionTree
