import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace FixedAxis

theorem quotientDegree (p q : ℤ) (hp : 0≤p) (hq : 0≤q)
    (h : q+p=1) : (p=1 ∧ q=0) ∨ (p=0 ∧ q=1) := by omega

theorem negativePower (r e : ℤ) (hr : 2≤r) (he : 0<e)
    (h : e= -2-(r-2)) : False := by omega

theorem reduced (j e r : ℤ) (hj : j≤1) (he : 0<e)
    (h : e=r-2) (ht : j=e) : r=3 ∧ j=1 ∧ e=1 := by omega

theorem possibilities (w t n e : ℤ) (hw : 0≤w) (hu : w≤1)
    (ht : 1≤t) (hn : 0≤n) (he : 1≤e)
    (ha : e=t-n+w) (hb : e=3*t-2-2*n) :
    (w=0 ∧ t=1 ∧ n=0 ∧ e=1) ∨
    (w=1 ∧ t=2 ∧ n=1 ∧ e=2) ∨
    (w=1 ∧ t=3 ∧ n=3 ∧ e=1) := by omega

theorem thirdGrowth (s z h d : ℤ) (hs : 0<s) (hz : 0<z)
    (hd : 2≤d) (hh : h≤0 ∨ h≤s-d*z) :
    4*h-4*s<0 ∧ 3*h-z-4*s<0 ∧ 2*h-z-4*s<0 := by
  have h1 : h<s := by rcases hh with hh|hh <;> nlinarith
  omega

theorem ending (m n d k : ℤ) (hk : 1≤k)
    (hd : d=3*k) (he : d*m=n*k) : n=3*m := by
  apply mul_left_cancel₀ (show k≠0 by omega)
  linear_combination m*hd-he

theorem reflection (m n t : ℤ) (hp : n+m=2*t+1) (he : n=3*m) :
    False := by omega

theorem leadingSign (h : ℤ) : 3*h+1+h=2*(2*h)+1 := by ring

theorem exponent (w d h : ℤ) (hw : 0≤w) (hd : 2≤d) (hh : 1≤h) :
    0<w+d*(3*h+1)-h := by nlinarith

theorem count (k d n : ℤ) (hk : 2≤k) (hd : 2≤d)
    (hn : n=3*k) (hu : d*n≤k+6) : False := by nlinarith

theorem boundedOrder (q b n : ℤ) (hq : 2≤q) (hb : 1≤b)
    (hn : 3*(q*b)≤n) : 6≤n := by nlinarith

theorem noCancellation (m j n k t : ℤ) (hk : 2≤k)
    (h0 : n=3*k) (h1 : j+m=2*t+1) : n*m≠j*k := by
  intro he
  exact reflection m j t h1 (ending m j n k (by omega) h0 he)

#print axioms quotientDegree
#print axioms negativePower
#print axioms reduced
#print axioms possibilities
#print axioms thirdGrowth
#print axioms ending
#print axioms reflection
#print axioms leadingSign
#print axioms exponent
#print axioms count
#print axioms boundedOrder
#print axioms noCancellation

end FixedAxis
