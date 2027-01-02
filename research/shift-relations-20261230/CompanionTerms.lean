import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CompanionTerms

theorem doubleFactor {K : Type*} [CommRing K] (x : K) :
    x^5-5*x+4=(x-1)^2*(x^3+2*x^2+3*x+4) := by ring

theorem nextCoefficient {K : Type*} [Field K] [CharZero K] (x : K)
    (hx : x^5-5*x+4=0) :
    (x^5-1)/5-(x^3-1)/3 = -((x-1)^2*(x+2))/3 := by
  linear_combination (1/5:K)*hx

theorem correctionNonzero {K : Type*} [Field K] [CharZero K] (c x : K)
    (hc : c≠0) (hx : x^3+2*x^2+3*x+4=0) :
    (x-1)^2*(x+2)/(3*c*(1-x^4)) ≠ 0 := by
  have h1 : x≠1 := by rintro rfl;norm_num at hx
  have h2 : x+2≠0 := by
    intro he
    have hz : x= -2 := by linear_combination he
    rw [hz] at hx
    norm_num at hx
  have h3 : 1-x^4≠0 := by
    intro he
    apply h1
    have h0 : x^5-5*x+4=0 := by rw [doubleFactor,hx,mul_zero]
    linear_combination -(1/4:K)*h0 - (x/4)*he
  exact div_ne_zero (mul_ne_zero (pow_ne_zero _ (sub_ne_zero.mpr h1)) h2)
    (mul_ne_zero (mul_ne_zero (by norm_num) hc) h3)

theorem threeChoices {K : Type*} [Field K] (a b c : K)
    (ha : a≠0) (hb : b≠0) (hc : c≠0) (he : a+b+c=0)
    (x y z : K) (hx : x=0 ∨ x=1) (hy : y=0 ∨ y=1) (hz : z=0 ∨ z=1)
    (h : x*a+y*b+z*c=0) : x=y ∧ y=z := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> rcases hz with rfl | rfl
  all_goals simp at h ⊢
  all_goals first | contradiction | apply ha;linear_combination he-h |
    apply hb;linear_combination he-h | apply hc;linear_combination he-h

theorem reciprocalRelation {K : Type*} [Field K] [CharZero K] (q r : K)
    (hr : (4*q+1)*r^2+6*r-3=0) (hn : r≠0) :
    (3/r-3)^2=12*(q+1) := by
  field_simp
  linear_combination -3*hr

theorem thirdZero {K : Type*} [Field K] [CharZero K] (q r i : K)
    (hr : (4*q+1)*r^2+6*r-3=0) (hn : r≠0)
    (h : 2*i=2*q+1-3/r) :
    (i-q+1)^2=3*(q+1) := by
  have eq : i-q+1= -(3/r-3)/2 := by linear_combination (1/2:K)*h
  rw [eq,div_pow,neg_sq,reciprocalRelation q r hr hn]
  ring

theorem thirdExcluded (q i : ℝ) (hq : 2≤q) (hi : 2*q<i) :
    (i-q+1)^2≠3*(q+1) := by
  nlinarith

theorem shortProfile {K : Type*} [Field K] (m n A : K)
    (hm : m≠0) (hm1 : m-1≠0) (hn : n≠0)
    (h2 : m*(m-1)+A*(m-n)*(m-n-1)=0)
    (h3 : m*(m-1)*(m-2)+A*(m-n)*(m-n-1)*(m-n-2)=0) : False := by
  apply mul_ne_zero (mul_ne_zero hm hm1) hn
  linear_combination h3-(m-n-2)*h2

theorem visible (q j r : ℤ) (hj : j≤3*q)
    (hr : 1≤r) (hr1 : r≤3*q) :
    4*(j-(2*q+1)-(3*q+1))+3 < 4*(r-q)-1 ∧
    (q<r → 4*(j-(2*q+1)-(3*q+1))+3 < 4*(r-3*q)-3) ∧
    4*r-4*(4*q+1) < 4*(r-3*q)-3 := by omega

theorem twoSlots {K : Type*} [Field K] [CharZero K] (u k t : K)
    (hu : u ≠ 0) (ht : t ≠ 0) (ht1 : t ≠ 1) (ht2 : 2*t-1≠0)
    (h2 : t*k+t*(t-1)*u^2/2=0)
    (h3 : t*(t-1)*u*k+t*(t-1)*(t-2)*u^3/6=0) : False := by
  apply mul_ne_zero (mul_ne_zero (mul_ne_zero ht (sub_ne_zero.mpr ht1))
    (pow_ne_zero 3 hu)) ht2
  linear_combination 6*(t-1)*u*h2-6*h3

theorem newtonSlot {K : Type*} [Field K] [CharZero K]
    (n m : ℕ) (hn : m<2*n) (e p : ℕ → K)
    (hp : ∀ i, 0<i → i≤m → i≠n → p i=0)
    (he : ∀ k, 0<k → k≤m →
      (k:K)*e k=∑ i ∈ Finset.range k, e (k-1-i)*p (i+1)) :
    ∀ k, 0<k → k≤m → k≠n → e k=0 := by
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro hk hkm hkn
    have hz := he k hk hkm
    have hs : (∑ i ∈ Finset.range k, e (k-1-i)*p (i+1))=0 := by
      refine Finset.sum_eq_zero (fun i hi => ?_)
      have ht := Finset.mem_range.mp hi
      by_cases h : i+1=n
      · rw [ih (k-1-i) (by omega) (by omega) (by omega) (by omega),zero_mul]
      · rw [hp (i+1) (by omega) (by omega) h,mul_zero]
    rw [hs] at hz
    exact (mul_eq_zero.mp hz).resolve_left (by exact_mod_cast hk.ne')

theorem oddWeight {K : Type*} [Field K] [CharZero K] (q i : ℕ) :
    2*((i:K)/(2*q+1))-1 ≠ 0 := by
  have hh : 2*(q:K)+1 ≠ 0 := by exact_mod_cast Nat.succ_ne_zero (2*q)
  intro h
  have he : (2:K)*i=2*q+1 := by
    field_simp at h
    linear_combination h
  have hn : 2*i=2*q+1 := by exact_mod_cast he
  omega

#print axioms doubleFactor
#print axioms nextCoefficient
#print axioms correctionNonzero
#print axioms threeChoices
#print axioms reciprocalRelation
#print axioms thirdZero
#print axioms thirdExcluded
#print axioms shortProfile
#print axioms visible
#print axioms twoSlots
#print axioms newtonSlot
#print axioms oddWeight

end CompanionTerms
