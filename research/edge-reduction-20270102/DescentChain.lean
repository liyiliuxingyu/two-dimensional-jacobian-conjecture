import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum

import Mathlib.RingTheory.Ideal.Operations
import Mathlib.Data.ZMod.Basic
open Finset

namespace DescentChain

variable {R : Type*} [CommRing R]

theorem scaleMember (I : Ideal R) (x a y : R) (n r d : ℕ)
    (h : x^n * y ∈ I) (bound : n ≤ d+r) :
    x^d * (a * x^r * y) ∈ I := by
  have e : d+r-n+n=d+r := by omega
  have hx := I.mul_mem_left (a*x^(d+r-n)) h
  rw [show a*x^(d+r-n)*(x^n*y)=a*x^(d+r-n+n)*y by rw [pow_add]; ring,
      e, pow_add] at hx
  convert hx using 1
  ring

theorem oneRow (I : Ideal R) (x T : R) (s d n : ℕ)
    (a y : ℕ → R) (r e : ℕ → ℕ)
    (prod : x^s*T=∑ j ∈ range n, a j*x^(r j)*y j)
    (early : ∀ j < n, x^(e j)*y j ∈ I)
    (bound : ∀ j < n, e j ≤ d+r j) :
    x^(d+s)*T ∈ I := by
  rw [pow_add, mul_assoc, prod, Finset.mul_sum]
  apply Submodule.sum_mem
  intro i hi
  exact scaleMember I x (a i) (y i) (e i) (r i) d
    (early i (mem_range.mp hi)) (bound i (mem_range.mp hi))

def Rows (x : R) (T : ℕ → R) (e : ℕ → ℕ) (start last : ℕ) : Prop :=
  ∀ i, start ≤ i → i ≤ last →
  ∃ s d n : ℕ, ∃ a : ℕ → R, ∃ r f : ℕ → ℕ,
    e i=d+s ∧ x^s*T i=∑ j ∈ range n, a j*x^(r j)*T (f j) ∧
    (∀ j < n, f j < i) ∧ (∀ j < n, e (f j) ≤ d+r j)

theorem chain (I : Ideal R) (x : R) (T : ℕ → R) (e : ℕ → ℕ) (start last : ℕ)
    (inI : ∀ i < start, x^(e i)*T i ∈ I) (rows : Rows x T e start last)
    (i : ℕ) (hi : i ≤ last) : x^(e i)*T i ∈ I := by
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    by_cases h : i < start
    · exact inI i h
    obtain ⟨s,d,n,a,r,f,E,M,H,B⟩ := rows i (by omega) hi
    rw [E]
    apply oneRow I x (T i) s d n a (fun j => T (f j)) r (fun j => e (f j)) M _ B
    intro j hj
    exact ih (f j) (H j hj) ((H j hj).le.trans hi)

theorem powerCertificate (I : Ideal R) (x : R) (T : ℕ → R) (e : ℕ → ℕ)
    (zero : ∀ i < 8, e i=0) (initial : ∀ i < 8, T i ∈ I)
    (rows : Rows x T e 8 241) (one : T 241=1) (final : e 241=33) :
    x^33 ∈ I := by
  have h := chain I x T e 8 241 (fun i hi => by
    rw [zero i hi, pow_zero, one_mul]
    exact initial i hi) rows 241 (le_refl 241)
  simpa [one,final] using h

variable {K : Type*} [Field K]

theorem fieldRow (x y : K) (hx : x ≠ 0) (s n : ℕ) (c z : ℕ → K)
    (h : x^s*y=∑ j ∈ range n, c j*z j)
    (hz : ∀ j < n, z j=0) : y=0 := by
  have hs : ∑ j ∈ range n, c j*z j = 0 := by
    exact sum_eq_zero fun j hj => by rw [hz _ (mem_range.mp hj),mul_zero]
  exact (mul_eq_zero.mp (h.trans hs)).resolve_left (pow_ne_zero s hx)

theorem images (f : R →+* K) (x : R) (T : ℕ → R) (e : ℕ → ℕ)
    (start last : ℕ) (hx : f x ≠ 0) (b : ∀ i < start, f (T i)=0)
    (rows : Rows x T e start last) (i : ℕ) (hi : i ≤ last) :
    f (T i)=0 := by
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    by_cases h : i < start
    · exact b i h
    obtain ⟨s,d,n,a,r,g,_,eqn,hg,_⟩ := rows i (by omega) hi
    have hq := congrArg f eqn
    rw [map_mul,map_pow,map_sum] at hq
    simp only [map_mul] at hq
    apply fieldRow (f x) (f (T i)) hx s n
      (fun j => f (a j)*f (x^(r j))) (fun j => f (T (g j))) hq
    intro j hj
    exact ih (g j) (hg j hj) ((hg j hj).le.trans hi)

theorem noImage (f : R →+* K) (x : R) (T : ℕ → R) (e : ℕ → ℕ)
    (b : ∀ i < 8, f (T i)=0) (rows : Rows x T e 8 241)
    (one : T 241=1) : f x = 0 := by
  by_contra hx
  have h := images f x T e 8 241 hx b rows 241 (by omega)
  rw [one,map_one] at h
  exact one_ne_zero h

theorem digit (a b : ℕ) (h : a+b ≤ 32) : (a+b)%64=a+b :=
  Nat.mod_eq_of_lt (by omega)

theorem rootStep (w z rhs : K) (h : 3*w+z=rhs)
    (h3 : (3:K) ≠ 0) : w=(rhs-z)/3 := by
  apply (eq_div_iff h3).mpr
  linear_combination h

theorem degreeShift (i j n : ℤ)
    (h : 3-i=(3-n)+j-2) : j=2+n-i := by omega

theorem blockCount : 241-8+1 = (234:ℕ) := by decide

#print axioms scaleMember
#print axioms oneRow
#print axioms chain
#print axioms powerCertificate
#print axioms fieldRow
#print axioms images
#print axioms noImage
#print axioms digit
#print axioms rootStep
#print axioms degreeShift
#print axioms blockCount

end DescentChain
