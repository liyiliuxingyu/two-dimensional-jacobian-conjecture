import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CentralBounds

noncomputable def v (t : ℝ) : ℝ := 1/(1-t)
noncomputable def w (a b c : ℝ) : ℝ :=
  (v (a+b)+v (a+c)+v (b+c)-1)/(1-(a+b+c))

theorem vBound (t s : ℝ) (ht : 0 ≤ t) (hs : t ≤ s) (h : s ≤ 1/2) :
    1 ≤ v t ∧ (1-s)*(v t-1) ≤ t := by
  have h1 : 0 < 1-t := by linarith
  unfold v
  constructor
  · rw [le_div_iff₀ h1]
    linarith
  · field_simp
    nlinarith

theorem wBound (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : a+b+c ≤ 1/2) :
    2 ≤ w a b c ∧ w a b c*(1-(a+b+c))^2 ≤ 2 := by
  have h1 := vBound (a+b) (a+b+c) (by linarith) (by linarith) h
  have h2 := vBound (a+c) (a+b+c) (by linarith) (by linarith) h
  have h3 := vBound (b+c) (a+b+c) (by linarith) (by linarith) h
  have hn : 0 < 1-(a+b+c) := by linarith
  unfold w
  constructor
  · rw [le_div_iff₀ hn]
    linarith [h1.1,h2.1,h3.1]
  · rw [pow_two,←mul_assoc,div_mul_cancel₀ _ hn.ne']
    linarith [h1.2,h2.2,h3.2]

theorem wTotal (a b c s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : a+b+c ≤ s) (hs : s ≤ 1/2) :
    2 ≤ w a b c ∧ w a b c*(1-s)^2 ≤ 2 ∧ w a b c ≤ 8 := by
  obtain ⟨h1,h2⟩ := wBound a b c ha hb hc (h.trans hs)
  have h3 := mul_le_mul_of_nonneg_left
    (show (1-s)^2 ≤ (1-(a+b+c))^2 by nlinarith) (show 0 ≤ w a b c by linarith)
  refine ⟨h1,h3.trans h2,?_⟩
  have h4 : 1/4 ≤ (1-s)^2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_left h4 (show 0 ≤ w a b c by linarith)]

theorem pairError (t u s : ℝ) (ht : 0 ≤ t) (hu : 0 ≤ u)
    (hs : t+u=s) (h : s ≤ 1/2) :
    0 ≤ 1-(1-s)*v t*v u ∧ 1-(1-s)*v t*v u ≤ 4*s^2/9 := by
  have h1 : 0 < 1-t := by linarith
  have h2 : 0 < 1-u := by linarith
  have h3 : 4*t*u ≤ s^2 := by nlinarith [sq_nonneg (t-u)]
  have h4 : s^2*(4*(1-s)+s^2) ≥ (9/4)*s^2 := by
    have hh : 9/4 ≤ 4*(1-s)+s^2 := by nlinarith
    linarith [mul_le_mul_of_nonneg_left hh (sq_nonneg s)]
  have h5 : 4*t*u*(9/4-s^2) ≤ s^2*(9/4-s^2) :=
    mul_le_mul_of_nonneg_right h3 (by nlinarith)
  have he : 1-(1-s)*v t*v u = t*u/((1-t)*(1-u)) := by
    unfold v
    field_simp
    linear_combination -hs
  rw [he]
  constructor
  · positivity
  · rw [div_le_iff₀ (mul_pos h1 h2)]
    linarith [congrArg (fun x : ℝ => x*s^2) hs]

theorem aggregate (U H s : ℝ) (h : 0 ≤ s) (hs : s ≤ 1/2) (h1 : 8 ≤ U)
    (h2 : U*(1-s)^2 ≤ 8) (h3 : U-8 ≤ H*(1-s))
    (h4 : H*(1-s) ≤ U-8+4*s^2) :
    0 ≤ H ∧ H ≤ 7/2*s*U := by
  have hn : 0 < 1-s := by linarith
  constructor
  · exact nonneg_of_mul_nonneg_left (by linarith : 0 ≤ H*(1-s)) hn
  · apply le_of_mul_le_mul_right _ hn
    have hr : 4*s^2 ≤ s/4*U := by nlinarith
    have ht : (2*s-s^2)+s/4 ≤ 7/2*s*(1-s) := by nlinarith
    linarith [mul_le_mul_of_nonneg_right ht (by linarith : 0 ≤ U)]

