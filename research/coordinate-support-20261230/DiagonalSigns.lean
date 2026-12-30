import Mathlib.Algebra.Group.ForwardDiff

namespace DiagonalSigns

open Polynomial

def delta (f : ℤ → ℤ) (k : ℕ) : ℤ → ℤ := (fwdDiff (1:ℤ))^[k] f

theorem start (f : ℤ → ℤ) (x : ℤ) : delta f 0 x = f x := rfl

theorem step (f : ℤ → ℤ) (k : ℕ) (x : ℤ) :
    delta f (k+1) x = delta f k (x+1) - delta f k x := by
  unfold delta
  rw [Function.iterate_succ_apply']
  rfl

theorem reverseCell (f : ℤ → ℤ) (x : ℤ) (i k : ℕ) (hi : k ≤ i) :
    delta f (k+1) (x+↑((i+1)-(k+1))) =
      delta f k (x+↑((i+1)-k)) - delta f k (x+↑(i-k)) := by
  rw [step]
  have a : x + (↑((i+1)-(k+1)) : ℤ) + 1 = x + ↑((i+1)-k) := by omega
  have b : i+1-(k+1) = i-k := by omega
  rw [a,b]

theorem cutoff (p : ℤ[X]) (d : ℕ) (hd : p.natDegree ≤ d) (x : ℤ) :
    delta (fun z => eval z p) (d+1) x = 0 := by
  unfold delta
  rw [Polynomial.fwdDiff_iter_eq_zero_of_degree_lt (P:=p) (n:=d+1) (by omega)]
  rfl

theorem propagate (f : ℤ → ℤ) (x : ℤ) (d : ℕ)
    (hz : ∀ y, delta f (d+1) y = 0)
    (ha : ∀ k ≤ d, 0 ≤ delta f k x) (n : ℕ) :
    ∀ k ≤ d, 0 ≤ delta f k (x+n) := by
  induction n with
  | zero => simpa using ha
  | succ n ih =>
    intro k hk
    have next : 0 ≤ delta f (k+1) (x+n) := by
      by_cases h : k = d
      · rw [h,hz]
      · exact ih (k+1) (by omega)
    rw [step] at next
    rw [Nat.cast_succ, ← add_assoc]
    exact le_trans (ih k hk) (sub_nonneg.mp next)

theorem positive (p : ℤ[X]) (x : ℤ) (d : ℕ) (hd : p.natDegree ≤ d)
    (h0 : 0 < eval x p)
    (ha : ∀ k ≤ d, 0 ≤ delta (fun z => eval z p) k x) (n : ℕ) :
    0 < eval (x+n) p := by
  let f : ℤ → ℤ := fun z => eval z p
  have hz : ∀ y, delta f (d+1) y = 0 := cutoff p d hd
  induction n with
  | zero => simpa using h0
  | succ n ih =>
    have h : 0 ≤ delta f (0+1) (x+n) := by
      by_cases hd0 : d = 0
      · subst d
        rw [hz]
      · exact propagate f x d hz ha n 1 (by omega)
    rw [step, start, start] at h
    rw [Nat.cast_succ, ← add_assoc]
    exact lt_of_lt_of_le ih (sub_nonneg.mp h)

theorem allIntegers (p : ℤ[X]) (x b : ℤ) (d : ℕ) (hd : p.natDegree ≤ d)
    (hsmall : ∀ y, b ≤ y → y < x → eval y p ≠ 0)
    (h0 : 0 < eval x p)
    (ha : ∀ k ≤ d, 0 ≤ delta (fun z => eval z p) k x) :
    ∀ y, b ≤ y → eval y p ≠ 0 := by
  intro y hy
  by_cases h : y < x
  · exact hsmall y hy h
  · have hpos := positive p x d hd h0 ha (y-x).toNat
    have e : x + (↑(y-x).toNat : ℤ) = y := by omega
    rw [e] at hpos
    exact ne_of_gt hpos

theorem diagonalDegrees : 35*86+49*61=5999 ∧ 49-35=14 := by decide

theorem matrixSign : (35*49+49*48/2)%2=1 := by decide

#print axioms start
#print axioms step
#print axioms reverseCell
#print axioms cutoff
#print axioms propagate
#print axioms positive
#print axioms allIntegers
#print axioms diagonalDegrees
#print axioms matrixSign

end DiagonalSigns
