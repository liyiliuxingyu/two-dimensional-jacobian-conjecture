import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace JointLoss

open Finset

theorem pairSecant (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a+b ≤ 1/2) :
    2*(2*(a*b/(1-(a+b)))) ≤ 2*a*b*(1+4*a)+2*b*a*(1+4*b) := by
  have he : 0 < 1-(a+b) := by linarith
  have hi : 1/(1-(a+b)) ≤ 1+2*(a+b) := by
    rw [div_le_iff₀ he]
    nlinarith
  have hm := mul_le_mul_of_nonneg_left hi (show 0 ≤ 4*a*b by positivity)
  rw [←mul_div_assoc,mul_one] at hm
  rw [←mul_div_assoc,←mul_div_assoc,show 2*(2*(a*b)) = 4*a*b by ring]
  linarith

theorem lossRow (a b t : ℝ) (ha : 0 ≤ a) (ht : 0 ≤ t) (hs : t+b ≤ 1/2) :
    7/2*(t+a)*a + 2*a*(b-a)*(1+4*a) ≤ (249/128+3/2*t)*a := by
  have hp : 7/2*(t+a)+2*(b-a)*(1+4*a) ≤ 249/128+3/2*t := by
    nlinarith [sq_nonneg (a-11/32),
      mul_le_mul_of_nonneg_left (show b ≤ 1/2 by linarith) ha]
  linarith [mul_le_mul_of_nonneg_right hp ha]

theorem sumBound (b t : ℝ) (ht : 0 ≤ t) (hs : t+b ≤ 1/2) :
    (249/128+3/2*t)*b ≤ 249/256 := by
  nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ 249/128+3/2*t by positivity)]

variable {ι : Type*} [DecidableEq ι]

noncomputable def off (s : Finset ι) (g : ι → ι → ℝ) :=
  ∑ i ∈ s, ∑ j ∈ s.erase i, g i j

theorem offSwap (s : Finset ι) (g : ι → ι → ℝ) :
    off s (fun i j => g j i) = off s g := by
  have he (f : ι → ι → ℝ) :
      off s f = ∑ i ∈ s, ∑ j ∈ s, if i=j then 0 else f i j := by
    unfold off
    refine sum_congr rfl fun i hi => ?_
    rw [←sum_erase s (a:=i) (by simp)]
    refine sum_congr rfl fun j hj => ?_
    exact (ite_eq_right (mem_erase.mp hj).1.symm).symm
  rw [he,he g,sum_comm]
  refine sum_congr rfl (fun i _ => sum_congr rfl (fun j _ => ?_))
  simp [eq_comm]

theorem offBound (s : Finset ι) (f g : ι → ι → ℝ)
    (h : ∀ i ∈ s, ∀ j ∈ s.erase i, 2*f i j ≤ g i j+g j i) :
    off s f ≤ off s g := by
  have he : 2*off s f ≤ off s g + off s (fun i j => g j i) := by
    unfold off
    rw [mul_sum,←sum_add_distrib]
    refine sum_le_sum fun i hi => ?_
    rw [mul_sum,←sum_add_distrib]
    exact sum_le_sum (h i hi)
  rw [offSwap s g] at he
  linarith

theorem joint (s : Finset ι) (a : ι → ℝ) (t : ℝ)
    (h : ∀ i ∈ s, 0 ≤ a i) (ht : 0 ≤ t) (hs : t+∑ i ∈ s, a i ≤ 1/2) :
    (∑ i ∈ s, 7/2*(t+a i)*a i)+
        off s (fun i j => 2*(a i*a j/(1-(a i+a j)))) ≤ 249/256 := by
  let b := ∑ i ∈ s, a i
  let g := fun i j => 2*a i*a j*(1+4*a i)
  have hp : off s (fun i j => 2*(a i*a j/(1-(a i+a j)))) ≤ off s g := by
    refine offBound _ _ _ fun i hi j hj => ?_
    have hb := single_le_sum (f:=a) (fun k hk => h k (mem_erase.mp hk).2) hj
    rw [sum_erase_eq_sub hi] at hb
    exact pairSecant _ _ (h i hi) (h j (mem_erase.mp hj).2) (by linarith)
  refine le_trans (add_le_add le_rfl hp) (le_trans ?_ (sumBound _ _ ht hs))
  unfold off
  rw [←sum_add_distrib,mul_sum]
  refine sum_le_sum fun i hi => ?_
  dsimp [g]
  rw [←sum_mul,←mul_sum,sum_erase_eq_sub hi]
  exact lossRow _ b t (h i hi) ht hs

theorem closure (L C J Q : ℝ) (hl : 0 < L)
    (hc : 0 ≤ C) (hj : 0 ≤ J) (he : C+J ≤ 249/256*L)
    (hq : 0 ≤ Q) (hq1 : Q ≤ 8/27*L) :
    0 < 7/256*L ∧ 7/256*L ≤ L-C-J+Q ∧ L-C-J+Q ≤ 4/3*L := by
  constructor
  · positivity
  constructor <;> linarith

#print axioms pairSecant
#print axioms lossRow
#print axioms sumBound
#print axioms offSwap
#print axioms offBound
#print axioms joint
#print axioms closure

end JointLoss