noncomputable def wsum (a b c d : ℝ) :=
  w a b c + w a b d + w a c d + w b c d

noncomputable def fourth (a b c d : ℝ) :=
  (1+wsum a b c d)/(1-(a+b+c+d)) -
   3*(v (a+b)*v (c+d)+v (a+c)*v (b+d)+v (a+d)*v (b+c))

theorem fourthBounds (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hs : a+b+c+d ≤ 1/2) :
    0 ≤ fourth a b c d ∧
    fourth a b c d ≤ 7/2*(a+b+c+d)*wsum a b c d := by
  let s := a+b+c+d
  have hh : s ≤ 1/2 := hs
  have h0 : 0 ≤ s := by dsimp [s]; positivity
  obtain ⟨a1,a2,_⟩ := wTotal a b c s ha hb hc (by unfold s;linarith) hh
  obtain ⟨b1,b2,_⟩ := wTotal a b d s ha hb hd (by unfold s;linarith) hh
  obtain ⟨c1,c2,_⟩ := wTotal a c d s ha hc hd (by unfold s;linarith) hh
  obtain ⟨d1,d2,_⟩ := wTotal b c d s hb hc hd (by unfold s;linarith) hh
  obtain ⟨p1,p2⟩ := pairError (a+b) (c+d) s (by positivity) (by positivity)
    (by unfold s;ring) hh
  obtain ⟨q1,q2⟩ := pairError (a+c) (b+d) s (by positivity) (by positivity)
    (by unfold s;ring) hh
  obtain ⟨r1,r2⟩ := pairError (a+d) (b+c) s (by positivity) (by positivity)
    (by unfold s;ring) hh
  refine aggregate (wsum a b c d) (fourth a b c d) s h0 hh ?_ ?_ ?_ ?_
  · unfold wsum
    linarith
  · unfold wsum
    linarith
  all_goals
    unfold fourth
    rw [show a+b+c+d = s from rfl]
    rw [sub_mul,div_mul_cancel₀ _ (show 1-s≠0 by linarith)]
    linarith

theorem pairConvex (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ha1 : a ≤ 1/4) (hb1 : b ≤ 1/4) :
    2*(a*b*v (a+b)) ≤ a*b*v (2*a)+b*a*v (2*b) := by
  have ha2 : 0 < 1-2*a := by linarith
  have hb2 : 0 < 1-2*b := by linarith
  have hab : 0 < 1-(a+b) := by linarith
  have h : 2*v (a+b) ≤ v (2*a)+v (2*b) := by
    unfold v
    field_simp
    nlinarith [sq_nonneg (a-b)]
  linarith [mul_le_mul_of_nonneg_left h (mul_nonneg ha hb)]

theorem pairRow (a t : ℝ) (ha : 0 ≤ a) (ha1 : a ≤ 1/4)
    (ht : t ≤ 1/2) :
    a*(t-a)*v (2*a) ≤ a*t := by
  have h : 0 < 1-2*a := by linarith
  have he : (t-a)*v (2*a) ≤ t := by
    unfold v
    rw [←mul_div_assoc,mul_one,div_le_iff₀ h]
    nlinarith
  linarith [mul_le_mul_of_nonneg_left he ha]

theorem fourRow (t b : ℝ) (ht : 0 ≤ t) (h : t+b ≤ 1/2) :
    7/2*(t+1/4)*b ≤ 63/128 := by
  linarith [mul_le_mul_of_nonneg_left h (show 0 ≤ t+1/4 by positivity),
    sq_nonneg (t-1/8)]

theorem closure (L C J Q : ℝ) (hl : 0 < L)
    (hc : 0 ≤ C) (hc1 : C ≤ 63/128*L)
    (hj : 0 ≤ J) (hj1 : J ≤ 1/2*L)
    (hq : 0 ≤ Q) (hq1 : Q ≤ 8/27*L) :
    0 < L/128 ∧ L/128 ≤ L-C-J+Q ∧ L-C-J+Q ≤ 4/3*L := by
  constructor
  · positivity
  constructor <;> linarith

open Finset

variable {ι : Type*} [DecidableEq ι]

noncomputable def cross (s : Finset ι) (g : ι → ι → ℝ) :=
  ∑ i ∈ s, ∑ j ∈ s, if i = j then 0 else g i j

theorem crossComm (s : Finset ι) (g : ι → ι → ℝ) :
    cross s (fun i j => g j i) = cross s g := by
  unfold cross
  rw [sum_comm]
  refine sum_congr rfl (fun i _ => sum_congr rfl (fun j _ => ?_))
  simp [eq_comm]

