import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Triple

-- G197d. Eliminate the end of a negative definite branch.
theorem square (s x y : ℚ) :
    (1-s)*(s*x^2 - (x-y)^2) = s*y^2 - ((1-s)*x-y)^2 := by
  ring

theorem propagate (p u b s : ℚ) (hu : u < b) (hs : s < 1)
    (sl : p-u ≤ (b-u)*s) :
    p < b ∧ (p-u)*(1-s) ≤ (b-p)*s := by
  constructor
  · nlinarith [mul_pos (sub_pos.mpr hu) (sub_pos.mpr hs)]
  · linarith

-- G198b. Pole orders are signed integers.
theorem new_pole (a b : ℤ) :
    (1 ≤ a ∧ 1 ≤ b → 1 ≤ a+b-1) ∧ (1 ≤ a+b-1 → 1 ≤ a ∨ 1 ≤ b) := by
  constructor
  · rintro ⟨ha,hb⟩
    linarith
  · intro h
    by_cases h1 : 1 ≤ a
    · exact Or.inl h1
    · exact Or.inr (by linarith)

-- G198c. a = parent weight, y = first vertex weight, t = total cost.
-- At forks list two children and the nonnegative cost of all other children.
inductive Tail : ℤ → ℤ → ℤ → Prop where
  | leaf (a y : ℤ) (hy : 0 < y) (h : 2*y ≤ a) : Tail a y (a-y)
  | link (a y c t : ℤ) (ha : 0 < a) (h : 2*y ≤ a+c)
      (child : Tail y c t) : Tail a y (a-y+t)
  | fork (a y b c t u v : ℤ) (ha : 0 < a)
      (left : Tail y b t) (right : Tail y c u) (rest : 0 ≤ v) :
      Tail a y (a-y+t+u+v)

theorem tail_cost {a y t : ℤ} (T : Tail a y t) :
    a ≤ 2*t ∧ (a ≤ t ∨ y < a) := by
  induction T with
  | leaf a y hy h =>
    exact ⟨by linarith, Or.inr (by linarith)⟩
  | link a y c t ha h child ih =>
    rcases ih with ⟨ht, ht' | hc⟩
    · exact ⟨by linarith, Or.inl (by linarith)⟩
    · exact ⟨by linarith, Or.inr (by linarith)⟩
  | fork a y b c t u v ha left right rest il ir =>
    exact ⟨by linarith [il.1,ir.1], Or.inl (by linarith [il.1,ir.1])⟩

-- G198d. The strict self-intersection is integral even if the projection is not.
theorem contact (a : ℤ) (q : ℚ) (adj : -1 ≤ (a:ℚ) + q)
    (eff : q < 0 → a < 0) : 0 ≤ q := by
  by_contra bad
  have hq : q < 0 := lt_of_not_ge bad
  have hi : a ≤ -1 := by linarith [eff hq]
  have hr : (a:ℚ) ≤ -1 := by exact_mod_cast hi
  linarith

-- G198e. Core degree >= 3 leaves a strict local degree excess.
theorem fork_gap (degree core order poles plus : ℚ)
    (h : 3 ≤ core) (hd : core ≤ degree)
    (tails : 2*plus ≤ degree-core)
    (ord : order = degree-2 + poles-plus) : poles < order := by
  linarith

theorem fork_cost (mu d : ℤ) (hm : 2 ≤ mu) (hd : 3 ≤ d) :
    d-2 ≤ (mu-1)*(d-2) := by
  nlinarith [mul_nonneg (show 0 ≤ mu-2 by linarith) (show 0 ≤ d-2 by linarith)]

theorem bound (s g n k K W : ℤ)
    (inner : K = s*g+n-k-s+1) (euler : 2*s-2*s*g-n = -(W+k-2))
    (cost : k-2 ≤ W) : n ≤ 2*K+2 := by
  linarith

end Triple

#print axioms Triple.square
#print axioms Triple.propagate
#print axioms Triple.new_pole
#print axioms Triple.tail_cost
#print axioms Triple.contact
#print axioms Triple.fork_gap
#print axioms Triple.fork_cost
#print axioms Triple.bound
