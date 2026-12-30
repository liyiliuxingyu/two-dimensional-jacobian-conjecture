import Mathlib.Algebra.Group.ForwardDiff
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace ParameterShift
open Finset

variable {K : Type*} [Field K]

def block (u t : K) (k j : ℕ) : K :=
  ∏ i ∈ range j, (u+t*((k:K)+i))

def dropProd (v u t : K) (j : ℕ) : K :=
  ∏ i ∈ range j, (v-u-t*i)

theorem leftBlock (u t : K) (k j : ℕ) :
    block u t k (j+1) = block u t (k+1) j * (u+t*k) := by
  unfold block
  rw [prod_range_succ']
  simp only [Nat.cast_add,Nat.cast_one,Nat.cast_zero,add_zero]
  congr 1
  apply prod_congr rfl
  intro i _
  ring

theorem rightBlock (u t : K) (k j : ℕ) :
    block u t k (j+1) = block u t k j * (u+t*((k:K)+j)) := by
  exact prod_range_succ _ _

theorem difference (u v t : K) (b : ℕ → K)
    (h : ∀ k : ℕ, b (k+1)*(u+t*k) = b k*(v+t*k)) (j k : ℕ) :
    (fwdDiff 1)^[j] b k * block u t k j = b k * dropProd v u t j := by
  induction j generalizing k with
  | zero => simp [block, dropProd]
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    change ((fwdDiff 1)^[j] b (k+1) - (fwdDiff 1)^[j] b k) * _ = _
    rw [sub_mul,leftBlock,← mul_assoc,ih,← leftBlock,rightBlock,← mul_assoc,ih]
    rw [mul_right_comm (b (k+1)),h]
    unfold dropProd
    rw [prod_range_succ]
    ring

theorem ratioAtZero (u v t : K) (b : ℕ → K) (hb : b 0=1)
    (hu : ∀ k : ℕ, u+t*k≠0)
    (h : ∀ k : ℕ, b (k+1)*(u+t*k) = b k*(v+t*k)) (j : ℕ) :
    (fwdDiff 1)^[j] b 0 = dropProd v u t j / block u t 0 j := by
  have hn : block u t 0 j ≠ 0 := by
    apply prod_ne_zero_iff.mpr
    intro i _
    simpa using hu i
  apply (eq_div_iff hn).mpr
  simpa [hb] using difference u v t b h j 0

theorem expand (u v t : K) (b : ℕ → K) (hb : b 0=1)
    (hu : ∀ k : ℕ, u+t*k≠0)
    (h : ∀ k : ℕ, b (k+1)*(u+t*k) = b k*(v+t*k)) (k m : ℕ) (hm : k≤m) :
    b k = ∑ j ∈ range (m+1), (k.choose j:K)*(dropProd v u t j / block u t 0 j) := by
  have he := shift_eq_sum_fwdDiff_iter (1:ℕ) b k 0
  simp only [smul_eq_mul,mul_one,zero_add,nsmul_eq_mul,ratioAtZero u v t b hb hu h] at he
  rw [he]
  apply sum_subset (range_mono (by omega))
  intro i _ hi
  rw [Nat.choose_eq_zero_of_lt (by simp at hi; omega), Nat.cast_zero,zero_mul]

theorem transform (u v t : K) (b : ℕ → K) (hb : b 0=1)
    (hu : ∀ k : ℕ, u+t*k≠0)
    (h : ∀ k : ℕ, b (k+1)*(u+t*k) = b k*(v+t*k)) (a : ℕ → K) (m : ℕ) :
    (∑ k ∈ range (m+1), a k * b k) =
      ∑ j ∈ range (m+1), (dropProd v u t j / block u t 0 j)*
        ∑ k ∈ range (m+1), a k * (k.choose j:K) := by
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl (fun k hk => ?_)
  rw [expand u v t b hb hu h k m (by simp at hk; omega),mul_sum]
  exact sum_congr rfl (fun j _ => by ring)

theorem derivativeStep (m u t j : K) :
    (u+t*(1-m+2*j))-(m-j)*(u+t*j)= -(m-(j+1))*(u+t*(j+1)) := by ring

theorem oddFactorial (p j : ℕ) [Fact p.Prime] (hp : 3≤p) (hj : 2≤j) :
    multiplicity p j.factorial < j-1 := by
  have hs := sub_one_mul_multiplicity_factorial_lt_of_ne_zero p (show j≠0 by omega)
  have ht := Nat.mul_le_mul_right (multiplicity p j.factorial) (show 2≤p-1 by omega)
  omega

theorem binaryCounter (a : ℚ) :
    1+32*a/15+64*a*(a+1)/75=(8*a+3)*(8*a+25)/75 := by ring

variable {R : Type*} [CommRing R]

theorem integralRatios (O : R → Prop) (zero : O 0) (one : O 1)
    (mul : ∀ x y, O x → O y → O (x*y)) (sub : ∀ x y, O x → O y → O (x-y))
    (a b r : ℕ → R) (c u : R) (ha : ∀ i, O (a i)) (hb : ∀ i, O (b i))
    (hc : O u) (hi : u*c=1) (hz : r 0=0) (ho : r 1=1)
    (he : ∀ j, c*r (j+2)=a j*r j-b j*r (j+1)) (n : ℕ) : O (r n) := by
  induction n using Nat.twoStepInduction with
  | zero => rwa [hz]
  | one => rwa [ho]
  | more j first second =>
    have h := mul _ _ hc (sub _ _ (mul _ _ (ha j) first) (mul _ _ (hb j) second))
    rwa [← he j,← mul_assoc,hi,one_mul] at h

theorem unitSum (O I : R → Prop)
    (prod : ∀ x y, I x → O y → I (x*y))
    (add : ∀ x y, I x → I y → I (x+y))
    (zero : I 0) (unit : ∀ x, I x → IsUnit (1+x))
    (a r : ℕ → R) (ha : ∀ j, I (a j)) (hr : ∀ j, O (r j)) (n : ℕ) :
    IsUnit (1+∑ j ∈ range n, a j*r j) := by
  apply unit
  induction n with
  | zero => simpa
  | succ n ih =>
    rw [sum_range_succ]
    exact add _ _ ih (prod _ _ (ha n) (hr n))

theorem distinct (y d z g a : R) (hd : IsUnit d) (hz : IsUnit z) (hg : IsUnit g)
    (ha : IsUnit a) (he : y=d*z*g*a) : IsUnit y := by
  rw [he]
  exact ((hd.mul hz).mul hg).mul ha

#print axioms leftBlock
#print axioms rightBlock
#print axioms difference
#print axioms ratioAtZero
#print axioms expand
#print axioms transform
#print axioms derivativeStep
#print axioms oddFactorial
#print axioms binaryCounter
#print axioms integralRatios
#print axioms unitSum
#print axioms distinct

end ParameterShift
