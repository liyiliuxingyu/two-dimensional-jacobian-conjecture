import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace ThreeSupports

theorem separated (p a b : ℤ) (hp : 2≤p) (hu : p*a≤p*b+1)
    (hv : p*b≤p*a+1) : a=b := by
  by_contra h
  rcases lt_or_gt_of_ne h with h|h <;> nlinarith

theorem firstColumn (a b d x y z : ℤ)
    (hx : 0<x) (hy : 0<y) (hz : 0<z)
    (ha : 0≤a) (hb : 2≤b) (hd : 0≤d)
    (he : x*a+y*b+z*d= -z) : False := by nlinarith

theorem negativeColumn (a b d x y z : ℤ)
    (hx : 0<x) (hy : 0<y) (hz : 0<z)
    (ha : a<0) (hb : b<0)
    (he : x*a+y*b+z*d= -z) : 0≤d := by
  by_contra! h
  have hg : z*d≤ -z := by nlinarith
  nlinarith

theorem character (a f e p q s : ℤ)
    (he : a=s*f-e) (hv : -a+s*p=q-s*f) :
    s*p=q-e := by linarith

theorem row (e s : ℤ) (he : 0<e) (hs : 0<s) (hd : s ∣ e) : s-e≤0 := by
  obtain ⟨k,rfl⟩ := hd
  have : 1≤k := by nlinarith
  nlinarith

theorem lastPair (s n j : ℤ) (hs : 1≤s) (hn : 1≤n)
    (hj : 0≤j) (he : j=1-s*n) : s=1 ∧ n=1 ∧ j=0 := by
  have hh : s=1 := by nlinarith
  rw [hh] at he
  omega

theorem power (n : ℤ) (d : ℤ) (hd : d≠0)
    (he : (n-1)*d=0) : n=1 := by
  have h := (mul_eq_zero.mp he).resolve_right hd
  omega

theorem impossibleSign (k t x y z b : ℤ) (hk : k≤ -1) (ht : 1≤t)
    (hx : 1≤x) (hy : 1≤y) (hz : 1≤z) (hb : b≤1)
    (he : -2*b= -t*(x-k*z)+k*y) : False := by
  have h1 : 2≤x-k*z := by nlinarith
  have h2 := mul_le_mul_of_nonneg_right ht (show 0≤x-k*z by omega)
  nlinarith

theorem positiveSign (k t r : ℤ) (hk : 1≤k) (ht : 1≤t) (hr : 1≤r)
    (h : k+(r-1)*t≤1) : k=1 ∧ r=1 := by constructor <;> nlinarith

theorem zeroSign (r b : ℤ) (hr : 1≤r) (hb : b=1 ∨ b= -1) (he : b=r-1) :
    r=2 := by omega

theorem constantScale (m s t b : ℤ) (hm : 1≤m) (hs : 1≤s) (ht : 1≤t)
    (hb : 1≤b) (h : m*(s*(t*b))≤b) : m=1 ∧ s=1 ∧ t=1 := by
  have ht1 : b≤t*b := by nlinarith
  have hs1 : t*b≤s*(t*b) :=
    le_mul_of_one_le_left (by omega) hs
  have hm1 : s*(t*b)≤m*(s*(t*b)) :=
    le_mul_of_one_le_left (by omega) hm
  have hx := (mul_left_cancel₀ (show b≠0 by omega)
     (show b*t=b*1 by nlinarith))
  subst t
  simp at *
  have hv : s=1 := by nlinarith
  subst s
  simp at *
  exact le_antisymm (by nlinarith) hm

theorem limitSign (x t : ℚ) (hx : x=1) (ht : t=1) (h : -x*t=1) :
    False := by linarith [congrArg (fun z => x*z) ht]

#print axioms separated
#print axioms firstColumn
#print axioms negativeColumn
#print axioms character
#print axioms row
#print axioms lastPair
#print axioms power
#print axioms impossibleSign
#print axioms positiveSign
#print axioms zeroSign
#print axioms constantScale
#print axioms limitSign

end ThreeSupports