theorem crossBound (s : Finset ι) (f g : ι → ι → ℝ)
    (h : ∀ i ∈ s, ∀ j ∈ s, 2*f i j ≤ g i j+g j i) :
    cross s f ≤ cross s g := by
  have he : 2*cross s f ≤ cross s g + cross s (fun i j => g j i) := by
    unfold cross
    rw [mul_sum,←sum_add_distrib]
    refine sum_le_sum fun i hi => ?_
    rw [mul_sum,←sum_add_distrib]
    refine sum_le_sum fun j hj => ?_
    by_cases hn : i = j
    · simp [hn]
    · simpa [hn] using h i hi j hj
  rw [crossComm s g] at he
  linarith

theorem pairSum (s : Finset ι) (a : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ a i ∧ a i ≤ 1/4) (ht : ∑ i ∈ s, a i ≤ 1/2) :
    cross s (fun i j => a i*a j*v (a i+a j))/2 ≤ 1/8 := by
  let t := ∑ i ∈ s, a i
  let g := fun i j => a i*a j * v (2*a i)
  have t0 : 0 ≤ t := sum_nonneg (fun i hi => (h i hi).1)
  have ht1 : t ≤ 1/2 := ht
  have hx := crossBound s (fun i j => a i*a j*v (a i+a j)) g
    (fun i hi j hj => pairConvex _ _ (h i hi).1 (h j hj).1 (h i hi).2 (h j hj).2)
  have hg : cross s g ≤ t*t := by
    unfold cross
    change _ ≤ (∑ i ∈ s, a i)*t
    rw [sum_mul]
    refine sum_le_sum fun i hi => ?_
    rw [← sum_erase s (a:=i) (by simp)]
    calc
      _ = ∑ j ∈ s.erase i, a i*a j*v (2*a i) := by
        refine sum_congr rfl fun j hj => ?_
        rw [ite_eq_right (mem_erase.mp hj).1.symm]
      _ = a i*(t-a i)*v (2*a i) := by
        rw [←sum_mul,←mul_sum,sum_erase_eq_sub hi]
      _ ≤ a i*t := pairRow _ _ (h i hi).1 (h i hi).2 ht
  nlinarith

omit [DecidableEq ι] in
theorem fourthSum (s : Finset ι) (a : ι → ℝ) (t : ℝ) (ht : 0 ≤ t)
    (h : ∀ i ∈ s, 0 ≤ a i ∧ a i ≤ 1/4) (hs : t+∑ i ∈ s, a i ≤ 1/2) :
    ∑ i ∈ s, 7/2*(t+a i)*a i ≤ 63/128 := by
  have h0 := fourRow t _ ht hs
  rw [mul_sum] at h0
  refine le_trans (sum_le_sum (fun i hi => ?_)) h0
  exact mul_le_mul_of_nonneg_right (by linarith [(h i hi).2]) (h i hi).1

omit [DecidableEq ι] in
theorem tripleSum (s : Finset ι) (a : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ a i) (hs : ∑ i ∈ s, a i ≤ 1/2)
    (g : ι → ι → ι → ℝ) (hg : ∀ i ∈ s, ∀ j ∈ s, ∀ k ∈ s,
        g i j k ≤ 8*a i*a j*a k) :
    (∑ i ∈ s, ∑ j ∈ s, ∑ k ∈ s, g i j k)/6 ≤ 1/6 := by
  have ht := sum_nonneg h
  have he : (∑ i ∈ s, a i)^3 ≤ (1/2:ℝ)^3 := pow_le_pow_left₀ ht hs 3
  have hb : (∑ i ∈ s, ∑ j ∈ s, ∑ k ∈ s, g i j k) ≤ 8*(∑ i ∈ s, a i)^3 := by
    rw [pow_succ,pow_two,← mul_assoc,← mul_assoc]
    simp only [mul_sum,sum_mul]
    exact sum_le_sum fun i hi => sum_le_sum fun j hj => sum_le_sum fun k hk =>
      by linarith [hg i hi j hj k hk]
  linarith

#print axioms vBound
#print axioms wBound
#print axioms wTotal
#print axioms pairError
#print axioms aggregate
#print axioms fourthBounds
#print axioms pairConvex
#print axioms pairRow
#print axioms fourRow
#print axioms closure
#print axioms crossComm
#print axioms crossBound
#print axioms pairSum
#print axioms fourthSum
#print axioms tripleSum

end CentralBounds
