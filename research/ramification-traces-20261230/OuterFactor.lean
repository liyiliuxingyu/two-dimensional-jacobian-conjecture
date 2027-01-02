import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace OuterFactor

theorem range (j z s N T M : ℤ) (hj : 2 ≤ j) (hz : 2*j-1 ≤ z)
    (hs : s=j+z) (hn : N=2*s) (ht : 2*T=5*j-2) (hm : M=5*j-2) :
    N-1 ≤ 3*z ∧ N ≤ 4*s-M ∧ 0<T ∧ T<s ∧ s<2*z ∧
      3-12*s ≤ -8*z-5 := by omega

theorem earlier (z k : ℤ) (hk : k ≤ 3*z) :
    4*k-20*z-5 ≤ -8*z-5 := by omega

theorem firstSlot (z k : ℤ) (hz : 1 ≤ z) (hk : 1 ≤ k) (hu : k ≤ z) :
    -8*z-5 < 4*k-(4*z+1) ∧ 4*k-(4*z+1)<0 ∧ 4*k-3*(4*z+1)<0 := by omega

theorem thirdSlot (z k : ℤ) (hk : z < k) (hu : k ≤ 3*z) :
    -8*z-5 < 4*k-3*(4*z+1) ∧ 4*k-3*(4*z+1)<0 := by omega

theorem secondVisible (j z s T k : ℤ) (hz : 2*j-1 ≤ z)
    (hs : s=j+z) (ht : 2*T=5*j-2) (hk : 1 ≤ k) (hu : k ≤ T) :
    6*j+4*z-2 ≤ 4*(s-k)-3*(4*z+1)-(3-12*s) ∧
    3-12*s < 4*(s-k)-3*(4*z+1) ∧
    4*(s-k)-2*(4*z+1)<0 := by omega

theorem shortHalf (a b s : ℕ) (h : a+b=4*s) : a ≤ 2*s ∨ b ≤ 2*s := by omega

theorem zeroTotal (N v w : ℕ) (hN : 0<N)
    (ha : v ≤ 4*N-4) (hb : v+2*w=4*N) : 0<w := by omega

variable {K : Type*} [Field K] [CharZero K]

theorem thirdIndex (x : K) (hx : x ≠ 0) (h2 : x ≠ 2)
    (h : x*(x-1)*(x-2)/6=0) : x=1 := by
  have hp : x*(x-1)*(x-2)=0 := (div_eq_zero_iff.mp h).resolve_right (by norm_num)
  rcases mul_eq_zero.mp hp with he|he
  · exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left hx)
  · exact False.elim (h2 (sub_eq_zero.mp he))

theorem coefficients (a d F : K) (ha : a ≠ 0) (h1 : a ≠ 1) (hn : a ≠ -1)
    (h2 : F+d*a*(a-1)/2=0) (h3 : F-d*a*(a-1)*(a-2)/6=0) :
    d=0 ∧ F=0 := by
  have hp : d*(a*(a-1)*(a+1))=0 := by linear_combination 6*h2-6*h3
  have hz : a+1 ≠ 0 := fun h => hn (eq_neg_of_add_eq_zero_left h)
  have hd := (mul_eq_zero.mp hp).resolve_right
    (mul_ne_zero (mul_ne_zero ha (sub_ne_zero.mpr h1)) hz)
  rw [hd] at h2
  exact ⟨hd,by simpa using h2⟩

omit [CharZero K] in
theorem sameImage (c b x y : K) (hc : c ≠ 0)
    (h : c*x+b=0) (hy : c*y+b=0) : x=y := by
  apply mul_left_cancel₀ hc
  linear_combination h-hy

omit [CharZero K] in
theorem noRotation (a p : K) (ha : a ≠ 1) (hp : p ≠ 0) :
    a*p ≠ p := by
  intro h
  exact ha (mul_right_cancel₀ hp (by rw [one_mul,h]))

#print axioms range
#print axioms earlier
#print axioms firstSlot
#print axioms thirdSlot
#print axioms secondVisible
#print axioms shortHalf
#print axioms zeroTotal
#print axioms thirdIndex
#print axioms coefficients
#print axioms sameImage
#print axioms noRotation

end OuterFactor
